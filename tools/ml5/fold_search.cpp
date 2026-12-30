// Searches places for unused functions, so that the linker keeps the wanted members of identical functions.
//
// fold_plan.py writes the input.  docs/folding.md explains the sort and the merging that this program repeats.
//
// fold_search.py compiles this program, starts it several times and tells it what to do.  You can also compile it yourself:
//     clang++ -O3 -march=native -o fold_search.exe fold_search.cpp            (about twice as fast)
//
// Usage: fold_search INPUT START SEED
//     INPUT             search.in
//     START             start-1.txt and so on, or a file that this program has saved
// It reads commands from the standard input and answers each with one line:
//     branch SECONDS             looks for a good branch (see below).  The energy of the best one, and the number of tried ones
//     large RUNS                 a part is large if it has more runs of equal elements with members of groups than this
//     measure SECONDS            how often each group is right in a random walk in this branch, and each forbidden pair avoided
//     weights W W ...            what a wrong group costs, for every group and every forbidden pair.  The cost now
//     run TEMPERATURE SECONDS    steps at this temperature.  The cost, the number of wrong groups, and the lowest number so far
//     load FILE, save FILE       another arrangement; the best one since the last other command.  Its number of wrong groups.
//                                For a saved one, the program counts it again in the simple way
//
// The sort is the quicksort of the linker's library.  Which of several equal keys comes first depends on the pivots of the large
// parts and on the exchanges in every part.  A branch is a set of pivots and ends of the large parts, together with the number
// of functions of each kind in each segment.  Inside a branch, a step moves functions inside their segment and keeps their kinds.
// In many branches some groups are never right, or two groups are never right together.  A random walk shows it.  If every wrong
// group of a sample makes it X times rarer, ln(1 + X (1 - p) / p) tells how rare it is that a group, right in the share p of the
// samples, is right.  The energy of a branch is the sum over the groups, and over the pairs that are seldom right together.
//
// A step only repeats what it changes.  Each part of the sort is kept with its places of exchange.  If elements of its input
// change and the pivot stays, only these exchanges are corrected, and the two parts behind it get lists of changed elements.  A
// part without a group is never sorted.  Every changed word is noted, so that a step can be taken back.  From time to time the
// program repeats the whole sort and the merging in the simple way and compares the results.
#define _CRT_SECURE_NO_WARNINGS             // Microsoft's compiler complains about fopen and scanf otherwise
#define _SECURE_SCL 0                       // and this version of it would check every access to a vector
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <string>
#include <utility>
#include <vector>
using namespace std;

typedef unsigned int u32;
typedef unsigned long long u64;
typedef vector<int> Ints;
typedef pair<int, int> Two;

static void stop(const char *text)
{
    fprintf(stderr, "%s\n", text);
    exit(1);
}

static double seconds() { return (double)clock() / CLOCKS_PER_SEC; }

static u64 randomState = 88172645463325252ULL;

static u32 rnd()
{
    randomState ^= randomState << 13;
    randomState ^= randomState >> 7;
    randomState ^= randomState << 17;
    return (u32)(randomState >> 16);
}

static int below(int limit) { return (int)(rnd() % (u32)limit); }
static double chance() { return rnd() / 4294967296.0; }

// ---- the input -------------------------------------------------------------------------------------------------------

struct Reference { u32 position, flags; int kind, target, storage, value; };    // kind 0: candidate, 1: special, 2: name, 3: data

static int n, m;                            // number of candidates in the list without new functions, and of all; numbered from 1
static vector<u32> rankOf;                  // by candidate: the place of its sort key among all keys
static vector<char> live, fits;             // is it used?  may it be the one that is kept?
static Ints area, content, flagsOf;
static vector<vector<Reference> > refs;
static Ints order;                          // the candidates in the order of the link, without new functions
static Ints front, segment;                 // by place: how many candidates of the list stand in front; the number of its segment
static vector<u32> placeRank;               // by place: the rank of a new function there
static vector<Ints> groups;                 // the members of every group
static Ints groupOf;                        // by candidate: its group or -1
static vector<Two> pairs;                   // candidates that must not both be kept
static int total;                           // number of new functions
static Ints at;                             // the place of every new function
static vector<char> manyLive;               // by rank: do several live candidates have it?

static int number(FILE *f)
{
    int c = getc(f);
    while (c == ' ' || c == '\n' || c == '\r') c = getc(f);
    bool minus = c == '-';
    if (minus) c = getc(f);
    if (c < '0' || c > '9') stop("the input ends too early or is damaged");
    u32 x = 0;
    for (; c >= '0' && c <= '9'; c = getc(f)) x = x * 10 + (c - '0');
    return minus ? -(int)x : (int)x;
}

static void readInput(const char *path)
{
    FILE *f = fopen(path, "rb");
    if (!f) stop("cannot open the input");
    n = number(f); m = number(f);
    rankOf.resize(m + 1); live.resize(m + 1); fits.resize(m + 1); refs.resize(m + 1);
    area.resize(m + 1); content.resize(m + 1); flagsOf.resize(m + 1); groupOf.assign(m + 1, -1);
    u32 last = 0;
    for (int v = 1; v <= m; v++) {
        rankOf[v] = number(f); live[v] = number(f) != 0; area[v] = number(f); content[v] = number(f); flagsOf[v] = number(f);
        last = max(last, rankOf[v]);
        refs[v].resize(number(f));
        for (size_t i = 0; i < refs[v].size(); i++) {
            Reference &r = refs[v][i];
            r.position = number(f); r.flags = number(f); r.kind = number(f);
            r.target = number(f); r.storage = number(f); r.value = number(f);
        }
    }
    order.resize(n);
    for (int i = 0; i < n; i++) order[i] = number(f);
    front.resize(number(f)); segment.resize(front.size()); placeRank.resize(front.size());
    for (size_t p = 0; p < front.size(); p++) { front[p] = number(f); segment[p] = number(f); placeRank[p] = number(f); }
    groups.resize(number(f));
    for (size_t g = 0; g < groups.size(); g++) {
        groups[g].resize(number(f));
        for (size_t i = 0; i < groups[g].size(); i++) {
            int v = groups[g][i] = number(f);
            fits[v] = number(f) != 0;
            groupOf[v] = (int)g;
        }
    }
    total = number(f);
    pairs.resize(number(f));
    for (size_t i = 0; i < pairs.size(); i++) { pairs[i].first = number(f); pairs[i].second = number(f); }
    fclose(f);
    Ints count(last + 2, 0);
    manyLive.assign(last + 2, 0);
    for (int i = 0; i < n; i++) if (live[order[i]] && ++count[rankOf[order[i]]] > 1) manyLive[rankOf[order[i]]] = 1;
}

static void readStart(const char *path)
{
    FILE *f = fopen(path, "rb");
    int bad;
    if (!f || fscanf(f, "bad %d", &bad) != 1) stop("cannot read the start");
    at.resize(total);
    for (int i = 0; i < total; i++) {
        at[i] = number(f);
        if (at[i] < 0 || at[i] >= (int)front.size()) stop("the start names places that the input does not have");
    }
    fclose(f);
}

// ---- the simple way --------------------------------------------------------------------------------------------------

struct Item { u32 rank; int id; };          // id 0: a new function

static vector<Item> items;
static Ints direct, touched, onPath;        // direct: by candidate, what replaces it or 0

static int keptFor(int v)                   // a number above m is a name, not a candidate
{
    while (v <= m && direct[v]) v = direct[v];
    return v;
}

static void sortItems()                     // the qsort of the library, step by step
{
    vector<Two> todo(1, Two(0, (int)items.size() - 1));
    Item *p = &items[0];
    while (!todo.empty()) {
        int left = todo.back().first, right = todo.back().second;
        todo.pop_back();
        if (right - left < 8) {
            for (int end = right; end > left; end--) {
                int best = left;
                for (int i = left + 1; i <= end; i++) if (p[i].rank > p[best].rank) best = i;
                swap(p[best], p[end]);
            }
            continue;
        }
        int pivot = (left + right + 1) / 2;
        if (p[left].rank > p[pivot].rank) swap(p[left], p[pivot]);
        if (p[left].rank > p[right].rank) swap(p[left], p[right]);
        if (p[pivot].rank > p[right].rank) swap(p[pivot], p[right]);
        int low = left, high = right;
        for (;;) {
            u32 k = p[pivot].rank;
            for (low++; low <= right && p[low].rank <= k; low++) {}
            for (high--; high > pivot && p[high].rank > k; high--) {}
            if (high < low) break;
            swap(p[low], p[high]);
            if (high == pivot) pivot = low;
        }
        while (high > left && p[high].rank == p[pivot].rank) high--;
        if (low < right) todo.push_back(Two(low, right));
        if (left < high) todo.push_back(Two(left, high));
    }
}

static void replaceBy(int x, int y)         // x stays, y goes, and the same for what they refer to
{
    if (x == y) return;
    if (x > m || y > m || direct[x] || direct[y]) stop("conflicting replacements");
    direct[y] = x;
    touched.push_back(y);
    for (size_t i = 0; i < refs[x].size(); i++) {
        const Reference &r = refs[x][i], &s = refs[y][i];
        if (!(r.flags & 0x6000000) && r.kind != 1) replaceBy(keptFor(r.target), keptFor(s.target));
    }
}

static bool compare(int x, int y, int depth, u32 &lowest)       // replaces y by x if they are equal
{
    if (x == y) { lowest = 0xFFFFFFFF; return true; }
    lowest = 0;
    if (x > m || y > m) return false;
    if (onPath[x] || onPath[y]) { lowest = onPath[x]; return onPath[x] == onPath[y]; }
    if (area[x] != area[y] || rankOf[x] != rankOf[y] || flagsOf[x] != flagsOf[y]) return false;
    if (refs[x].size() != refs[y].size()) return false;
    onPath[x] = onPath[y] = depth;
    u32 low = 0xFFFFFFFF;
    bool equal = true;
    for (size_t i = 0; equal && i < refs[x].size(); i++) {
        const Reference &r = refs[x][i], &s = refs[y][i];
        if (r.position != s.position || ((r.flags ^ s.flags) & 0x1FFFFFF)) equal = false;
        else if (r.kind == 2) equal = s.kind == 2 && r.target == s.target;
        else if (r.kind != 1 || s.kind != 1) {
            u32 inner;
            equal = compare(keptFor(r.target), keptFor(s.target), depth + 1, inner);
            low = min(low, inner);
        }
    }
    equal = equal && content[x] == content[y];
    for (size_t i = 0; equal && i < refs[x].size(); i++) {
        const Reference &r = refs[x][i], &s = refs[y][i];
        bool alike = r.storage == s.storage || (r.storage == 3 && s.storage == 6) || (r.storage == 6 && s.storage == 3);
        equal = alike && r.value == s.value;
    }
    onPath[x] = onPath[y] = 0;
    if (!equal) return false;
    if ((u32)depth <= low) replaceBy(x, y);
    lowest = low;
    return true;
}

static void forget()                        // the replacements
{
    for (size_t i = 0; i < touched.size(); i++) direct[touched[i]] = 0;
    touched.clear();
}

static int solveSimply(vector<char> *wrong)
{
    Ints places(at);
    sort(places.begin(), places.end());
    items.resize(n + total);
    size_t k = 0, w = 0;
    for (int i = 0; i <= n; i++) {
        for (; k < places.size() && front[places[k]] == i; k++, w++) { items[w].rank = placeRank[places[k]]; items[w].id = 0; }
        if (i < n) { items[w].rank = rankOf[order[i]]; items[w].id = order[i]; w++; }
    }
    sortItems();
    forget();
    for (size_t i = 0, j; i < items.size() && items[i].id && live[items[i].id]; i = j) {
        for (j = i + 1; j < items.size() && items[j].rank == items[i].rank; j++) {}
        if (!manyLive[items[i].rank]) continue;
        for (size_t x = i; x < j; x++)
            for (size_t y = x + 1; y < j && !direct[items[x].id]; y++) {
                u32 lowest;
                if (!direct[items[y].id]) compare(items[x].id, items[y].id, 1, lowest);
            }
    }
    int bad = 0;
    if (wrong) wrong->assign(groups.size(), 0);
    for (size_t g = 0; g < groups.size(); g++)
        if (!fits[keptFor(groups[g][0])]) { bad++; if (wrong) (*wrong)[g] = 1; }
    for (size_t i = 0; i < pairs.size(); i++)
        if (keptFor(pairs[i].first) == pairs[i].first && keptFor(pairs[i].second) == pairs[i].second) {
            bad++;
            if (wrong) (*wrong)[groupOf[pairs[i].second]] = 1;
        }
    return bad;
}

// ---- the fast way ----------------------------------------------------------------------------------------------------
// An element is one word: the rank, and below it the candidate, 0 for a new function.  For every depth of the sort and every
// place of the list there is one word each of before, exchangeLeft and exchangeRight.  A part from l to r at the depth d uses the
// words from l to r.

static const int ID_BITS = 15, DEPTH = 96, SMALL = 32, WORDS = 8;
static const u32 ID = (1u << ID_BITS) - 1;
static int N;                               // length of the sorted list
static u32 *before;                         // a part behind the choice of the pivot, before the exchanges
static u32 *exchangeLeft, *exchangeRight;   // the places that are exchanged; the first go up, the second go down
static u32 *about;                          // WORDS for a part: pivot rank, begin of the right part, last place that the search
                                            // from the right has seen, end of the left part, number of exchanges, and the first,
                                            // middle and last element of the input
static u32 *spare;                          // memory for the functions below, used like a stack
static u64 *spareChanges;

struct Old { u32 *p, was; };
static vector<Old> journal;                 // every changed word, to take a step back

static inline void put(u32 *p, u32 value)
{
    if (*p == value) return;
    Old o = { p, *p };
    journal.push_back(o);
    *p = value;
}

static vector<u32> sorted;                  // the sorted list, where members of groups stand
static vector<Two> runs;                    // the ranks with members of groups: places from .. to in the sorted list
static Ints runAt, runPlaces, runStarts;    // by place: its run or -1; places of runs in front; runs that begin in front
static Ints changedRuns, runStamp;
static int turn = 0;
static Ints exchangeStamp;
static int exchangeTurn = 0;
static int mostRuns = 12;                   // no other pivot and no other ends for a part with more runs than this
static bool givenUp = false;                // the step would need them

static inline u32 rankIn(u32 e) { return e >> ID_BITS; }
static inline bool hasRuns(int l, int r) { return runPlaces[r + 1] != runPlaces[l]; }
static inline bool isLarge(int l, int r) { return r >= l && runStarts[r + 1] - runStarts[l] > mostRuns; }

static inline void setSorted(int i, u32 e)
{
    if (sorted[i] == e) return;
    put(&sorted[i], e);
    int r = runAt[i];
    if (r >= 0 && runStamp[r] != turn) { runStamp[r] = turn; changedRuns.push_back(r); }
}

static void sortSmall(u32 *p, int size)
{
    int todo[2 * SMALL][2], left = 0, right = size - 1, count = 0;
    todo[count][0] = left; todo[count++][1] = right;
    while (count) {
        count--;
        left = todo[count][0]; right = todo[count][1];
        if (right - left < 8) {
            for (int end = right; end > left; end--) {
                int best = left;
                for (int i = left + 1; i <= end; i++) if (rankIn(p[i]) > rankIn(p[best])) best = i;
                swap(p[best], p[end]);
            }
            continue;
        }
        int pivot = (left + right + 1) / 2;
        if (rankIn(p[left]) > rankIn(p[pivot])) swap(p[left], p[pivot]);
        if (rankIn(p[left]) > rankIn(p[right])) swap(p[left], p[right]);
        if (rankIn(p[pivot]) > rankIn(p[right])) swap(p[pivot], p[right]);
        int low = left, high = right;
        u32 k = rankIn(p[pivot]);
        for (;;) {
            for (low++; low <= right && rankIn(p[low]) <= k; low++) {}
            for (high--; high > pivot && rankIn(p[high]) > k; high--) {}
            if (high < low) break;
            swap(p[low], p[high]);
            if (high == pivot) pivot = low;
        }
        while (high > left && rankIn(p[high]) == k) high--;
        if (low < right) { todo[count][0] = low; todo[count++][1] = right; }
        if (left < high) { todo[count][0] = left; todo[count++][1] = high; }
    }
}

static void sortPart(int d, int l, int r, const u32 *in, bool known);
static void changePart(int d, int l, int r, u64 *changes, int count);

static inline u32 inputOf(int d, int l, int r, int x)           // the element at the place x of the part's present input
{
    if (r - l + 1 > SMALL) {
        const u32 *a = about + ((size_t)d * N + l) * WORDS;
        if (x == l) return a[5];
        if (x == l + (r - l + 1) / 2) return a[6];
        if (x == r) return a[7];
    }
    return before[(size_t)d * N + x];
}

static void smallPart(int l, int size, const u32 *in)
{
    u32 t[SMALL];
    memcpy(t, in, size * sizeof(u32));
    sortSmall(t, size);
    for (int i = 0; i < size; i++) setSorted(l + i, t[i]);
}

static void nextPart(int d, int l, int r, const u32 *in, bool known)        // known: this part was there before the step, too
{
    if (givenUp || r < l || !hasRuns(l, r)) return;
    int size = r - l + 1, count = 0;
    if (size == 1) { setSorted(l, in[0]); return; }
    if (!known || size <= SMALL) {
        if (!known || memcmp(before + (size_t)d * N + l, in, size * sizeof(u32))) sortPart(d, l, r, in, known);
        return;
    }
    u64 *changes = spareChanges;
    for (int i = 0; i < size; i++) {
        if (inputOf(d, l, r, l + i) == in[i]) continue;
        if (count >= size / 4) { sortPart(d, l, r, in, true); return; }
        changes[count++] = (u64)(l + i) << 32 | in[i];
    }
    if (!count) return;
    spareChanges += count;
    changePart(d, l, r, changes, count);
    spareChanges = changes;
}

static void sortPart(int d, int l, int r, const u32 *in, bool known)
{
    if (d >= DEPTH) stop("the sort is too deep");
    int size = r - l + 1;
    u32 *p = before + (size_t)d * N + l;
    if (size <= SMALL) {
        for (int i = 0; i < size; i++) put(p + i, in[i]);
        smallPart(l, size, in);
        return;
    }
    u32 *t = spare;
    spare += size;
    memcpy(t, in, size * sizeof(u32));
    int middle = size / 2, last = size - 1;
    u32 e0 = t[0], e1 = t[middle], e2 = t[last];
    if (rankIn(t[0]) > rankIn(t[middle])) swap(t[0], t[middle]);
    if (rankIn(t[0]) > rankIn(t[last])) swap(t[0], t[last]);
    if (rankIn(t[middle]) > rankIn(t[last])) swap(t[middle], t[last]);
    u32 k = rankIn(t[middle]), limit = (k + 1) << ID_BITS;
    u32 *a = about + ((size_t)d * N + l) * WORDS;
    if (known && a[0] != k && isLarge(l, r)) { givenUp = true; spare = t; return; }
    // the elements above the pivot from the left meet the others from the right
    int *L = (int *)spare, *R = L + size + 2, nl = 0, nr = 0, c = 0;
    spare += 2 * (size + 2);
    for (int i = 1; i <= last; i++) { L[nl] = i; nl += t[i] >= limit; }
    L[nl] = last + 1;
    for (int i = last - 1; i > 0; i--) { R[nr] = i; nr += t[i] < limit; }
    R[nr] = 0;
    while (c < nl && c < nr && R[c] >= L[c]) c++;
    int low = L[c], high = c < nr ? R[c] : 0;
    if (c) { low = min(low, R[c - 1]); high = max(high, L[c - 1]); }
    for (int i = 0; i < size; i++) put(p + i, t[i]);
    u32 *left = exchangeLeft + (size_t)d * N + l, *right = exchangeRight + (size_t)d * N + l;
    for (int i = 0; i < c; i++) { put(left + i, l + L[i]); put(right + i, l + R[i]); swap(t[L[i]], t[R[i]]); }
    int end = high;
    while (end > 0 && rankIn(t[end]) == k) end--;
    bool leftKnown = known && (int)a[3] == l + end, rightKnown = known && (int)a[1] == l + low;
    if ((known && !leftKnown && (isLarge(l, a[3]) || isLarge(l, l + end))) ||
        (known && !rightKnown && (isLarge(a[1], r) || isLarge(l + low, r)))) { givenUp = true; spare = t; return; }
    put(a, k); put(a + 1, l + low); put(a + 2, l + high); put(a + 3, l + end); put(a + 4, c);
    put(a + 5, e0); put(a + 6, e1); put(a + 7, e2);
    for (int i = end + 1; i < low; i++) if (runAt[l + i] >= 0) setSorted(l + i, t[i]);
    nextPart(d + 1, l, l + end, t, leftKnown);
    nextPart(d + 1, l + low, r, t + low, rightKnown);
    spare = t;
}

// The places of exchange behind a change: some leave the list, as many come in.  All three lists go up (sign 1) or down (-1).
static void changeExchanges(u32 *list, int count, const int *gone, int nGone, const int *come, int nCome, int sign,
                            int *changed, int &nChanged)
{
    if (!nGone) return;
    int first = sign * min(sign * gone[0], sign * come[0]), final = sign * max(sign * gone[nGone - 1], sign * come[nCome - 1]);
    int s = 0, e = count;
    while (s < e) { int h = (s + e) / 2; if (sign * (int)list[h] < sign * first) s = h + 1; else e = h; }
    int begin = s, out = 0, g = 0, c = 0;
    int *fresh = (int *)spare;
    for (; s < count && sign * (int)list[s] <= sign * final; s++) {
        int x = list[s];
        while (c < nCome && sign * come[c] < sign * x) fresh[out++] = come[c++];
        if (g < nGone && gone[g] == x) { g++; continue; }
        fresh[out++] = x;
    }
    while (c < nCome) fresh[out++] = come[c++];
    if (out != s - begin) stop("the number of exchanges has changed");
    for (int i = 0, x = begin; i < out; i++, x++)
        if ((int)list[x] != fresh[i]) {
            put(list + x, fresh[i]);
            if (exchangeStamp[x] != exchangeTurn) { exchangeStamp[x] = exchangeTurn; changed[nChanged++] = x; }
        }
}

static int exchangeAt(const u32 *list, int count, int sign, int x)          // the number of the exchange with the place x
{
    int s = 0, e = count;
    while (s < e) { int h = (s + e) / 2; if (sign * (int)list[h] < sign * x) s = h + 1; else e = h; }
    return s;
}

static void changePart(int d, int l, int r, u64 *changes, int count)        // changes: place and new element, sorted by place
{
    if (givenUp) return;
    int size = r - l + 1;
    u32 *p = before + (size_t)d * N;
    if (size <= SMALL) {
        for (int i = 0; i < count; i++) put(p + (changes[i] >> 32), (u32)changes[i]);
        smallPart(l, size, p + l);
        return;
    }
    u32 *a = about + ((size_t)d * N + l) * WORDS, *mark = spare;
    int middle = l + size / 2, low = a[1], high = a[2], end = a[3], pairsNow = a[4], moreLeft = 0, moreRight = 0;
    u32 k = a[0], limit = (k + 1) << ID_BITS;
    bool again = false;
    for (int i = 0; i < count && !again; i++) {
        int x = (int)(changes[i] >> 32);
        again = x == l || x == middle || x == r;
        int more = ((u32)changes[i] >= limit) - (p[x] >= limit);
        if (x <= high) moreLeft += more; else moreRight += more;
    }
    if (again || moreLeft || moreRight) {   // another pivot, or other sizes of the parts behind
        u32 *in = spare;
        spare += size;
        memcpy(in, p + l, size * sizeof(u32));
        in[0] = a[5]; in[middle - l] = a[6]; in[size - 1] = a[7];
        for (int i = 0; i < count; i++) in[(int)(changes[i] >> 32) - l] = (u32)changes[i];
        sortPart(d, l, r, in, true);
        spare = mark;
        return;
    }
    // the exchanges
    u32 *left = exchangeLeft + (size_t)d * N + l, *right = exchangeRight + (size_t)d * N + l;
    int *goneL = (int *)spare, *comeL = goneL + count, *goneR = comeL + count, *comeR = goneR + count, *changed = comeR + count;
    int gl = 0, cl = 0, gr = 0, cr = 0, nChanged = 0;
    spare += 4 * count + pairsNow + 1;
    for (int i = 0; i < count; i++) {
        int x = (int)(changes[i] >> 32), y = (int)(changes[count - 1 - i] >> 32);
        bool was = p[x] >= limit, is = (u32)changes[i] >= limit;
        if (x <= high && was != is) { if (was) goneL[gl++] = x; else comeL[cl++] = x; }
        was = p[y] >= limit; is = (u32)changes[count - 1 - i] >= limit;
        if (y > high && was != is) { if (is) goneR[gr++] = y; else comeR[cr++] = y; }
    }
    for (int i = 0; i < count; i++) put(p + (changes[i] >> 32), (u32)changes[i]);
    exchangeTurn++;
    changeExchanges(left, pairsNow, goneL, gl, comeL, cl, 1, changed, nChanged);
    changeExchanges(right, pairsNow, goneR, gr, comeR, cr, -1, changed, nChanged);
    for (int i = 0; i < count; i++) {
        int x = (int)(changes[i] >> 32), c = -1;
        bool above = (u32)changes[i] >= limit;
        if (x <= high && above) c = exchangeAt(left, pairsNow, 1, x);
        if (x > high && !above) c = exchangeAt(right, pairsNow, -1, x);
        if (c >= 0 && exchangeStamp[c] != exchangeTurn) { exchangeStamp[c] = exchangeTurn; changed[nChanged++] = c; }
    }
    // what changes in the two parts behind
    u64 *toLeft = spareChanges, *toRight = toLeft + count + nChanged;
    int nl = 0, nr = 0;
    spareChanges = toRight + count + nChanged;
    bool hasLeft = end > l && hasRuns(l, end), hasRight = low < r && hasRuns(low, r), atEnd = false;
    for (int i = 0; i < count; i++) {
        int x = (int)(changes[i] >> 32);
        u32 e = (u32)changes[i];
        if (x <= high && e < limit) {
            atEnd = atEnd || x >= end;
            if (hasLeft && x <= end && inputOf(d + 1, l, end, x) != e) toLeft[nl++] = (u64)x << 32 | e;
        }
        if (x > high && e >= limit && hasRight && inputOf(d + 1, low, r, x) != e) toRight[nr++] = (u64)x << 32 | e;
    }
    for (int i = 0; i < nChanged; i++) {
        int x = left[changed[i]], y = right[changed[i]];
        atEnd = atEnd || x >= end;
        if (hasLeft && x <= end && inputOf(d + 1, l, end, x) != p[y]) toLeft[nl++] = (u64)x << 32 | p[y];
        if (hasRight && inputOf(d + 1, low, r, y) != p[x]) toRight[nr++] = (u64)y << 32 | p[x];
    }
    bool leftDone = false;
    if (atEnd) {                            // elements with the pivot's rank at the end of the left part belong to neither part
        int e = high;
        for (; e > l; e--) {
            u32 x = p[e] >= limit ? p[right[exchangeAt(left, pairsNow, 1, e)]] : p[e];
            if (rankIn(x) != k) break;
        }
        for (int x = e + 1; x <= high; x++)
            if (runAt[x] >= 0) setSorted(x, p[x] >= limit ? p[right[exchangeAt(left, pairsNow, 1, x)]] : p[x]);
        if (e != end && (isLarge(l, end) || isLarge(l, e))) { givenUp = true; spareChanges = toLeft; spare = mark; return; }
        if (e != end) {
            put(a + 3, e);
            u32 *in = spare;
            spare += e - l + 1;
            memcpy(in, p + l, (e - l + 1) * sizeof(u32));
            for (int c = 0; c < pairsNow && (int)left[c] <= e; c++) in[left[c] - l] = p[right[c]];
            nextPart(d + 1, l, e, in, false);
            leftDone = true;
        }
    }
    if (nl && !leftDone) { sort(toLeft, toLeft + nl); changePart(d + 1, l, end, toLeft, nl); }
    if (nr) { sort(toRight, toRight + nr); changePart(d + 1, low, r, toRight, nr); }
    spareChanges = toLeft;
    spare = mark;
}

// ---- which member of a group is kept ---------------------------------------------------------------------------------

static vector<u32> kept, isWrong;           // by group
static vector<char> linkedGroup, linkedRun; // groups whose members refer to members of other groups, or are referred to
static Ints linkedRuns, groupStamp, changedGroups;
static int groupTurn = 0;
static u32 wrongNow;                        // number of wrong groups and pairs
static vector<double> weight;               // by condition: first the groups, which have to be right, then the forbidden pairs
static Ints counts;                         // by place: number of new functions
static vector<u32> firstAt;                 // by place: where its first new function stands in the input of the sort

static void setKept(int g, int v)
{
    put(&kept[g], v);
    u32 wrong = !fits[v];
    if (wrong != isWrong[g]) { put(&isWrong[g], wrong); changedGroups.push_back(g); }
}

static inline bool isKept(int v) { return (int)kept[groupOf[v]] == v; }
static inline bool bothKept(const Two &x) { return isKept(x.first) && isKept(x.second); }

static void findKept()
{
    bool linked = false;
    for (size_t i = 0; i < changedRuns.size(); i++) {
        int r = changedRuns[i];
        groupTurn++;
        for (int x = runs[r].first; x < runs[r].second; x++) {
            int v = sorted[x] & ID, g = groupOf[v];
            if (g < 0 || linkedGroup[g] || groupStamp[g] == groupTurn) continue;
            groupStamp[g] = groupTurn;
            setKept(g, v);                  // the first member in the sorted list
        }
        linked = linked || linkedRun[r];
    }
    if (linked) {                           // here a replacement can bring others with it
        forget();
        for (size_t i = 0; i < linkedRuns.size(); i++) {
            Two run = runs[linkedRuns[i]];
            for (int x = run.first; x < run.second; x++) {
                int v = sorted[x] & ID, g = groupOf[v];
                if (g < 0 || !linkedGroup[g] || direct[v]) continue;
                for (int y = x + 1; y < run.second; y++) {
                    int w = sorted[y] & ID;
                    if (groupOf[w] == g && !direct[w]) replaceBy(v, w);
                }
            }
        }
        for (size_t g = 0; g < groups.size(); g++) if (linkedGroup[g]) setKept((int)g, keptFor(groups[g][0]));
    }
    u32 bad = 0;
    for (size_t g = 0; g < groups.size(); g++) bad += isWrong[g];
    for (size_t i = 0; i < pairs.size(); i++) bad += bothKept(pairs[i]);
    put(&wrongNow, bad);
}

static bool holds(size_t condition)
{
    return condition < groups.size() ? !isWrong[condition] : !bothKept(pairs[condition - groups.size()]);
}

static double cost()
{
    double c = 0;
    for (size_t i = 0; i < weight.size(); i++) if (!holds(i)) c += weight[i];
    return c;
}

static void repeatSort(int first, int last)                     // the counts have changed at places from first to last
{
    turn++;
    givenUp = false;
    changedRuns.clear(); changedGroups.clear();
    u64 *changes = spareChanges;
    int count = 0;
    u32 pos = firstAt[first];
    for (int p = first; p <= last; p++) {
        put(&firstAt[p], pos);
        int fillers = counts[p], others = p < last ? front[p + 1] - front[p] : 0;
        for (int i = 0; i < fillers + others; i++, pos++) {
            int v = i < fillers ? 0 : order[front[p] + i - fillers];
            u32 e = v ? rankOf[v] << ID_BITS | v : placeRank[p] << ID_BITS;
            if (inputOf(0, 0, N - 1, pos) != e) changes[count++] = (u64)pos << 32 | e;
        }
    }
    if (count) { spareChanges += count; changePart(0, 0, N - 1, changes, count); spareChanges = changes; }
    if (!changedRuns.empty() && !givenUp) findKept();
}

static void takeBack()
{
    for (size_t i = journal.size(); i--;) *journal[i].p = journal[i].was;
    journal.clear();
}

static bool agrees()                        // with the simple way
{
    bool ok = solveSimply(0) == (int)wrongNow;
    for (int i = 0; i < N; i++) if (runAt[i] >= 0 && (int)(sorted[i] & ID) != items[i].id) ok = false;
    for (size_t g = 0; g < groups.size(); g++) if (keptFor(groups[g][0]) != (int)kept[g]) ok = false;
    return ok;
}

static void check() { if (!agrees()) stop("the fast way and the simple way differ"); }

static u32 *words(size_t count)
{
    void *p = calloc(count, sizeof(u32));
    if (!p) stop("not enough memory");
    return (u32 *)p;
}

static void begin()
{
    N = n + total;
    if (m >= (1 << ID_BITS) || manyLive.size() > (1u << (32 - ID_BITS)) - 2) stop("too many candidates for one word");
    size_t all = (size_t)DEPTH * N;
    before = words(all); exchangeLeft = words(all); exchangeRight = words(all); about = words(all * WORDS);
    spare = words(8 * all); spareChanges = (u64 *)words(8 * all);
    direct.assign(m + 1, 0); onPath.assign(m + 1, 0);
    solveSimply(0);                         // it also shows where the ranks stand
    runAt.assign(N, -1); runPlaces.assign(N + 1, 0); runStarts.assign(N + 1, 0);
    for (int i = 0, j; i < N && items[i].id && live[items[i].id]; i = j) {
        bool some = false;
        for (j = i; j < N && items[j].rank == items[i].rank; j++) some = some || groupOf[items[j].id] >= 0;
        if (!some) continue;
        for (int x = i; x < j; x++) runAt[x] = (int)runs.size();
        runStarts[i + 1]++;
        runs.push_back(Two(i, j));
    }
    for (int i = 0; i < N; i++) { runPlaces[i + 1] = runPlaces[i] + (runAt[i] >= 0); runStarts[i + 1] += runStarts[i]; }
    size_t G = groups.size();
    sorted.assign(N, 0xFFFFFFFF); exchangeStamp.assign(N + 1, 0);
    runStamp.assign(runs.size(), 0); linkedRun.assign(runs.size(), 0);
    kept.assign(G, 0); isWrong.assign(G, 0); groupStamp.assign(G, 0); linkedGroup.assign(G, 0);
    weight.assign(G + pairs.size(), 1.0);
    for (size_t g = 0; g < G; g++)
        for (size_t k = 1; k < groups[g].size(); k++) {
            const vector<Reference> &x = refs[groups[g][0]], &y = refs[groups[g][k]];
            for (size_t i = 0; i < x.size(); i++) {
                if ((x[i].flags & 0x6000000) || x[i].kind == 1 || x[i].target == y[i].target) continue;
                int other = x[i].target <= m ? groupOf[x[i].target] : -1;
                if (other < 0 || y[i].target > m || groupOf[y[i].target] != other) stop("a group depends on other candidates");
                linkedGroup[g] = linkedGroup[other] = 1;
            }
        }
    for (int i = 0; i < N; i++)
        if (runAt[i] >= 0 && groupOf[items[i].id] >= 0 && linkedGroup[groupOf[items[i].id]]) linkedRun[runAt[i]] = 1;
    for (size_t r = 0; r < runs.size(); r++) { changedRuns.push_back((int)r); if (linkedRun[r]) linkedRuns.push_back((int)r); }
    counts.assign(front.size(), 0); firstAt.assign(front.size(), 0);
    for (int i = 0; i < total; i++) counts[at[i]]++;
    vector<u32> in;
    size_t p = 0;
    for (int i = 0; i <= n; i++) {
        for (; p < front.size() && front[p] == i; p++) {
            firstAt[p] = (u32)in.size();
            in.insert(in.end(), counts[p], placeRank[p] << ID_BITS);
        }
        if (i < n) in.push_back(rankOf[order[i]] << ID_BITS | order[i]);
    }
    turn = 1;
    sortPart(0, 0, N - 1, &in[0], false);
    findKept();
    journal.clear();
    check();
}

// ---- the steps -------------------------------------------------------------------------------------------------------

static vector<Ints> lists;                  // the places of one kind in one segment
static vector<Ints> listsOf;                // by segment: its lists.  They have the same places in the same order
static Ints listOf, inList;                 // by place: its list, and its number there
static vector<Ints> functions;              // by list: the functions at its places
static vector<Two> change;                  // functions with their old places
static int changeFirst, changeLast;         // the first and the last of all places of the change
static vector<vector<float> > influence;    // by group and place: how often a change there has changed the group
static vector<float> influences;            // by group: the sum

static void makeLists()
{
    vector<Two> key;                        // the segment and the rank of a new function there
    vector<Two> known;
    for (size_t p = 0; p < front.size(); p++) key.push_back(Two(segment[p], placeRank[p]));
    known = key;
    sort(known.begin(), known.end());
    known.erase(unique(known.begin(), known.end()), known.end());
    lists.resize(known.size()); functions.resize(known.size()); listsOf.resize(known.back().first + 1);
    for (size_t i = 0; i < known.size(); i++) listsOf[known[i].first].push_back((int)i);
    for (size_t p = 0; p < front.size(); p++) {
        listOf.push_back((int)(lower_bound(known.begin(), known.end(), key[p]) - known.begin()));
        inList.push_back((int)lists[listOf[p]].size());
        lists[listOf[p]].push_back((int)p);
    }
    for (int i = 0; i < total; i++) functions[listOf[at[i]]].push_back(i);
    influence.assign(groups.size(), vector<float>(front.size(), 0.0f));
    influences.assign(groups.size(), 0.0f);
}

static void moveTo(int function, int place)
{
    change.push_back(Two(function, at[function]));
    at[function] = place;
}

static const int KINDS = 7;

// Kinds of steps.  0: one function up to 3 places away.  1: one function anywhere.  2: up to 5 functions of one place up to 12
// places away.  3: the same anywhere.  4 and 5: one function to, or away from, a place that has changed a wrong group before.
// 6: several functions across one point, because the order of two members often depends on the number of functions in front of
// one of them.
static bool propose(int kind)
{
    change.clear();
    int f = below(total), list = listOf[at[f]], old = at[f], x = inList[old];
    if (kind < 4) {
        const Ints &places = lists[list];
        int size = (int)places.size(), step = 1 + below(kind ? 12 : 3);
        int to = kind & 1 ? below(size) : rnd() & 1 ? x + step : x - step;
        if (to < 0 || to >= size || to == x) return false;
        moveTo(f, places[to]);
        int more = kind >= 2 ? 1 + below(4) : 0;
        for (size_t i = 0; more && i < functions[list].size(); i++)
            if (at[functions[list][i]] == old) { moveTo(functions[list][i], places[to]); more--; }
        return true;
    }
    if (kind < 6) {
        Ints wrong;
        for (size_t g = 0; g < groups.size(); g++) if (isWrong[g] && influences[g] > 0) wrong.push_back((int)g);
        if (wrong.empty()) return false;
        const vector<float> &w = influence[wrong[below((int)wrong.size())]];
        double z = chance() * influences[&w - &influence[0]];
        int p = 0;
        while (p < (int)w.size() - 1 && z >= w[p]) z -= w[p++];
        const Ints &places = lists[listOf[p]], &here = functions[listOf[p]];
        if (places.size() < 2 || here.empty()) return false;
        int to = kind == 4 ? p : places[below((int)places.size())], g = here[below((int)here.size())];
        for (int tries = 0; kind == 5 && at[g] != p && tries < 200; tries++) g = here[below((int)here.size())];
        if (at[g] == to || (kind == 5 && at[g] != p)) return false;
        moveTo(g, to);
        return true;
    }
    const Ints &places = lists[list], &here = functions[list];
    int size = (int)places.size();
    if (size < 3) return false;
    int point = below(size - 1), reach = 1 + below(2 << below(5)), several = 1 + below(1 << below(5));
    bool toLeft = rnd() & 1;                // the point lies between point and point + 1
    int first = toLeft ? point + 1 : max(0, point - reach + 1), last = toLeft ? min(size - 1, point + reach) : point;
    Ints from;
    for (size_t i = 0; i < here.size(); i++) {
        int y = inList[at[here[i]]];
        if (y >= first && y <= last) from.push_back(here[i]);
    }
    for (; several && !from.empty(); several--) {
        int i = below((int)from.size()), g = from[i];
        from[i] = from.back(); from.pop_back();
        moveTo(g, places[toLeft ? point - below(min(reach, point + 1)) : point + 1 + below(min(reach, size - point - 1))]);
    }
    return !change.empty();
}

static void carryOut()                      // the proposed change
{
    changeFirst = changeLast = change[0].second;
    for (size_t i = 0; i < change.size(); i++) {
        int from = change[i].second, to = at[change[i].first];
        counts[from]--; counts[to]++;
        changeFirst = min(changeFirst, min(from, to)); changeLast = max(changeLast, max(from, to));
    }
    repeatSort(changeFirst, changeLast);
}

static void undo()
{
    for (size_t i = change.size(); i--;) {
        counts[at[change[i].first]]--; counts[change[i].second]++;
        at[change[i].first] = change[i].second;
    }
    takeBack();
}

static void withAnyPivot(int first, int last)
{
    int limit = mostRuns;
    mostRuns = 1 << 30;
    repeatSort(first, last);
    mostRuns = limit;
    journal.clear();
}

static void goTo(const Ints &places)        // another arrangement
{
    at = places;
    counts.assign(front.size(), 0);
    for (int i = 0; i < total; i++) counts[at[i]]++;
    for (size_t i = 0; i < functions.size(); i++) functions[i].clear();
    for (int i = 0; i < total; i++) functions[listOf[at[i]]].push_back(i);
    withAnyPivot(0, (int)front.size() - 1);
}

static Ints bestAt;                         // the best arrangement since the last command that changed the branch or the weights
static int best;

static void forgetBest() { bestAt = at; best = wrongNow; }

static int save(const char *path)           // the number of wrong groups, the places and the wrong groups
{
    Ints now(at), s(bestAt);
    vector<char> wrong;
    at = bestAt;
    int bad = solveSimply(&wrong);
    at = now;
    sort(s.begin(), s.end());
    FILE *f = fopen(path, "wb");
    if (!f) stop("cannot write the file");
    fprintf(f, "bad %d\n", bad);
    for (int i = 0; i < total; i++) fprintf(f, "%d%s", s[i], i + 1 < total ? " " : "\n");
    for (size_t g = 0; g < groups.size(); g++) if (wrong[g]) fprintf(f, "%d ", (int)g);
    fprintf(f, "\n");
    bool failed = ferror(f) != 0;
    if (fclose(f) || failed) stop("cannot write the file");
    return bad;
}

static vector<u32> together;                // by two conditions: in how many samples of the last walk both were true
static double samples;

// A random walk in the branch.  Returns how often each condition was true.
static vector<double> walk(double until, int tries)
{
    const size_t C = weight.size();
    vector<double> share(C, 0.3);
    Ints now;
    together.assign(C * C, 0);
    samples = 1;
    for (int i = 1; i <= tries && ((i & 63) || seconds() < until); i++) {
        if (propose(below(4))) {
            carryOut();
            if (givenUp) undo(); else journal.clear();
        }
        if (i % 20) continue;
        samples++;
        now.clear();
        for (size_t c = 0; c < C; c++) if (holds(c)) now.push_back((int)c);
        for (size_t a = 0; a < now.size(); a++) {
            share[now[a]]++;
            u32 *row = &together[now[a] * C];
            for (size_t b = a + 1; b < now.size(); b++) row[now[b]]++;
        }
    }
    for (size_t c = 0; c < C; c++) share[c] /= samples;
    return share;
}

static double energy(const vector<double> &share, bool withPairs)       // of the last walk; only a long one can tell about pairs
{
    const double X = 0.018;
    const size_t C = share.size();
    double e = 0;
    for (size_t a = 0; a < C; a++) {
        double p = share[a];
        e += log(1 + X * (1 - p) / p);
        for (size_t b = a + 1; withPairs && b < C; b++) {
            double q = share[b], both = (together[a * C + b] + 0.3) / samples;
            if (both > 0.5 * p * q || p * q * samples < 10) continue;
            e += log(1 + X * (p + q - 2 * both) / both + X * X * max(0.0, 1 - p - q + both) / both);
            e -= log(1 + X * (1 - p) / p) + log(1 + X * (1 - q) / q);
        }
    }
    return e;
}

static void otherBranch()
{
    int f = below(total), from = listOf[at[f]];
    const Ints &kinds = listsOf[segment[at[f]]], &here = functions[from];
    if ((rnd() & 1) && kinds.size() > 1) {  // some functions of a segment get another kind
        Ints next(at);
        int to = from;
        while (to == from) to = kinds[below((int)kinds.size())];
        for (int several = 1 + below(1 << below(6)); several; several--) {
            int g = here[below((int)here.size())];
            next[g] = lists[to][inList[at[g]]];
        }
        goTo(next);
        return;
    }
    for (int k = 0; k < 3000; k++) {        // steps until one of them needs another pivot, and this one, too
        if (!propose(below(4))) continue;
        carryOut();
        if (givenUp) { takeBack(); withAnyPivot(changeFirst, changeLast); return; }
        journal.clear();
    }
}

static double findBranch(double until, int &tried)
{
    const int SHORT = 3000, LONG = 60000;
    double begun = seconds(), now = energy(walk(until, SHORT), false), lowest = 1e9;
    Ints lowestAt(at);
    for (tried = 1;; tried++) {
        if (now < lowest + 1) {             // this branch is worth a long walk
            Ints here(at);
            double e = energy(walk(until, LONG), true);
            if (e < lowest && seconds() < until) { lowest = e; lowestAt = here; }
        }
        for (;; tried++) {
            if (seconds() >= until) { goTo(lowestAt); return lowest; }
            Ints was(at);
            otherBranch();
            double e = energy(walk(until, SHORT), false), t = 2 * (until - seconds()) / (until - begun) + 0.2;
            if (e <= now || chance() < exp((now - e) / t)) { now = e; break; }
            goTo(was);
        }
    }
}

static double work[KINDS], gain[KINDS];     // a kind of step is tried more often if more of its tries have changed a group
static u64 tries = 0, nextCheck = 1000;

static void run(double t, double until)
{
    double costNow = cost();
    while (best && ((++tries & 63) || seconds() < until)) {
        double rate[KINDS], all = 0;
        for (int k = 0; k < KINDS; k++) all += rate[k] = gain[k] / work[k] + 0.0005;
        double z = chance() * all;
        int kind = 0;
        while (kind < KINDS - 1 && z >= rate[kind]) z -= rate[kind++];
        work[kind] += 0.02;
        if (!propose(kind)) continue;
        carryOut();
        work[kind] += 0.1 + journal.size() / 2000.0;
        double costThen = givenUp ? 1e9 : changedRuns.empty() ? costNow : cost();
        for (size_t i = 0; !givenUp && i < changedGroups.size(); i++) {
            int g = changedGroups[i];
            influence[g][change[0].second] += 1; influence[g][at[change[0].first]] += 1; influences[g] += 2;
        }
        if (tries >= nextCheck && !givenUp) { check(); nextCheck *= 10; }
        if (!givenUp && (costThen <= costNow || chance() < exp((costNow - costThen) / t))) {
            gain[kind] += !changedGroups.empty();
            costNow = costThen;
            journal.clear();
            if ((int)wrongNow < best) forgetBest();
        } else undo();
        if (work[kind] > 20000) { work[kind] *= 0.5; gain[kind] *= 0.5; }
    }
}

int main(int argc, char **argv)
{
    if (argc != 4) stop("fold_search INPUT START SEED.  fold_search.py gives it the commands.");
    readInput(argv[1]);
    readStart(argv[2]);
    for (int i = atoi(argv[3]) % 1000000 + 10; i--;) rnd();
    begin();
    makeLists();
    forgetBest();
    for (int k = 0; k < KINDS; k++) { work[k] = 200; gain[k] = 20; }
    char word[300];
    while (scanf("%299s", word) == 1) {
        string command(word);
        double x = 0, y = 0;
        if (command == "branch" && scanf("%lf", &x) == 1) {
            int tried;
            double e = findBranch(seconds() + x, tried);
            forgetBest();
            printf("%.3f %d\n", e, tried);
        } else if (command == "measure" && scanf("%lf", &x) == 1) {
            Ints was(at);
            vector<double> share = walk(seconds() + x, 1 << 30);
            goTo(was);
            for (size_t c = 0; c < share.size(); c++) printf("%.8f ", share[c]);
            printf("\n");
        } else if (command == "large" && scanf("%lf", &x) == 1) {
            mostRuns = (int)x;
            printf("%d\n", mostRuns);
        } else if (command == "weights") {
            for (size_t g = 0; g < weight.size(); g++) if (scanf("%lf", &weight[g]) != 1) stop("not enough weights");
            forgetBest();
            printf("%.4f\n", cost());
        } else if (command == "run" && scanf("%lf %lf", &x, &y) == 2) {
            run(x, seconds() + y);
            printf("%.4f %d %d\n", cost(), (int)wrongNow, best);
        } else if (command == "load" && scanf("%299s", word) == 1) {
            readStart(word);
            goTo(Ints(at));
            forgetBest();
            printf("%d\n", (int)wrongNow);
        } else if (command == "save" && scanf("%299s", word) == 1) {
            printf("%d\n", save(word));
        } else {
            stop("unknown command");
        }
        fflush(stdout);
    }
    return 0;
}
