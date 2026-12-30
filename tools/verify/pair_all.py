"""Reproduce the archived pairing, or analyze an existing build with --build DIR.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/verify/pair_all.py                     the archived pairing
    python -I -B -X utf8 tools/verify/pair_all.py --build work/build  a build made with tools/build/build.py

For a new build, read counts.tsv and the first and extended pairing tables
in work/pair-build*. Exit 0 needs a partner for every function, and the entry
points of both programs must be such a pair. Exit 2 preserves partial results
when full-image pairing is unavailable. An address count only covers matched
non-funclet entries.

If the pairing stops, the lines after "Incomplete:" say why. A line gives the
address in the build and the address in the original. They differ, because the
functions of a build have other places. The address of a call or a jump is the
start of the instruction. "the address at" means the four bytes of an address,
in an instruction or in a table. incomplete.txt has the complete list.
An exception table with more or fewer states at its end than in the original does
not stop the pairing if these states name no action of their own: a note names the
table, and verify.py counts it as a difference of ML4.
The first pass cannot pair every function, and it says nothing about the rest.
compare_builds.py lists all functions that differ from the archived build.
"""
import argparse
import bisect
from collections import Counter
import io
import traceback
import csv
import hashlib
import json
import re
import runpy
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import repo
import fpair_starts as engine
import original_db
from pe import PE


def rows(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter='\t'))

def hx(n):return '%X'%n if n else '-'

PREFIX='ours group obj size_n orig size_o how st ratio annot name'.split()
EXTRA=('pair_version source_line orig_439 st_439 how_439 ratio_439 size_n_439 size_o_439 length_rule '
       'init_required init_only order_gate no_order_y usable_aliases compatible_y rule_chain proof_chain '
       'proposed_y c08_entry').split()

def emit(head,records):
    a=head.split() if isinstance(head,str)else head
    buf=['\t'.join(a)+'\n']
    for r in records:
        assert len(r)==len(a) and all(not re.search(r'[\t\r\n]',str(i))for i in r)
        buf.append('\t'.join(map(str,r))+'\n')
    return ''.join(buf).encode('utf8')

def scan_order(img,blocks,side):
    # Locate the complete call loop directly in .text, independent of the matching pass.
    region=next(s for s in img.sections if s.name=='.text')
    buf=img.data[region.raw_off:region.raw_off+region.vsize]
    pat=rb'\xbe(.{4})\x8b\xc6\xbf(.{4})'+re.escape(bytes.fromhex('3bc759730f8b0685c07402ffd083c6043bf772f1'))
    hits=list(re.finditer(pat,buf,re.S))
    if len(hits)!=1:raise ValueError('%s, the loop that calls the start-up functions occurs %s'%(side,engine.times(len(hits))))
    hit=hits[0]
    pc=img.image_base+region.vaddr+hit.start()
    owner=max(k for k in blocks if k<=pc)
    if pc+len(hit[0])>owner+len(blocks[owner][0]):raise ValueError('truncated startup loop')
    begin,end=[int.from_bytes(x,'little')for x in hit.groups()]
    sec=next(s for s in img.sections if s.name=='.rdata')
    base=img.image_base+sec.vaddr
    if not (base<=begin<end and end+4<=base+sec.vsize and not (begin|end)&3):
        raise ValueError('invalid table of the start-up functions'+engine.listed(['%s, from %s to %s'%(side,hx(begin),hx(end))]))
    words,wrong=[],[]
    for p in range(begin,end+4,4):
        item=struct.unpack_from('<I',img.data,sec.raw_off+p-base)[0]
        if item:
            if p in (begin,end)or item not in blocks:
                wrong.append('%s, the address at %s leads to %s, but %s'%(side,hx(p),hx(item),
                             'must be zero' if p in (begin,end)else 'no function starts there'))
            words.append((p,item))
    if wrong:raise ValueError('the table of the start-up functions has wrong entries'+engine.listed(wrong))
    return pc,owner,begin,end,words

def check_order(left,right,prior,existing,cn,co):
    pc,a,lo,hi,x=left
    peer,b,lo2,hi2,y=right
    shape=(prior.get(a)==b and pc-a==peer-b and len(x)==len(y)>0
           and len(set(i for _,i in x))==len(x) and len(set(j for _,j in y))==len(y))
    trials=[]
    for n,((px,i),(py,j)) in enumerate(zip(x,y)):
        unique=prior.get(i)
        ref=existing.get(i)
        valid=(cn[i]==co[j] and (unique is None or unique==j)and (ref is None or ref==j))
        trials.append((n,hx(px),hx(py),hx(i),hx(j),cn[i],co[j],hx(unique),hx(ref),
                       'both' if unique and ref else 'graph' if unique else 'old' if ref else 'held_out',int(valid)))
    count=sum(t[-2]!='held_out'for t in trials)
    return bool(shape and count and all(t[-1] for t in trials)),trials

def assess(ctx,prior,existing):
    left=scan_order(ctx.I.X,ctx.I.N,'in the build')
    right=scan_order(ctx.I.Y,ctx.I.O,'in the original')
    anchors={a:t for a,t in prior.m.items() if prior.log[prior.first[a]].kind=='graph'}
    def test(x,y,ids=anchors,old=existing):return check_order(x,y,ids,old,ctx.I.cn,ctx.I.co)
    ok,trials=test(left,right)
    lines=[]
    for side,(pc,a,lo,hi,items)in [('ours',left),('1051',right)]:
        lines.append((side,hx(pc),hx(a),pc-a,hx(lo),hx(hi),(hi-lo)//4,len(items)))
    controls=[t[0]for t in trials if t[-2]!='held_out']
    negative=[]
    if ok:
        for ix in controls:
            # Each established slot is tested against the other observed targets.
            for iy in range(len(trials)):
                if ix==iy:continue
                alt=right[4][:]
                p,m=alt[ix];q,n=alt[iy]
                alt[ix]=(p,n);alt[iy]=(q,m)
                passed,_=test(left,(*right[:4],alt))
                if passed:raise ValueError('control swap should be rejected')
            negative.append((ix,len(trials)-1,len(trials)-1))
        assert not test(left,(*right[:4],right[4][1:]))[0]
        assert not test(left,right,{left[1]:right[1]},{} )[0]
    return ok,{'evidence/loops.tsv':emit('side loop owner offset begin end total_slots nonempty',lines),
               'evidence/slots.tsv':emit('ordinal slot_n slot_o x y class_n class_o graph_y old_M_y independent acceptable',trials),
               'evidence/swaps.tsv':emit('control_slot swapped_with rejected',negative)}

def decide(gate,requires,proposal,alternatives):
    if requires and not gate:return None
    if not proposal or proposal not in alternatives:raise ValueError('no candidate support')
    return proposal


def base_state(folder, listing, original_listing, funcmap, candidate=None):
    script = HERE / "fpair.py"
    baseline = folder / "fpair.tsv"
    if candidate is None:
        exe, link_map, annotations = (repo.need(key) for key in ("base_exe", "base_map", "annotations"))
    else:
        exe, link_map, annotations = candidate
    args = [script, exe, link_map, listing, repo.need("original_exe"), original_listing, funcmap,
            annotations, baseline, folder / "fpair_summary.txt"]
    before, path = sys.argv, sys.path[:]
    try:
        sys.argv = [str(p) for p in args]
        state = runpy.run_path(str(script), run_name="__main__")
    finally:
        sys.argv = before
        sys.path[:] = path
    if candidate is None and baseline.read_bytes() != repo.need("first_pairs").read_bytes():
        raise ValueError("baseline pairing differs")
    # Reuse the same length rules and function objects as the baseline pass.
    return state["measure"].__globals__, rows(baseline)


def build(st, original, map_path, listing):
    existing=dict(st['pair'])
    assert len(original)==len(st['F']) and existing=={int(r['ours'],16):int(r['orig'],16)for r in original if r['st']=='M'}
    print('first pass checked', flush=True)
    ctx=engine.engine(st['pe_n'],st['pe_o'],map_path,listing,existing)
    if set(ctx.I.N) != set(st['F']) or len(ctx.I.O) != len(original):
        raise ValueError('the pairing and the structural analysis cover different entries'+engine.listed(
            ['in the build, '+hx(a)for a in sorted(set(ctx.I.N)^set(st['F']))]))
    prior=ctx.Match().run(order=False)
    gate,outputs=assess(ctx,prior,existing)
    print('order gate',gate,flush=True)
    matched=ctx.Match().run() if gate else prior
    paths=engine.chain_index(matched)
    refs=engine.cross_refs(ctx,prior)
    hits=engine.c08_entries(ctx,existing)
    if gate:matched.witness()
    records={};frozen=[]
    def at(a,b=None):
        return engine.listed(['in the build, '+hx(a)+('; in the original, '+hx(b)if b else '')])
    for line,r in enumerate(original,2):
        a=int(r['ours'],16)
        if a in existing:
            if existing[a] not in matched.options(a):
                raise ValueError('the first pass and the structure give different partners'+at(a,existing[a]))
            continue
        assert r['st']==r['orig']=='-'
        opts=prior.options(a)
        path=paths.get(a,())
        y=matched.m.get(a)
        required=len(opts)>1
        if not path and (not required or gate):raise ValueError('nothing leads to this function'+at(a))
        selected=decide(gate,required,y,opts)
        if y:
            dep,only,count,cand,slots,compatible,peers=engine.sensitivity(ctx,a,[y],prior,refs)
            assert bool(dep)==required and count==len(opts) and cand==engine.hx(opts)
            if not st['same_at'](st['F'][a],y):raise ValueError('the partners have different code'+at(a,y))
        else:
            only=slots=peers='-'
        if selected:st['pair'][a]=selected
        record=(int(required),only,engine.hx(opts),slots,peers,'>'.join(t['rule']for t in path)or '-',
                json.dumps(path,ensure_ascii=False,separators=(',',':')),hx(y),int(a in hits))
        records[a]=record
        frozen.append((line,r['ours'],r['group'],r['size_n'],r['st'],r['orig']))
    assert len(set(st['pair'].values()))==len(st['pair'])
    st['paired_starts']=sorted(st['pair'])
    outputs['evidence/c07_frozen.tsv']=emit('source_line ours group size_n st orig',frozen)
    lengths=[];out=[]
    for line,r in enumerate(original,2):
        a=int(r['ours'],16)
        y=st['pair'].get(a)
        entry=st['F'][a]
        sn,so=entry.n,st['osize'].get(y,0)
        rule='same'
        if y and sn!=so:
            sn,so=st['measure'](entry,y,so,'M')
            rule=st['length_audit'][-1][7]
        if y and (sn!=so or not sn):raise ValueError('the length of the partners is not certain'+at(a,y))
        if a in existing:
            if (sn,so)!=(int(r['size_n']),int(r['size_o'])):
                raise ValueError('the first pass and the structure give different lengths'+at(a,y))
            rec=(0,0,'-','-','-','-','[]','-',0)
            how=r['how']
        else:
            rec=records[a]
            assert entry.n==int(r['size_n'])
            how='start_'+rec[5].split('>')[-1] if y else '-'
            if y and entry.n!=st['osize'].get(y,0):
                lengths.append((line,hx(a),hx(y),entry.n,st['osize'].get(y,0),sn,so,rule,sn-entry.n))
            if not y:rule='unresolved'
        extra=('439',line,hx(y),'M' if y else '-',how,'1.0000' if y else r['ratio'],sn,so,rule,
               rec[0],rec[1],int(gate),*rec[2:])
        out.append((*[r[k]for k in PREFIX],*extra))
    outputs['fpair_r439.tsv']=emit(PREFIX+EXTRA,out)
    outputs['evidence/lengths.tsv']=emit('line x y short funcmap native_n native_o rule extra',lengths)
    ends=sorted({(t[0],t[1],t[14].partition(' ')[2])for t in st['length_audit']if t[14].startswith('outside-M')})
    if ends:
        outputs['evidence/ends.tsv']=emit('x y calls_and_jumps_out',ends)
    if matched.idle:
        outputs['evidence/idle_states.tsv']=emit('handler_n handler_o table_n table_o states_n states_o',
                                                 [(*map(hx,t[:4]),*t[4:])for t in matched.idle])
    return outputs


def save(folder, results):
    for name, data in results.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            if stream.write(data) != len(data):
                raise OSError("short write")
        if path.read_bytes() != data:
            raise OSError("read-back mismatch")


def totals(records, suffix=""):
    """Count the rows and measure only matched, non-funclet entry addresses."""
    status = Counter(r["st" + suffix] for r in records)
    if not records or set(status) - {"M", "D", "-"}:
        raise ValueError("empty pairing or unknown status")
    xy = sorted((int(r["ours"], 16), int(r["orig" + suffix], 16))
                for r in records if r["st" + suffix] == "M" and r["group"] != "funclet")
    return (len(records), status["M"], status["D"], status["-"],
            len(xy), sum(x == y for x, y in xy))


def other_entry(table, exe):
    """The entry points of the build and of the original must lead to a pair of functions.  Returns what is wrong, or nothing."""
    x, y = (p.image_base + p.entry_rva for p in (PE(str(exe)), PE(str(repo.need("original_exe")))))
    ours = next((r for r in table if int(r["ours"], 16) == x), None)
    if ours and ours["st_439"] == "M" and int(ours["orig_439"], 16) == y:
        return ""
    theirs = next((r for r in table if r["orig_439"] != "-" and int(r["orig_439"], 16) == y), None)
    return "the build starts at %06X (%s), the original at %06X (%s)" % (
        x, ours["name"] if ours else "not the start of a function", y, theirs["name"] if theirs else "not paired")


def other_slots(result):
    """The start-up functions that the build calls in another order than the original, as lines of a message"""
    def evidence(name):
        return list(csv.DictReader(io.StringIO(result["evidence/%s.tsv" % name].decode("utf-8")), delimiter="\t"))
    ours, theirs = (int(r["nonempty"]) for r in evidence("loops"))
    count = "in the build, %d start-up functions are called; in the original, %d" % (ours, theirs)
    return [count] * (ours != theirs) + [
        engine.leads("the address at " + r["slot_n"], r["x"], "the address at " + r["slot_o"], r["y"])
        for r in evidence("slots") if r["acceptable"] == "0"]


def in_brackets(name):
    """The name of a function for a message.  A long one loses its middle; the complete one stands in fpair.tsv"""
    name = name if len(name) <= 60 else name[:25] + "..." + name[-32:]
    return " " + (name if name.startswith("(") and name.endswith(")") else "(%s)" % name)


def with_names(lines, records):
    """Adds the names of functions to the addresses of a message.  A line speaks of the build first, and then of the original.
    Only the first pass gives names to functions of the original."""
    def index(side, size, used):
        return sorted((int(r[side], 16), int(r[side], 16) + int(r[size]), in_brackets(r["name"])) for r in used)
    ours = index("ours", "size_n", records)
    theirs = index("orig", "size_o", [r for r in records if r["st"] == "M"])

    def names(table):
        def add(m):
            at = int(m[0], 16)
            i = bisect.bisect_right(table, (at, float("inf"))) - 1
            return m[0] + (table[i][2] if i >= 0 and at < table[i][1] else "")
        return add

    found = []
    for line in lines:
        build_side, there, original_side = line.partition("in the original")
        found.append(re.sub(r"\b[0-9A-F]{6}\b", names(ours), build_side) + there
                     # a place of the original is in the function whose partner the first half names
                     + re.sub(r"(?<! at )\b[0-9A-F]{6}\b", names(theirs), original_side))
    return found


def references(state):
    """Where the functions lead that have the same machine code as their partners: every call, jump and address of code, also in
    the function tables that they name.  Yields (place, kind, target, place in the original, target there)."""
    F, seen = state["F"], set()
    for a, b in sorted(state["pair"].items()):
        if not state["same_at"](F[a], b):
            continue
        for k, kind, t in F[a].refs:
            u = state["odword"](b + k)
            if kind == "rel":
                u = u + b + k + 4 & 0xFFFFFFFF
            if state["tva_n"] <= t < state["tend_n"]:
                yield a + k, kind[0], t, b + k, u
            elif kind == "abs" and state["datas"].get(t, "").startswith("??_7") and (t, u) not in seen:
                seen.add((t, u))
                for s in range(0, state["nxt"].get(t, t + 4) - t, 4):
                    x, y = state["pe_n"].u32(t + s), state["pe_o"].u32(u + s)
                    if x not in F or y is None:
                        break
                    yield t + s, "a", x, u + s, y


def first_pass(state, records):
    """What the first pass shows, as [(title, lines of a message)]: the functions with other code, and the places that lead to
    another function than in the original.  A wrong call gives a wrong partner to the function that it leads to.  So such a
    function is not one with other code if the first pass knows the right partner."""
    F, pair, starts = state["F"], state["pair"], sorted(state["F"])
    differ = [(int(r["ours"], 16), int(r["orig"], 16), r) for r in records if r["st"] == "D"]
    twice = {b for b, n in Counter(pair.values()).items() if n > 1}
    if not differ and not twice:
        return []
    same, unclear = {a: b for a, b in pair.items() if state["same_at"](F[a], b)}, set()
    rest = sorted(set(state["ostarts"]) - set(same.values()))
    for b in {b for _, b, r in differ if r["how"] in ("call", "weak")} - set(same.values()):
        code = [z for z in starts if z not in pair and F[z].n == state["osize"].get(b) and state["same_at"](F[z], b)]
        if len(code) == 1 and [o for o in rest if state["same_at"](F[code[0]], o)] == [b]:
            same[code[0]] = b                           # both sides have one function with this code, so they are partners
        elif code:
            unclear.add(b)
    often = Counter(same.values())
    known = {a: b for a, b in same.items() if often[b] == 1}
    peers = {b: a for a, b in known.items()}

    def owner(at, table, length):
        i = bisect.bisect_right(table, at) - 1
        return table[i] if i >= 0 and at < table[i] + length(table[i]) else None

    left, right, wrong, leads = sorted(known), sorted(peers), [], {}
    for place, kind, t, there, u in references(state):
        x, y = owner(t, left, lambda a: F[a].n), owner(u, right, lambda b: F[peers[b]].n)
        spots = engine.spot(state["pe_n"], place, kind), engine.spot(state["pe_o"], there, kind)
        leads.setdefault((t, u), engine.leads(spots[0], t, spots[1], u))
        if x is None and y is None or x is not None and known[x] == y and t - x == u - y:
            continue                                    # nothing is known about both targets, or they are partners
        wrong.append(engine.leads(spots[0], t, spots[1], u))
    other = []
    for a, b, r in differ:
        call = r["how"] == "call" and leads.get((a, b))
        if call and b in peers:
            continue                                    # the line about the call says it
        other.append("%s in the build, %s in the original%s" % (hx(a), hx(b), in_brackets(r["name"])))
        if call and (float(r["ratio"]) < 0.7 or b in unclear):          # perhaps the code is right, and only the call is wrong
            other += with_names([call], records)
    called = {int(r["ours"], 16) for r in records if r["how"] == "call"}        # these pairs come from a call or an address
    several = [a in called and leads.get((a, b)) or "in the build, %s; in the original, %s" % (hx(a), hx(b))
               for b, a in sorted((b, a) for a, b in {**pair, **same}.items())
               if often[b] > 1 and a in same or b in twice and not other and not wrong]
    found = (("the first pass contains code differences", other),
             ("the code leads to other places", with_names(wrong, records)),
             ("the first pass gives the same partner to several functions", with_names(several, records)))
    return [(title, lines) for title, lines in found if lines]


def extend_candidate(state, records, map_path, listing):
    """Keep the first pass if a candidate cannot meet the full-image requirements.  Returns the tables, and the reasons if there
    are none: [(title, lines of a message)]"""
    lost = ["in the build, " + hx(a) for a in state["resync_n_fail"]]
    lost += ["in the original, " + hx(a) for a, (items, _) in sorted(state["resync_o"].items()) if not items]
    if lost:
        return {}, [("these functions could not be disassembled, see fpair_summary.txt", with_names(lost, records))]
    reasons = first_pass(state, records)
    if reasons:
        return {}, reasons
    try:
        result = build(state, records, map_path, listing)
    except (ValueError, AssertionError, KeyError, IndexError, TypeError, struct.error, engine.Unsupported) as error:
        # Structural pairing needs a complete partition and a consistent witness.
        # An aborted pass cannot supply additional rows to the first pass.
        title, *lines = str(error).split("\n")
        if not lines:                                   # a check without a message of its own
            where = traceback.extract_tb(error.__traceback__)[-1]
            title = "%s (%s, %s:%d)" % (title or "the structure of the code is not as expected", type(error).__name__,
                                        Path(where.filename).name, where.lineno)
        return {}, [(title, with_names(lines, records))]
    result["fpair_extended.tsv"] = result.pop("fpair_r439.tsv")
    return result, []


def pairing_index(inputs, result):
    rows = [(name, repo.sha256(path)) for name, path in inputs]
    for key, filename in (("counts", "counts.tsv"), ("extended_pass", "fpair_extended.tsv"),
                          ("idle_states", "evidence/idle_states.tsv")):
        if filename in result:
            rows.append((key, hashlib.sha256(result[filename]).hexdigest()))
    return emit("input sha256", rows)


def experiment(build_folder):
    """Measure a fresh build independently of the archived tables and boundary annotation."""
    import verify

    run = verify.Run("pair-build", build_folder)
    folder = run.out
    if run.edited:
        raise SystemExit("The source is not the one of this build: %s.\n"
                         "The pairing finds its candidates through the source.  Restore it, or build again."
                         % verify.some(run.edited))
    run.images()
    if any(row[2] == "differs" for row in run.rows):
        raise SystemExit("the product and the baseline image of this build do not belong together")
    db = original_db.ensure()
    run.annotated(db)
    annotations = folder / "fcmp.tsv"
    if not rows(annotations):
        raise SystemExit("no annotated functions, check the source and assembly listings")
    listing = folder / "raw.dis"
    original_db.objdump(run.exe, listing, True)
    state, records = base_state(folder, listing, db / "original.dis", db / "funcmap.txt",
                                candidate=(run.exe, run.map, annotations))
    figures = [("first", *totals(records))]
    result, reasons = extend_candidate(state, records, run.map, listing)
    for r in csv.DictReader(io.StringIO(result.get("evidence/idle_states.tsv", b"").decode("utf-8")), delimiter="\t"):
        print("note: the exception table at %s has %s states, the original's at %s has %s.  The other states name no action of "
              "their own.  verify.py compares the tables" % (r["table_n"], r["states_n"], r["table_o"], r["states_o"]))
    if result:
        table = result["fpair_extended.tsv"].decode("utf-8")
        extended = list(csv.DictReader(io.StringIO(table), delimiter="\t", quoting=csv.QUOTE_NONE))
        if len(extended) != len(records):
            raise ValueError("extended pairing changed the population")
        figures.append(("extended", *totals(extended, "_439")))
        if figures[-1][3] or figures[-1][4]:
            open_rows = [(r["ours"], "has no partner" if r["st_439"] == "-" else "has other code than its partner")
                         for r in extended if r["st_439"] != "M"]
            reasons = [("the extended pass leaves differences or unresolved rows",
                        with_names(other_slots(result) + ["in the build, %s %s" % x for x in open_rows], records))]
        elif other_entry(extended, run.exe):
            reasons = [(other_entry(extended, run.exe), [])]
    if reasons:
        result["incomplete.txt"] = "".join(title + "\n" + "".join("  %s\n" % x for x in lines)
                                           for title, lines in reasons).encode("utf-8")
    result["counts.tsv"] = emit("pass rows M D unpaired matched_entries same_address", figures)
    inputs = [("original", run.original), ("baseline", run.exe), ("map", run.map),
              ("product", run.product), ("function_map", db / "funcmap.txt"),
              ("annotations", annotations), ("first_pass", folder / "fpair.tsv")]
    result["inputs.tsv"] = pairing_index(inputs, result)
    save(folder, result)
    for step, n, m, d, unpaired, entries, same in figures:
        print("%s: rows %d, M %d, D %d, unpaired %d, equal entry addresses %d/%d" %
              (step, n, m, d, unpaired, same, entries))
    if reasons:
        most = 22 // len(reasons) - 2                   # check_build.py shows 24 lines of a tool
        for title, lines in reasons:
            print("Incomplete:", title)
            for line in lines[:most]:
                print("  " + line)
            if len(lines) > most:
                print("  and %d more, see %s" % (len(lines) - most, repo.show(folder / "incomplete.txt")))
        return 2
    print("Research result only. No archived output was used as a target.")
    return 0


def main():
    if not __debug__:
        raise SystemExit("Use python -I -B -X utf8 tools/verify/pair_all.py without -O")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--build", type=Path, help="an existing build directory with its own map, cod/ and final/")
    options = parser.parse_args()
    if options.build is not None:
        return experiment(options.build)
    for key in ("original_exe", "base_exe", "base_map", "first_pairs", "annotations", "pairs"):
        repo.archived(key)                              # stops if this is another file
    return replay()


def replay():
    """The tables of the archived build once more, from its own files."""
    db = original_db.ensure()
    folder = repo.new_work_dir("pair-all")
    listing = folder / "raw.dis"
    original_db.objdump(repo.need("base_exe"), listing, True)
    state, records = base_state(folder, listing, db / "original.dis", db / "funcmap.txt")
    result, reasons = extend_candidate(state, records, repo.need("base_map"), listing)
    if reasons:
        raise SystemExit("The pairing is not complete:\n" + "\n".join("%s\n  %s" % (t, "\n  ".join(x[:20])) for t, x in reasons))
    paired = result["fpair_extended.tsv"]
    save(folder, result)
    if paired != repo.need("pairs").read_bytes():
        raise SystemExit("The archived table differs from the one in " + repo.show(folder))
    table = rows(folder / "fpair_extended.tsv")
    _, n, m, d, unpaired, *_ = ("", *totals(table, "_439"))
    problem = "%d of %d rows have a partner with equal code" % (m, n) if m != n else other_entry(table, repo.need("base_exe"))
    if problem:
        raise SystemExit("Not every function is paired: " + problem)
    print("PASS", n, "paired rows", hashlib.sha256(paired).hexdigest(), repo.show(folder))


if __name__ == "__main__":
    repo.run(main)
