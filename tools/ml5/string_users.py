"""Shows which function or variable gives a text its place in the program, and tests the rule for it.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/string_users.py                             test the rule with the archived build
    python -I -B -X utf8 tools/ml5/string_users.py UPDATE_CHECK                all users of the texts with this part
    python -I -B -X utf8 tools/ml5/string_users.py --object WidgetBuildBase    the texts that get their place from this object
    python -I -B -X utf8 tools/ml5/string_users.py --original                  where these texts stand in the original
options:
    --build BUILD    the folder of a finished build instead of the archive, for example work/build
    --log LOG        as for name_numbers.py

The rule, for objects that were compiled with /GL
  1. A text only stays in the program if remaining code or data uses it.  It has one place, even if many objects use it.
  2. The place belongs to the first object that uses the text, in the order in which the linker reads the objects.  A function
     counts even if the linker drops it later.  It only does not count if nothing uses it in its own object, such as many inline
     functions of headers: the linker takes these out at once, see point 7 at the top of name_numbers.py.
  3. In an object, the texts of the variables come first, then those of the functions.  Both follow the table of names.
  4. If two variables of the object use the same text, it belongs to the later one.  The texts of one variable stand in reverse
     order.  The same is true for a function that fills a variable when the program starts.
  5. The texts of any other function stand in the order of its list of uses.  For the arguments of a call, this is from right to
     left.
  So a text that stands too early in the original can be a trace of code that left no instructions.  A text that is missing
  tells nothing about such code.

What was tested
  All 3,588 texts of the archived build stand in this order.  Without the first part of point 3, 268 would have to move, and
  without the reverse order inside variables 658.  Point 4 has only one case each for two variables and for a filled variable.
  Four older builds, in which the linker read the library members in other orders, have no exception either.
  In the original, the same texts have the same order, apart from 15 texts of the widgets and from library members that the
  linker reads in another order (docs/ml5-attempts.md).
"""
import argparse
import re
import sys
from collections import namedtuple
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "verify"), str(HERE)]
import name_numbers  # noqa: E402
import repo  # noqa: E402
import sequence  # noqa: E402
from pe import PE  # noqa: E402

TEXT = "??_C@"
FILLS = "??__E"                                         # the function that fills a variable when the program starts
MAP_LINE = re.compile(r" [0-9a-f]{4}:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8}) .*?([^\s:]+)\s*$")
SPECIAL = dict(zip("0123456789", ",/\\:. \n\t'-"))
User = namedtuple("User", "object row use variable name used in_map")


def readable(name):
    """The beginning of the text that belongs to a name such as ??_C@_02ABCDEFGH@ab?$AA@.  A name has 32 bytes at most."""
    m = re.match(r"\?\?_C@_([01])(?:\d|[A-P]+@)[A-P]+@(.*)", name)
    if not m:
        return name
    out = bytearray()
    for code, special, letter, plain in re.findall(r"\?\$([A-P]{2})|\?(\d)|\?([A-Za-z])|([^?@])", m[2]):
        out += (bytes([(ord(code[0]) - 65) * 16 + ord(code[1]) - 65]) if code else SPECIAL[special].encode() if special
                else bytes([ord(letter) + 128]) if letter else plain.encode("latin-1"))
    if m[1] == "1":                                     # a wide text: the high byte of each character stands first
        out = out[1::2]
    return ("L" if m[1] == "1" else "") + '"%s"' % repr(bytes(out).removesuffix(b"\0"))[2:-1]


def member(who):
    """The file name of an object, also of a member of a library"""
    return re.sub(r".*\((.*)\)$", r"\1", who)


def short(name):
    """Sexy::TextWidget::GetSelection.  Names of templates and operators stay as they are, but not longer than 70 characters."""
    m = re.match(r"\?(\?[01]|\?__E)?(\w+)@((?:\w+@)*)@", name)
    if not m:
        return name[:70]
    scopes = [m[2]] + m[3].split("@")[:-1]
    special = {"?0": [m[2]], "?1": ["~" + m[2]]}.get(m[1], [])
    return ("initializer of " if m[1] == "?__E" else "") + "::".join([*reversed(scopes), *special])


def place(users):
    """(place of a text, the user that it belongs to) by the rule, or None if no user counts"""
    users = [u for u in users if u.used]
    if not users:
        return None
    first = min(u.object for u in users)
    variables = [u for u in users if u.object == first and u.variable]
    if variables:
        u = max(variables, key=lambda x: (x.row, x.use))
        return (first, 0, u.row, -u.use), u
    u = min((u for u in users if u.object == first), key=lambda x: (x.row, x.use))
    return (first, 1, u.row, -u.use if u.name.startswith(FILLS) else u.use), u


def moves(keys):
    return len(keys) - len(sequence.longest_increasing(keys))


class Texts:
    def __init__(self, a):
        self.exe = a.build / "PlantsVsZombies.exe" if a.build else repo.need("base_exe")
        map_file = a.build / "PlantsVsZombies.map" if a.build else repo.need("base_map")
        rows = list(filter(None, map(MAP_LINE.match, map_file.read_text("latin-1").splitlines())))
        self.in_map = {m[1] for m in rows}
        self.objects, self.users, self.size = [], {}, {}
        name_numbers.Link(name_numbers.no_assumptions(a.build, a.log), self.read)
        print("map: %s" % repo.show(map_file))
        known = set(self.objects)
        self.owner = {m[1]: m[3].lower() for m in rows if m[1] in self.users and m[3].lower() in known}
        self.address = {m[1]: int(m[2], 16) for m in rows if m[1] in self.owner}
        self.order = sorted(self.address, key=self.address.get)
        self.first = {t: place(self.users[t]) for t in self.order}
        if not self.order or None in self.first.values():
            raise SystemExit("the map does not belong to these objects")

    def read(self, who, table, result):
        """Takes the texts of an object.  In the result, functions that nothing uses in this object have lost their number."""
        names = {x.id: x for x in table}
        self.objects.append(member(who).lower())
        for row, x in enumerate(table):
            if x.name.startswith(TEXT):
                self.size[x.name] = x.size
            used = row in result and bool(result[row][2].number)
            for use, number in enumerate(x.uses):
                text = names[number].name if number in names else ""
                if text.startswith(TEXT):
                    self.users.setdefault(text, []).append(
                        User(len(self.objects) - 1, row, use, x.kind == "data", x.name, used, x.name in self.in_map))

    def test(self):
        first = [self.first[t][0] for t in self.order]
        wrong = moves(first), sum(self.objects[key[0]] != self.owner[t] for key, t in zip(first, self.order))
        everything = [place([u._replace(used=True) for u in self.users[t]])[0] for t in self.order]
        in_map = list(filter(None, (place([u for u in self.users[t] if u.in_map or u.variable]) for t in self.order)))
        print("\n%d texts of these objects are in the program" % len(first))
        print("%5d would have to move to stand in the order of the rule\n%5d belong to another object in the map" % wrong)
        print("%5d would have to move if all functions in the tables counted" % moves(everything))
        print("%5d of %d would have to move if only functions in the map counted" % (
            moves([key for key, _ in in_map]), len(in_map)))
        gone = [t for t in self.order if not self.first[t][1].variable and not self.first[t][1].in_map]
        print("\n%d texts belong to a function that is not in the map: the linker dropped it, or it only exists as a part of\n"
              "others.  Behind the comma, the first user that is in the map:" % len(gone))
        for t in gone:
            other = place([u for u in self.users[t] if u.in_map or u.variable])
            print("  %06X  %-34s %s, %s" % (self.address[t], readable(t), short(self.first[t][1].name),
                                           short(other[1].name) if other else "none"))
        return 1 if any(wrong) else 0

    def show(self, part):
        """All users of the texts with this part"""
        found = sorted((self.address.get(t, 1 << 32), readable(t), t) for t in self.users if part in readable(t))
        for address, text, t in found:
            print("\n%s  %s" % ("%06X" % address if t in self.address else "not in the program", text))
            for u in self.users[t]:
                state = "its object does not use it" if not u.used else "" if u.in_map or u.variable else "not in the map"
                print("  %s %s in %s%s" % ("->" if t in self.first and u == self.first[t][1] else "  ", short(u.name),
                                         self.objects[u.object], "  (%s)" % state if state else ""))
        print("\n%d texts.  The arrow shows the user that gives the text its place." % len(found))

    def of_object(self, name):
        """The texts that get their place from an object"""
        who = name_numbers.Assumptions.find(name, sorted(self.objects))
        found = [t for t in self.order if self.objects[self.first[t][0][0]] == who]
        print("\n%d texts in the program get their place from %s" % (len(found), who))
        for t in found:
            u = self.first[t][1]
            print("  %06X  %-34s %s%s" % (self.address[t], readable(t), short(u.name),
                                         "" if u.in_map or u.variable else "  (not in the map)"))

    def original(self):
        """Finds the texts in the original"""
        def section(path):
            image = PE(str(path))
            s = next(s for s in image.sections if s.name == ".rdata")
            return image.image_base + s.vaddr, image.data[s.raw_off:s.raw_off + s.raw_size]

        (start, ours), (other_start, theirs) = section(self.exe), section(repo.need("original_exe"))
        text = {t: ours[self.address[t] - start:][:self.size[t]] for t in self.order}
        there = {t: other_start + theirs.find(x) for t, x in text.items() if len(x) > 5 and ours.count(x) == theirs.count(x) == 1}
        print("\noriginal: %s\n%d texts of 6 bytes or more occur once in each file.  %d of them would have to move." % (
            repo.show(repo.need("original_exe")), len(there), moves([there[t] for t in self.order if t in there])))
        groups, others = [], []                         # groups: [distance, texts], others: they are compared with the neighbours
        for t in self.order:
            if t not in there:
                others.append((t, len(groups)))
            elif groups and groups[-1][0] == there[t] - self.address[t]:
                groups[-1][1].append(t)
            else:
                groups.append([there[t] - self.address[t], [t]])
        far = [t for t, k in others if not any(
            theirs[self.address[t] + distance - other_start:].startswith(text[t]) for distance, _ in groups[max(k - 1, 0):k + 1])]
        print("%d other texts: %d stand beside the same neighbour as in the build%s" % (
            len(others), len(others) - len(far), ", these do not:" if far else ""))
        for t in far:
            print("  %06X  %s  %s" % (self.address[t], readable(t), self.owner[t]))
        print("\ndistance: the address in the original minus the address in the build")
        print("%8s %8s %6s  %-34s %s" % ("from", "distance", "texts", "first text", "object"))
        for distance, group in groups:
            t = group[0]
            print("  %06X %+8d %6d  %-34s %s" % (self.address[t], distance, len(group), readable(t), self.owner[t]))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("text", nargs="?", help="a part of the text, for example UPDATE_CHECK or \\r\\n")
    p.add_argument("--object", metavar="NAME", help="the texts that get their place from this object")
    p.add_argument("--original", action="store_true", help="where the texts of the build stand in the original")
    p.add_argument("--build", type=Path, help="the folder of a finished build (default: the archived tables)")
    p.add_argument("--log", type=Path, help="as for name_numbers.py")
    a = p.parse_args()
    if a.log and not a.build:
        p.error("--log needs the folder of a build")
    if bool(a.text) + bool(a.object) + a.original > 1:
        p.error("give a text, --object or --original, only one of them")
    texts = Texts(a)
    if a.text:
        return texts.show(a.text)
    if a.object:
        return texts.of_object(a.object)
    return texts.original() if a.original else texts.test()


if __name__ == "__main__":
    repo.run(main)
