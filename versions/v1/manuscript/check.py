"""Finite partial-diagram checks for Duet pair 713501167. Python 3.9+.

The six selected inputs are S=(0, 1, 2, 3, 8, 9); intermediate values
may lie outside S. Three generations of each tree extension are retained.
"""
from collections import Counter
from itertools import product

if not __debug__:
    raise SystemExit("Use ordinary Python so the assertions run.")

# Vertices are nonnegative. Private labels are negative. Mates differ in bit 0.
h, born, owner, T, D = [], {}, {}, {}, {}
cases = Counter()
round_no = 0
boundary = set()


def arrow(i, x, y):
    assert x != y and (i, x) not in T and (i, y) not in D
    assert born[y] == round_no and born[x] <= born[y]
    assert born[i] <= born[y] if i < 0 else born[i] < born[y]
    T[i, x] = y
    D[i, y] = x


def swap(i, x):
    arrow(i, x, x ^ 1)
    arrow(i, x ^ 1, x)


def pair(c=None, d=None):
    x = len(h)
    assert c is None or d is None
    for label in (c, d):
        y = len(h)
        if label is None:
            label = -y - 1
            owner[label] = y
            born[label] = round_no
        else:
            assert label >= 0 and born[label] < round_no
        h.append(label)
        born[y] = round_no
    swap(h[x], x)
    swap(h[x ^ 1], x)
    return x


def expand(t, s, w, depth):
    # Retain a finite number of generations of (6).
    if not depth:
        boundary.add((s, t))
        return
    z = pair()
    arrow(s, t ^ 1, z)
    arrow(h[t], z, w)
    arrow(h[t ^ 1], w, z)
    expand(z, h[t], w, depth - 1)
    expand(w, h[t ^ 1], z, depth - 1)


def extend(i, x, depth=3):
    global round_no
    round_no += 1
    x &= ~1
    if h[x ^ 1] >= 0:
        x ^= 1
    a, b = h[x], h[x ^ 1]
    assert b < 0 and i not in (a, b)
    d = D.get((b, i))
    first, second = D.get((a, i)), D.get((d, a))
    assert first is None or second is None
    c = first if first is not None else second
    if second is not None:
        cases['indirect inverse'] += 1
    if a in (c, d):
        cases['c=a' if c == a else 'd=a'] += 1
        u = pair(c, d)
        v = u ^ 1
        swap(b, u)
    elif c is not None and c == d:
        cases['equal'] += 1
        u, v = pair(c), pair(d)
        swap(h[u ^ 1], v)
        swap(h[v ^ 1], u)
        arrow(a, v, u)
        arrow(a, v ^ 1, u ^ 1)
        arrow(b, u, v)
        arrow(b, u ^ 1, v ^ 1)
    else:
        cases['tree'] += 1
        u, v = pair(c), pair(d)
        arrow(a, v, u)
        arrow(b, u, v)
        expand(v, a, u, depth)
        expand(u, b, v, depth)
    arrow(i, x, u)
    arrow(i, x ^ 1, v)


def apply(i, x):
    if (i, x) not in T:
        assert (i, x ^ 1) not in T
        extend(i, x)
    return T[i, x]


def dot(x, y):
    return apply(h[y], x)


def circle(x, y):
    return apply(y, x)


def audit():
    # Test the invariants on every recorded arrow, including the tree frontier.
    for x, a in enumerate(h):
        assert T[a, x] == x ^ 1 and T[a, x ^ 1] == x
    rows = set()
    for (i, x), w in T.items():
        if i >= 0:
            assert (x, w) not in rows
            rows.add((x, w))
        assert D[i, w] == x
        if (i, x) in boundary:
            assert (i, x ^ 1) not in T
        else:
            assert T[h[x], T[i, x ^ 1]] == w
        if (h[x], i) in D:
            assert h[w] == D[h[x], i]
        if i < 0:
            e = h[owner[i] ^ 1]
            if e >= 0 and (e, w) in D:
                assert min(born[x], born[D[e, w]]) > born[e]


pair()
r, R = 0, 1
p = circle(r, r)
q = circle(R, R)
S = (r, R, p, p ^ 1, q, q ^ 1)
assert h[p] == R and h[q] == r
# Force both exceptional single-pair cases and the second inverse branch.
a, b = h[p], h[p ^ 1]
apply(apply(a, a), p)
apply(apply(b, a), p)
w = apply(0, 0)
t = circle(w ^ 1, w ^ 1)
assert h[t] == w
apply(apply(h[t ^ 1], 0), t)
for x, y, z in product(S, repeat=3):
    assert dot(x, circle(y, dot(z, y))) == circle(x, z)
for x, y in product(S, repeat=2):
    assert dot(dot(dot(x, x), y), x) == dot(x, y)
images = [circle(r, circle(y, y)) for y in S]
assert len(set(images)) == len(S)
assert all(circle(r, v) != circle(r, r) for v in images)
assert len({circle(r, v) for v in images}) == len(S)
for x in S:
    row = [circle(x, circle(y, y)) for y in S]
    assert len(set(row)) == len(S)
    assert all(circle(x, w) != circle(x, x) for w in row)
audit()
assert set(cases) == {'tree', 'equal', 'c=a', 'd=a', 'indirect inverse'}
print('Law A:', len(S)**3, 'triples. Law B:', len(S)**2, 'pairs.')
print('4704 at the root:', images)
print('12727 left sides:', [circle(r, v) for v in images], 'right side:', p)
print('Configurations and inverse tests:', dict(cases))
print('Recorded arrows:', len(T), 'frontier arrows:', len(boundary))
