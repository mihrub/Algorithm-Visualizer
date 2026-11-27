"""Random and edge-case inputs for every data-structure entry.

FUZZ[id] = dict(
    gen=fn(rnd) -> input             a valid input (sizes include 0/1 where the program allows them)
    oracle=fn(input, result) -> bool  the right answer, computed independently (optional)
    cpp=fn(stdout, result, input)     how to compare the C++ output with the Python result
                                      (optional; defaults to the entry's case['cpp'])
)
test_dsa_fuzz.py runs every entry on these inputs in Python, checks the oracle,
and runs the C++ (when the case can feed it) to check the two agree.
"""
import itertools
import math
from collections import Counter, deque

from dsa_cases import (ackermann, brute_next_greater, brute_span, circular_values, inorder, ints, is_avl,
                       is_heap, level_order, lines, ll_values, preorder)

# ─── Generators ─────────────────────────────────────────────────────────────


def arr(rnd, lo=0, hi=9, vmin=-20, vmax=60):
    return [rnd.randint(vmin, vmax) for _ in range(rnd.randint(lo, hi))]


def distinct(rnd, lo=0, hi=9, vmin=1, vmax=99):
    return rnd.sample(range(vmin, vmax + 1), rnd.randint(lo, hi))


class _T:
    def __init__(self, v):
        self.data, self.left, self.right = v, None, None


def rand_tree(rnd, k, values=None):
    """A random binary tree with k nodes (distinct positive values)."""
    values = values or rnd.sample(range(1, 200), k)
    if k == 0:
        return None
    root = _T(values[0])
    nodes = [root]
    for v in values[1:]:
        while True:
            p = rnd.choice(nodes)
            side = rnd.choice(('left', 'right'))
            if getattr(p, side) is None:
                setattr(p, side, _T(v))
                nodes.append(getattr(p, side))
                break
    return root


def bst(values):
    root = None

    def ins(n, v):
        if n is None:
            return _T(v)
        if v < n.data:
            n.left = ins(n.left, v)
        else:
            n.right = ins(n.right, v)
        return n
    for v in values:
        root = ins(root, v)
    return root


def serialize(root):
    """Level order with -1 for every missing child, as the C++ input_tree() reads it."""
    if root is None:
        return [-1]
    out, q = [root.data], deque([root])
    while q:
        n = q.popleft()
        for c in (n.left, n.right):
            out.append(c.data if c else -1)
            if c:
                q.append(c)
    return out


def tree_input(rnd, lo=0, hi=12):
    return serialize(rand_tree(rnd, rnd.randint(lo, hi)))


def edges(rnd, n, m, directed=False, weighted=None, base=0, simple=True):
    out, seen = [], set()
    for _ in range(m * 3):
        if len(out) >= m or n < 2:
            break
        a, b = rnd.randrange(n) + base, rnd.randrange(n) + base
        key = (a, b) if directed else (min(a, b), max(a, b))
        if a == b or (simple and key in seen):
            continue
        seen.add(key)
        out.append([a, b] + ([rnd.randint(*weighted)] if weighted else []))
    return out


def grid(rnd, n=None, m=None, wall='#', p=0.3, open_='.'):
    n = n or rnd.randint(1, 6)
    m = m or rnd.randint(1, 6)
    return [''.join(wall if rnd.random() < p else open_ for _ in range(m)) for _ in range(n)]


def put(g, i, j, ch):
    g = [list(r) for r in g]
    g[i][j] = ch
    return [''.join(r) for r in g]


# ─── Reference answers ──────────────────────────────────────────────────────


def tree_of(level):
    """Build a tree from the -1 level-order format."""
    if not level or level[0] == -1:
        return None
    root = _T(level[0])
    q, i = deque([root]), 1
    while q and i < len(level):
        n = q.popleft()
        for side in ('left', 'right'):
            if i < len(level) and level[i] != -1:
                setattr(n, side, _T(level[i]))
                q.append(getattr(n, side))
            i += 1
    return root


def nodes(t):
    return [] if t is None else [t] + nodes(t.left) + nodes(t.right)


def height(t):
    return 0 if t is None else 1 + max(height(t.left), height(t.right))


def levels(t):
    out, q = [], [t] if t else []
    while q:
        out.append([n.data for n in q])
        q = [c for n in q for c in (n.left, n.right) if c]
    return out


def is_leaf(n):
    return n.left is None and n.right is None


def components(n, es, base=0):
    adj = {i: set() for i in range(base, n + base)}
    for a, b, *_ in es:
        adj[a].add(b)
        adj[b].add(a)
    seen, comps = set(), []
    for s in adj:
        if s in seen:
            continue
        comp, st = [], [s]
        seen.add(s)
        while st:
            u = st.pop()
            comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    st.append(v)
        comps.append(comp)
    return comps


def bfs_dist(n, es, s, directed=False):
    adj = {i: [] for i in range(n)}
    for a, b, *_ in es:
        adj[a].append(b)
        if not directed:
            adj[b].append(a)
    d = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d


def has_cycle_undirected(n, es):
    parent = list(range(n))

    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b, *_ in es:
        ra, rb = f(a), f(b)
        if ra == rb:
            return True
        parent[ra] = rb
    return False


def has_cycle_directed(n, es):
    adj = {i: [] for i in range(n)}
    for a, b, *_ in es:
        adj[a].append(b)
    color = [0] * n

    def dfs(u):
        color[u] = 1
        for v in adj[u]:
            if color[v] == 1 or (color[v] == 0 and dfs(v)):
                return True
        color[u] = 2
        return False
    return any(color[u] == 0 and dfs(u) for u in range(n))


def neg_cycle_reachable(n, es, src=0):
    d = [math.inf] * n
    d[src] = 0
    for _ in range(n - 1):
        for a, b, c in es:
            if d[a] + c < d[b]:
                d[b] = d[a] + c
    return any(d[a] + c < d[b] for a, b, c in es), d


def any_neg_cycle(n, es):
    # Floyd-Warshall view: a negative cycle anywhere.
    return any(neg_cycle_reachable(n, es, s)[0] for s in range(n))


def dijkstra_ref(n, es, s=0):
    import heapq
    adj = {i: [] for i in range(n)}
    for a, b, c in es:
        adj[a].append((b, c))
        adj[b].append((a, c))
    d = [2147483647] * n
    d[s] = 0
    pq = [(0, s)]
    while pq:
        du, u = heapq.heappop(pq)
        if du > d[u]:
            continue
        for v, w in adj[u]:
            if du + w < d[v]:
                d[v] = du + w
                heapq.heappush(pq, (d[v], v))
    return d


def grid_bfs(g, s, passable, moves=((0, 1), (0, -1), (1, 0), (-1, 0))):
    n, m = len(g), len(g[0])
    d = {s: 0}
    q = deque([s])
    while q:
        i, j = q.popleft()
        for di, dj in moves:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < m and (a, b) not in d and passable(g[a][b]):
                d[(a, b)] = d[(i, j)] + 1
                q.append((a, b))
    return d


def grid_components(g, open_='.'):
    n, m = len(g), len(g[0])
    seen, sizes = set(), []
    for i in range(n):
        for j in range(m):
            if g[i][j] == open_ and (i, j) not in seen:
                d = grid_bfs(g, (i, j), lambda ch: ch == open_)
                seen |= set(d)
                sizes.append(len(d))
    return sizes


def lcs_len(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            dp[i][j] = dp[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(a)][len(b)]


def is_subseq(s, t):
    it = iter(t)
    return all(ch in it for ch in s)


def all_lcs(a, b):
    k = lcs_len(a, b)
    return {''.join(c) for c in itertools.combinations(a, k) if is_subseq(''.join(c), b)} if k else set()


def knap(items, W):
    best = 0
    for mask in range(1 << len(items)):
        w = sum(items[i][1] for i in range(len(items)) if mask >> i & 1)
        v = sum(items[i][0] for i in range(len(items)) if mask >> i & 1)
        if w <= W:
            best = max(best, v)
    return best


def subset_counts(a, s):
    return sum(1 for mask in range(1 << len(a)) if sum(a[i] for i in range(len(a)) if mask >> i & 1) == s)


def chromatic(V, es):
    for k in range(1, V + 1):
        for col in itertools.product(range(k), repeat=V):
            if all(col[u] != col[v] for u, v in es):
                return k
    return 0


def valid_brackets(s):
    pairs, st = {')': '(', ']': '[', '}': '{'}, []
    for ch in s:
        if ch in '([{':
            st.append(ch)
        elif not st or st.pop() != pairs[ch]:
            return False
    return not st


def backspaced(s):
    out = []
    for ch in s:
        if ch == '#':
            if out:
                out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def first_unique_stream(s):
    out, cnt = [], Counter()
    for i, ch in enumerate(s):
        cnt[ch] += 1
        u = next((c for c in s[:i + 1] if cnt[c] == 1), None)
        out.append(u if u else '-1')
    return out


def merge_cost(files):
    import heapq
    h = list(files)
    heapq.heapify(h)
    cost = 0
    while len(h) > 1:
        a, b = heapq.heappop(h), heapq.heappop(h)
        cost += a + b
        heapq.heappush(h, a + b)
    return cost


def inversions(a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def hanoi_ok(n, moves):
    pegs = {'A': list(range(n, 0, -1)), 'B': [], 'C': []}
    for mv in moves:  # "1 Transfered to A to C"
        w = mv.split()
        d, frm, to = int(w[0]), w[3], w[5]
        if not pegs[frm] or pegs[frm][-1] != d or (pegs[to] and pegs[to][-1] < d):
            return False
        pegs[to].append(pegs[frm].pop())
    return len(moves) == 2 ** n - 1 and any(len(pegs[p]) == n for p in 'BC')


def scs_ok(X, Y, r):
    return is_subseq(X, r) and is_subseq(Y, r) and len(r) == len(X) + len(Y) - lcs_len(X, Y)


def reorder(v):
    """L0, Ln-1, L1, Ln-2, ..."""
    out, i, j = [], 0, len(v) - 1
    while i <= j:
        out.append(v[i])
        if i != j:
            out.append(v[j])
        i, j = i + 1, j - 1
    return out


def dbl_values(d):
    out, prev, n = [], None, d.head
    while n is not None:
        if n.previous is not prev:
            return None  # a broken back-link
        out.append(n.data)
        prev, n = n, n.next
    return out if d.tail is prev else None


def sim_dbl(ops):
    v = []
    for op in ops:
        k = op[0]
        if k == 'push_back':
            v.append(op[1])
        elif k == 'push_front':
            v.insert(0, op[1])
        elif k == 'insert' and 0 <= op[1] <= len(v):
            v.insert(op[1], op[2])
        elif k == 'erase' and 0 <= op[1] < len(v):
            v.pop(op[1])
        elif k == 'pop_front' and v:
            v.pop(0)
        elif k == 'pop_back' and v:
            v.pop()
        elif k == 'reverse':
            v.reverse()
    return v


def dbl_ops(rnd):
    ops, size = [], 0
    for _ in range(rnd.randint(0, 12)):
        k = rnd.choice(['push_back', 'push_front', 'insert', 'erase', 'pop_front', 'pop_back', 'reverse'])
        if k in ('push_back', 'push_front'):
            ops.append([k, rnd.randint(1, 99)])
            size += 1
        elif k == 'insert':
            ops.append([k, rnd.randint(0, size), rnd.randint(1, 99)])
            size += 1
        elif k == 'erase' and size:
            ops.append([k, rnd.randrange(size)])
            size -= 1
        elif k in ('pop_front', 'pop_back') and size:
            ops.append([k])
            size -= 1
        elif k == 'reverse':
            ops.append([k])
    return ops + [['print']]


def sim_queries(qs):
    v, out = [], []
    for t, x in qs:
        if t == 0:
            v.insert(0, x)
        elif t == 1:
            v.append(x)
        elif 0 <= x < len(v):
            v.pop(x)
        out.append(' '.join(map(str, v)))
    return out


def max_path_dag(n, es):
    adj = {i: [] for i in range(1, n + 1)}
    for a, b in es:
        adj[a].append(b)
    memo = {}

    def f(u):
        if u not in memo:
            memo[u] = max([1 + f(v) for v in adj[u]], default=0)
        return memo[u]
    return max([f(u) for u in adj], default=0)


def dag_edges(rnd, n):
    out = set()
    for _ in range(rnd.randint(0, n * 2)):
        a, b = sorted(rnd.sample(range(1, n + 1), 2)) if n > 1 else (1, 1)
        if a != b:
            out.add((a, b))
    return [list(e) for e in out]


def lis_len(s):
    best = [1] * len(s)
    for i in range(len(s)):
        for j in range(i):
            if s[j] < s[i]:
                best[i] = max(best[i], best[j] + 1)
    return max(best, default=0)


# ─── The table ──────────────────────────────────────────────────────────────

_SORTS = {i: dict(gen=lambda r: {'arr': arr(r, 0, 14)}, oracle=lambda i, r: r == sorted(i['arr']))
          for i in ['quick-sort-first-pivot', 'quick-sort-middle-pivot', 'merge-sort-3way-pairwise', 'merge-sort-3way-together',
                    'merge-sort-4way-pairwise', 'merge-sort-4way-together']}

_TREE = lambda lo=0: (lambda r: {'tree': tree_input(r, lo)})  # noqa: E731

FUZZ = {
    **_SORTS,
    # Arrays
    'array-traversal': dict(gen=lambda r: {'arr': arr(r)}, oracle=lambda i, r: r == i['arr']),
    'array-reverse-traversal': dict(gen=lambda r: {'arr': arr(r)}, oracle=lambda i, r: r == i['arr'][::-1]),
    'array-insertion': dict(gen=lambda r: (lambda a: {'arr': a, 'pos': r.randint(1, len(a) + 1), 'val': r.randint(-9, 99)})(arr(r)),
                            oracle=lambda i, r: r == i['arr'][:i['pos'] - 1] + [i['val']] + i['arr'][i['pos'] - 1:]),
    'array-insertion-new-array': dict(gen=lambda r: (lambda a: {'arr': a, 'pos': r.randint(0, len(a)), 'val': r.randint(-9, 99)})(arr(r)),
                                      oracle=lambda i, r: r == i['arr'][:i['pos']] + [i['val']] + i['arr'][i['pos']:]),
    'array-deletion': dict(gen=lambda r: (lambda a: {'arr': a, 'pos': r.randint(1, len(a))})(arr(r, 1)),
                           oracle=lambda i, r: r == i['arr'][:i['pos'] - 1] + i['arr'][i['pos']:]),
    'array-deletion-by-value': dict(
        gen=lambda r: (lambda a: {'arr': a, 'val': r.choice(a + [1000])})(arr(r, 1, 9, 0, 5)),
        oracle=lambda i, r: r == (i['arr'] if i['val'] not in i['arr'] else
                                  (lambda k: i['arr'][:k] + i['arr'][k + 1:])(len(i['arr']) - 1 - i['arr'][::-1].index(i['val'])))),
    'array-deletion-new-array': dict(gen=lambda r: (lambda a: {'arr': a, 'pos': r.randrange(len(a))})(arr(r, 1)),
                                     oracle=lambda i, r: r == i['arr'][:i['pos']] + i['arr'][i['pos'] + 1:]),
    'merge-two-arrays': dict(gen=lambda r: {'a': arr(r), 'b': arr(r)}, oracle=lambda i, r: r == sorted(i['a'] + i['b'])),
    # Searching
    'binary-search-recursive': dict(gen=lambda r: (lambda v: {'v': v, 'key': r.choice(v + [0, 100])})(sorted(distinct(r))),
                                    oracle=lambda i, r: r == (i['v'].index(i['key']) if i['key'] in i['v'] else -1)),
    'binary-search-queries': dict(gen=lambda r: (lambda a: {'arr': a, 'queries': [r.randint(-1, 12) for _ in range(r.randint(1, 6))]})(arr(r, 1, 9, 0, 10)),
                                  oracle=lambda i, r: r == ['YES' if q in i['arr'] else 'NO' for q in i['queries']]),
    'ternary-search': dict(gen=lambda r: {'tests': [(lambda v: {'v': v, 'x': r.choice(v + [0, 100])})(sorted(distinct(r, 1))) for _ in range(r.randint(1, 3))]},
                           oracle=lambda i, r: r == ['true' if t['x'] in t['v'] else 'false' for t in i['tests']]),
    'linear-search-frequency': dict(gen=lambda r: (lambda a: {'arr': a, 'key': r.choice(a + [99])})(arr(r, 1, 9, 0, 4)),
                                    oracle=lambda i, r: [x for x in r if isinstance(x, int)] == [k for k, v in enumerate(i['arr']) if v == i['key']]),
    'linear-search-replace': dict(gen=lambda r: (lambda a: {'arr': a, 'key': r.choice(a + [99]), 'val': r.randint(-5, 5)})(arr(r, 1, 9, 0, 4)),
                                  oracle=lambda i, r: [x for x in r if isinstance(x, int)] == [k for k, v in enumerate(i['arr']) if v == i['key']]),
    'adaptive-sort': dict(gen=lambda r: {'vec': arr(r, 0, 14, -30, 120)}, oracle=lambda i, r: r == sorted(i['vec'])),
    'counting-sort-negative': dict(gen=lambda r: {'v': arr(r, 1, 14, -9, 9)}, oracle=lambda i, r: r == sorted(i['v'])),
    # Linked lists
    'll-insert-head-tail': dict(gen=lambda r: {'front': arr(r, 0, 5), 'back': arr(r, 0, 5)},
                                oracle=lambda i, r: ll_values(r.head) == i['front'][::-1] + i['back']),
    'll-insert-position': dict(gen=lambda r: (lambda v: {'values': v, 'value': 99, 'pos': r.randint(0, len(v))})(arr(r, 0, 7, 1, 50)),
                               oracle=lambda i, r: ll_values(r.head) == i['values'][:i['pos']] + [99] + i['values'][i['pos']:]),
    'll-delete-head-tail': dict(gen=lambda r: (lambda v: {'values': v, 'ops': [r.choice(['pop_front', 'pop_back']) for _ in range(r.randint(0, len(v)))]})(arr(r, 0, 7, 1, 50)),
                                oracle=lambda i, r: ll_values(r.head) == (lambda v: [(v.pop(0) if o == 'pop_front' else v.pop()) for o in i['ops']] and v or v)(list(i['values']))),
    'll-search': dict(gen=lambda r: (lambda v: {'values': v, 'key': r.choice(v + [99])})(arr(r, 0, 8, 0, 4)),
                      oracle=lambda i, r: r == ([k for k, v in enumerate(i['values']) if v == i['key']] or [-1])),
    'll-search-recursive': dict(gen=lambda r: (lambda v: {'values': v, 'key': r.choice(v + [99])})(arr(r, 0, 8, 0, 4)),
                                oracle=lambda i, r: r == (i['values'].index(i['key']) if i['key'] in i['values'] else -1)),
    'll-count': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: r == [len(i['values'])]),
    'll-free-list': dict(gen=lambda r: {'values': arr(r, 0, 6, 0, 9)}),
    'll-reverse': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: ll_values(r.head) == i['values'][::-1]),
    'll-sort': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: ll_values(r.head) == sorted(i['values'])),
    'll-merge-sort': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: ll_values(r.head) == sorted(i['values'])),
    'll-remove-duplicates': dict(gen=lambda r: {'values': arr(r, 0, 10, 0, 4)},
                                 oracle=lambda i, r: ll_values(r) == list(dict.fromkeys(i['values']))),
    'll-remove-nth': dict(gen=lambda r: (lambda v: {'values': v, 'n': r.randint(1, len(v))})(arr(r, 1, 8, 1, 50)),
                          oracle=lambda i, r: ll_values(r.head) == (lambda v, k: v[:k] + v[k + 1:])(i['values'], len(i['values']) - i['n'])),
    'll-zigzag': dict(gen=lambda r: {'values': distinct(r, 0, 9)}, oracle=lambda i, r: ll_values(r.head) == reorder(i['values'])),
    'll-detect-cycle': dict(gen=lambda r: (lambda v: {'values': v, 'cycle_to': r.randint(-1, len(v) - 1)})(arr(r, 1, 8, 1, 50)),
                            oracle=lambda i, r: r == (i['cycle_to'] != -1)),
    'll-remove-cycle': dict(gen=lambda r: (lambda v: {'values': v, 'cycle_to': r.randint(-1, len(v) - 1)})(arr(r, 1, 8, 1, 50)),
                            oracle=lambda i, r: ll_values(r.head) == i['values'] and r.tail.next is None),
    'll-queries': dict(gen=lambda r: {'queries': [[r.randint(0, 2), r.randint(0, 6)] for _ in range(r.randint(1, 10))]},
                       oracle=lambda i, r: r == sim_queries(i['queries'])),
    'doubly-linked-list': dict(gen=lambda r: {'ops': dbl_ops(r)}, oracle=lambda i, r: dbl_values(r) == sim_dbl(i['ops'])),
    'circular-linked-list': dict(gen=lambda r: {'values': arr(r, 0, 8, 1, 50)},
                                 oracle=lambda i, r: circular_values(r.head) == i['values'][1:-1]),
    'browser-history': dict(gen=lambda r: (lambda p: {'pages': p, 'commands': [r.choice(['next', 'prev', 'visit ' + r.choice(p + ['nowhere'])]) for _ in range(r.randint(1, 8))]})(
        r.sample(['a', 'b', 'c', 'd', 'e', 'f'], r.randint(1, 5)))),
    # Stacks
    'stack-array': dict(gen=lambda r: {'values': arr(r, 0, 8, 1, 99)}),
    'stack-linked-list': dict(gen=lambda r: (lambda p: {'push': p, 'pops': r.randint(0, len(p) - 1)})(arr(r, 1, 6, 1, 99))),
    'valid-parentheses': dict(gen=lambda r: {'strings': [''.join(r.choice('()[]{}') for _ in range(r.randint(1, 10))) for _ in range(r.randint(1, 4))]},
                              oracle=lambda i, r: r == ['YES' if valid_brackets(s) else 'NO' for s in i['strings']]),
    'infix-to-postfix': dict(gen=lambda r: {'infix': r.choice(['a+b', 'a*b+c', 'a+b*c', '(a+b)*c', 'a-b-c', 'a^b^c', 'a*(b+c)/d', '((a))', 'a+b*(c^d-e)^(f+g*h)-i'])}),
    'infix-to-prefix': dict(gen=lambda r: {'infix': r.choice(['a+b', 'a*b+c', '(a+b)*c', 'a-b-c', 'a*(b+c)/d', 'x'])}),
    'evaluate-postfix': dict(gen=lambda r: {'postfix': r.choice(['23+', '93-', '82/', '231*+9-', '34*25*+', '92-3*', '5'])}),
    'next-greater-element': dict(gen=lambda r: {'arr': arr(r, 1, 10, 0, 9)}, oracle=lambda i, r: r == brute_next_greater(i['arr'])),
    'stock-span': dict(gen=lambda r: {'stock': arr(r, 1, 10, 1, 9)}, oracle=lambda i, r: r == brute_span(i['stock'])),
    'reverse-string-stack': dict(gen=lambda r: {'str': ''.join(r.choice('abcxyz') for _ in range(r.randint(0, 8)))}, oracle=lambda i, r: r == i['str'][::-1]),
    'insert-at-bottom': dict(gen=lambda r: {'stack': arr(r, 0, 6, 1, 9), 'value': r.randint(1, 9)}),
    'reverse-stack': dict(gen=lambda r: {'stack': arr(r, 0, 6, 1, 9)}),
    'backspace-string-compare': dict(gen=lambda r: {'s': ''.join(r.choice('ab#') for _ in range(r.randint(0, 6))), 't': ''.join(r.choice('ab#') for _ in range(r.randint(0, 6)))},
                                     oracle=lambda i, r: r == [1 if backspaced(i['s']) == backspaced(i['t']) else 0]),
    'tower-of-hanoi': dict(gen=lambda r: {'n': r.randint(1, 5)}, oracle=lambda i, r: hanoi_ok(i['n'], r)),
    'two-stack-check': dict(gen=lambda r: (lambda s: {'s': s, 'ss': r.choice([list(s), arr(r, 0, 5, 1, 3)])})(arr(r, 0, 5, 1, 3)),
                            oracle=lambda i, r: r == ['YES' if i['s'] == i['ss'] else 'NO']),
    'stack-copy': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: r == i['values']),
    'stack-queue-compare': dict(gen=lambda r: (lambda s: {'stack': s, 'queue': r.choice([s[::-1], arr(r, 0, 5, 1, 3)])})(arr(r, 0, 5, 1, 3))),
    'reverse-queue-with-stack': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: r == i['values'][::-1]),
    # Queues
    'queue-linked-list': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: r == i['values']),
    'circular-queue': dict(gen=lambda r: {'capacity': r.randint(1, 5), 'values': arr(r, 0, 7, 1, 9), 'push_after': r.randint(1, 9)}),
    'deque-operations': dict(gen=lambda r: (lambda f: {'front': f, 'back': arr(r, max(1, 3 - len(f)), 4, 1, 9)})(arr(r, 1, 4, 1, 9))),
    'queue-using-two-stacks': dict(gen=lambda r: {'values': arr(r, 2, 7, 1, 9), 'push_after': r.randint(1, 20)}),
    'stack-using-queue-pop': dict(gen=lambda r: {'values': arr(r, 1, 8, 1, 9)}, oracle=lambda i, r: r == i['values'][::-1][1:]),
    'stack-using-two-queues': dict(gen=lambda r: {'values': arr(r, 2, 8, 1, 9)}),
    'queue-reversal': dict(gen=lambda r: {'values': arr(r)}, oracle=lambda i, r: r == i['values'][::-1]),
    'interleave-queues': dict(gen=lambda r: (lambda k: {'values': arr(r, k, k, 1, 9)})(2 * r.randint(0, 5)),
                              oracle=lambda i, r: r == [x for p in zip(i['values'][:len(i['values']) // 2], i['values'][len(i['values']) // 2:]) for x in p]),
    'first-non-repeating-character': dict(gen=lambda r: {'s': ''.join(r.choice('abc') for _ in range(r.randint(1, 8)))},
                                          oracle=lambda i, r: r == first_unique_stream(i['s'])),
    'ackermann-function': dict(gen=lambda r: (lambda m: {'m': m, 'n': r.randint(0, 3 if m < 3 else 2)})(r.randint(0, 3)),
                               oracle=lambda i, r: r == ackermann(i['m'], i['n'])),
    # Trees
    'binary-tree-build': dict(gen=lambda r: {'values': tree_input(r)}, oracle=lambda i, r: level_order(r) == [x for x in i['values'] if x != -1]),
    'level-order-traversal': dict(gen=_TREE(), oracle=lambda i, r: r == [x for x in i['tree'] if x != -1]),
    'level-order-by-line': dict(gen=_TREE(), oracle=lambda i, r: r == ([' '.join(map(str, l)) for l in levels(tree_of(i['tree']))] or ['Empty'])),
    'count-nodes': dict(gen=_TREE(), oracle=lambda i, r: r == len(nodes(tree_of(i['tree'])))),
    'count-nodes-recursive': dict(gen=_TREE(), oracle=lambda i, r: r == len(nodes(tree_of(i['tree'])))),
    'tree-height': dict(gen=_TREE(), oracle=lambda i, r: r == height(tree_of(i['tree']))),
    'count-leaf-nodes': dict(gen=_TREE(), oracle=lambda i, r: r == sum(is_leaf(n) for n in nodes(tree_of(i['tree'])))),
    'tree-sum': dict(gen=_TREE(), oracle=lambda i, r: r == sum(n.data for n in nodes(tree_of(i['tree'])))),
    'leaf-nodes': dict(gen=_TREE(), oracle=lambda i, r: sorted(r) == sorted(n.data for n in nodes(tree_of(i['tree'])) if is_leaf(n))),
    'nodes-at-level': dict(gen=lambda r: (lambda t: {'tree': t, 'x': r.randint(0, height(tree_of(t)) + 1)})(tree_input(r, 1)),
                           oracle=lambda i, r: r == ((levels(tree_of(i['tree'])) + [[]] * 9)[i['x']] or ['Invalid'])),
    'tree-outer-view': dict(gen=_TREE(1)),
    'sum-without-leaves': dict(gen=_TREE(), oracle=lambda i, r: r == sum(n.data for n in nodes(tree_of(i['tree'])) if not is_leaf(n))),
    'tree-search': dict(gen=lambda r: (lambda t: {'tree': t, 'data': r.choice([x for x in t if x != -1] + [500])})(tree_input(r)),
                        oracle=lambda i, r: r == (i['data'] in i['tree'])),
    'tree-max-min': dict(gen=_TREE(1), oracle=lambda i, r: r == [max(x for x in i['tree'] if x != -1), min(x for x in i['tree'] if x != -1)]),
    'tree-leaf-sum': dict(gen=_TREE(), oracle=lambda i, r: r == sum(n.data for n in nodes(tree_of(i['tree'])) if is_leaf(n))),
    'bst-search': dict(gen=lambda r: (lambda v: {'tree': serialize(bst(v)), 'value': r.choice(v + [0, 200])})(distinct(r, 0, 10)),
                       oracle=lambda i, r: r == (i['value'] in i['tree'] and i['value'] != -1)),
    'bst-insert': dict(gen=lambda r: (lambda v: {'tree': serialize(bst(v)), 'value': r.randint(1, 120)})(distinct(r, 0, 10)),
                       oracle=lambda i, r: inorder(r) == sorted([x for x in i['tree'] if x != -1] + [i['value']])),
    'sorted-array-to-bst': dict(gen=lambda r: {'arr': sorted(distinct(r, 0, 12))},
                                oracle=lambda i, r: inorder(r) == i['arr'] and height(r) == (len(i['arr'])).bit_length()),
    'avl-insert': dict(gen=lambda r: {'values': distinct(r, 0, 14)},
                       oracle=lambda i, r: (r is None and not i['values']) or (is_avl(r) and inorder(r) == sorted(i['values']))),
    'avl-delete': dict(gen=lambda r: (lambda v: {'values': v, 'delete': r.sample(v + [500], r.randint(0, len(v)))})(distinct(r, 0, 12)),
                       oracle=lambda i, r: (r is None and not set(i['values']) - set(i['delete'])) or
                       (r is not None and is_avl(r) and inorder(r) == sorted(set(i['values']) - set(i['delete'])))),
    # Heaps & hashing
    'max-heap-insert': dict(gen=lambda r: (lambda v: {'values': sorted(v, reverse=True), 'x': r.randint(0, 60)})(arr(r, 0, 10, 0, 60)),
                            oracle=lambda i, r: is_heap(r, 'max') and sorted(r) == sorted(i['values'] + [i['x']])),
    'min-heap-insert': dict(gen=lambda r: (lambda v: {'values': sorted(v), 'x': r.randint(0, 60)})(arr(r, 0, 10, 0, 60)),
                            oracle=lambda i, r: is_heap(r, 'min') and sorted(r) == sorted(i['values'] + [i['x']])),
    'max-heap-delete': dict(gen=lambda r: {'values': arr(r, 1, 10, 0, 60)},
                            oracle=lambda i, r: is_heap(r, 'max') and sorted(r) == sorted(i['values'])[:-1]),
    'min-heap-delete': dict(gen=lambda r: {'values': arr(r, 1, 10, 0, 60)},
                            oracle=lambda i, r: all(is_heap(h, 'min') for h in r) and sorted(r[-1]) == sorted(i['values'])[len(r) - 1:]),
    'hash-table-chaining': dict(gen=lambda r: (lambda keys: {'size': r.randint(1, 6), 'inserts': [[k, r.randint(1, 9999)] for k in keys],
                                                             'remove': r.choice(keys + ['Nowhere']), 'search': r.choice(keys + ['Nowhere']), 'exists': r.choice(keys + ['Nowhere'])})(
        r.sample(['USA', 'UK', 'Peru', 'Chad', 'Fiji', 'Iran', 'Oman', 'Togo', 'Cuba'], r.randint(1, 8)))),
    # Divide and conquer
    'merge-sort-divide': dict(gen=lambda r: {'arr': arr(r, 1, 9)}),
    'merge-two-sorted-arrays': dict(gen=lambda r: {'a': sorted(arr(r)), 'b': sorted(arr(r))}, oracle=lambda i, r: r == sorted(i['a'] + i['b'])),
    'count-inversions': dict(gen=lambda r: {'arr': arr(r, 1, 10, 0, 9)}, oracle=lambda i, r: r == inversions(i['arr'])),
    'matrix-multiplication-iterative': dict(gen=lambda r: (lambda n, k, m: {'a': [arr(r, k, k, -5, 9) for _ in range(n)], 'b': [arr(r, m, m, -5, 9) for _ in range(k)]})(
        r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)), oracle=lambda i, r: r == matmul(i['a'], i['b'])),
    'matrix-multiplication-dc': dict(gen=lambda r: (lambda n: {'a': [arr(r, n, n, -5, 9) for _ in range(n)], 'b': [arr(r, n, n, -5, 9) for _ in range(n)]})(
        r.choice([1, 2, 4])), oracle=lambda i, r: r == matmul(i['a'], i['b'])),
    # Dynamic programming
    'fibonacci-bottom-up': dict(gen=lambda r: {'n': r.randint(0, 30)}, oracle=lambda i, r: r == (lambda f: f(f, i['n']))(lambda f, n: n if n < 2 else f(f, n - 1) + f(f, n - 2)) if i['n'] < 20 else True),
    'fibonacci-top-down': dict(gen=lambda r: {'n': r.randint(0, 25)}, oracle=lambda i, r: r == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657, 46368, 75025][i['n']]),
    'climbing-stairs': dict(gen=lambda r: {'n': r.randint(1, 25)}, oracle=lambda i, r: r == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657, 46368, 75025, 121393][i['n']]),
    'frog-1': dict(gen=lambda r: {'h': arr(r, 1, 10, 1, 50)}),
    'frog-2': dict(gen=lambda r: {'h': arr(r, 1, 10, 1, 50), 'k': r.randint(1, 4)}),
    'vacation': dict(gen=lambda r: {'hp': [arr(r, 3, 3, 1, 99) for _ in range(r.randint(1, 6))]},
                     oracle=lambda i, r: r == max(sum(row[c] for row, c in zip(i['hp'], cs)) for cs in itertools.product(range(3), repeat=len(i['hp'])) if all(a != b for a, b in zip(cs, cs[1:])))),
    'grid-paths': dict(gen=lambda r: (lambda g: {'grid': put(put(g, 0, 0, '.'), len(g) - 1, len(g[0]) - 1, '.')})(grid(r, p=0.25))),
    'knapsack-recursive': dict(gen=lambda r: {'items': [[r.randint(1, 20), r.randint(1, 8)] for _ in range(r.randint(0, 7))], 'W': r.randint(0, 15)},
                               oracle=lambda i, r: r == knap(i['items'], i['W'])),
    'knapsack-memo': dict(gen=lambda r: {'items': [[r.randint(1, 20), r.randint(1, 8)] for _ in range(r.randint(0, 7))], 'W': r.randint(0, 15)},
                          oracle=lambda i, r: r == knap(i['items'], i['W'])),
    'knapsack-large-weights': dict(gen=lambda r: {'items': [[r.randint(1, 9), r.randint(1, 60)] for _ in range(r.randint(1, 6))], 'W': r.randint(0, 20)},
                                   oracle=lambda i, r: r == knap([[v, w] for w, v in i['items']], i['W'])),
    'count-subset-sum': dict(gen=lambda r: {'arr': arr(r, 0, 8, 1, 6), 'sum': r.randint(0, 12)}, oracle=lambda i, r: r == subset_counts(i['arr'], i['sum'])),
    'equal-sum-partition': dict(gen=lambda r: {'arr': arr(r, 1, 9, 1, 9)},
                                oracle=lambda i, r: r == ['YES' if sum(i['arr']) % 2 == 0 and subset_counts(i['arr'], sum(i['arr']) // 2) else 'NO']),
    'subset-sum-memo': dict(gen=lambda r: {'arr': arr(r, 1, 8, 1, 12), 'sum': r.randint(0, 25)},
                            oracle=lambda i, r: r == ['YES' if subset_counts(i['arr'], i['sum']) else 'NO']),
    'coins-probability': dict(gen=lambda r: {'p': [round(r.uniform(0.01, 0.99), 2) for _ in range(2 * r.randint(0, 3) + 1)]}),
    'sushi': dict(gen=lambda r: {'a': [r.randint(1, 3) for _ in range(r.randint(1, 4))]}),
    'longest-path-dag': dict(gen=lambda r: (lambda n: {'n': n, 'edges': dag_edges(r, n)})(r.randint(1, 7)),
                             oracle=lambda i, r: r == max_path_dag(i['n'], i['edges'])),
    'shortest-common-supersequence': dict(gen=lambda r: {'X': ''.join(r.choice('ABC') for _ in range(r.randint(1, 6))), 'Y': ''.join(r.choice('ABC') for _ in range(r.randint(1, 6)))},
                                          oracle=lambda i, r: scs_ok(i['X'], i['Y'], r)),
    'reach-n': dict(gen=lambda r: {'queries': [r.randint(1, 60) for _ in range(r.randint(1, 6))]},
                    oracle=lambda i, r: r == ['YES' if n % 3 else 'NO' for n in i['queries']]),
    # N x N, N >= 2, the start cell empty (the problem's constraints).
    'grid-coins': dict(gen=lambda r: (lambda n: {'grid': put(grid(r, n, n, wall='@', p=0.4), 0, 0, '.')})(r.randint(2, 6))),
    'all-lcs': dict(gen=lambda r: {'a': ''.join(r.choice('AB') for _ in range(r.randint(1, 6))), 'b': ''.join(r.choice('AB') for _ in range(r.randint(1, 6)))},
                    # Length, one LCS (printSequence), then every distinct LCS (a set).
                    oracle=lambda i, r: r[0] == lcs_len(i['a'], i['b']) and set(r[2:]) == (all_lcs(i['a'], i['b']) or {''}) and r[1] in set(r[2:])),
    'all-lis': dict(gen=lambda r: {'dna': ''.join(r.choice('ACGT') for _ in range(r.randint(1, 8)))}, oracle=lambda i, r: r[0] == lis_len(i['dna'])),
    # Graphs
    'adjacency-matrix': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n * 2))})(r.randint(1, 6)),
                             oracle=lambda i, r: r == [[1 if a == b or [a, b] in i['edges'] or [b, a] in i['edges'] else 0 for b in range(i['node'])] for a in range(i['node'])]),
    'adjacency-list': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n * 2))})(r.randint(1, 6))),
    'edge-list': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n * 2))})(r.randint(1, 6)),
                      oracle=lambda i, r: r == [f'{a} {b}' for a, b in i['edges']]),
    'connected-components': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n))})(r.randint(1, 8)),
                                 oracle=lambda i, r: r == len(components(i['node'], i['edges']))),
    'node-connectivity': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n)), 'source': r.randrange(n), 'destination': r.randrange(n)})(r.randint(1, 8)),
                              oracle=lambda i, r: r == ['Node is connected' if i['destination'] in bfs_dist(i['node'], i['edges'], i['source']) else 'Not Connected']),
    'single-source-bfs-distance': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n + 2)), 'source': r.randrange(n), 'destination': r.randrange(n)})(r.randint(1, 8)),
                                       oracle=lambda i, r: r == ['Shortest Distance : ' + str(bfs_dist(i['node'], i['edges'], i['source']).get(i['destination'], -1))]),
    'bfs-shortest-path-print': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n + 2)), 'source': r.randrange(n), 'destination': r.randrange(n)})(r.randint(1, 8))),
    'cycle-directed-dfs': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n + 1), directed=True)})(r.randint(1, 7)),
                               oracle=lambda i, r: r == ('Cycle Detected' if has_cycle_directed(i['node'], i['edges']) else 'No Cycle')),
    'cycle-undirected-bfs': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n))})(r.randint(1, 7)),
                                 oracle=lambda i, r: r == ('Cycle Detected' if has_cycle_undirected(i['node'], i['edges']) else 'No Cycle')),
    'cycle-undirected-dfs': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n))})(r.randint(1, 7)),
                                 oracle=lambda i, r: r[-1] == ('Cycle Detected' if has_cycle_undirected(i['node'], i['edges']) else 'No Cycle')),
    'negative-cycle-floyd': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n + 2), directed=True, weighted=(-4, 9))})(r.randint(1, 5)),
                                 oracle=lambda i, r: (r == 'Negative Weighted Cycle Detected') == any_neg_cycle(i['node'], i['edges'])),
    'bellman-ford-negative-cycle': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n + 2), directed=True, weighted=(-4, 9))})(r.randint(1, 5)),
                                        oracle=lambda i, r: (r == 'Cycle Detected For negative weighted graph') == neg_cycle_reachable(i['node'], i['edges'])[0]),
    'dijkstra-priority-queue': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n + 3), weighted=(1, 9))})(r.randint(1, 7)),
                                    oracle=lambda i, r: r == dijkstra_ref(i['node'], i['edges'])),
    'cycle-detection-dsu': dict(gen=lambda r: (lambda n: {'node': n, 'edges': edges(r, n, r.randint(0, n))})(r.randint(1, 7)),
                                oracle=lambda i, r: r == ('Cycle Detected' if has_cycle_undirected(i['node'], i['edges']) else 'No Cycle')),
    'grid-bfs': dict(gen=lambda r: (lambda n, m: {'n': n, 'm': m, 'grid': ['.' * m] * n, 'si': r.randrange(n), 'sj': r.randrange(m)})(r.randint(1, 5), r.randint(1, 5)),
                     oracle=lambda i, r: sorted(r) == sorted((a, b) for a in range(i['n']) for b in range(i['m']))),
    'grid-dfs': dict(gen=lambda r: (lambda n, m: {'n': n, 'm': m, 'grid': ['.' * m] * n, 'si': r.randrange(n), 'sj': r.randrange(m)})(r.randint(1, 5), r.randint(1, 5)),
                     oracle=lambda i, r: sorted(r) == sorted((a, b) for a in range(i['n']) for b in range(i['m']))),
    'grid-shortest-distance': dict(
        gen=lambda r: (lambda g: (lambda si, sj, di, dj: {'grid': put(g, si, sj, '.'), 'si': si, 'sj': sj, 'di': di, 'dj': dj})(
            r.randrange(len(g)), r.randrange(len(g[0])), r.randrange(len(g)), r.randrange(len(g[0]))))(grid(r)),
        oracle=lambda i, r: r == grid_bfs(i['grid'], (i['si'], i['sj']), lambda ch: ch == '.').get((i['di'], i['dj']), -1)),
    'knight-moves': dict(gen=lambda r: {'tests': [(lambda n, m: {'n': n, 'm': m, 'si': r.randrange(n), 'sj': r.randrange(m), 'di': r.randrange(n), 'dj': r.randrange(m)})(r.randint(1, 6), r.randint(1, 6)) for _ in range(r.randint(1, 3))]},
                         oracle=lambda i, r: r == [grid_bfs(['.' * t['m']] * t['n'], (t['si'], t['sj']), lambda ch: True,
                                                            [(-2, 1), (-2, -1), (2, 1), (2, -1), (-1, 2), (1, 2), (-1, -2), (1, -2)]).get((t['di'], t['dj']), -1) for t in i['tests']]),
    'maze-path': dict(gen=lambda r: (lambda g: (lambda cells: {'grid': put(put(g, *cells[0], 'R'), *cells[1], 'D')})(
        r.sample([(a, b) for a in range(len(g)) for b in range(len(g[0]))], 2)))(grid(r, n=r.randint(1, 6), m=r.randint(2, 6))),
        oracle=lambda i, r: (lambda g: (lambda d: (sum(row.count('X') for row in r) == (d - 1 if d is not None else 0)))(
            grid_bfs(g, next((a, b) for a in range(len(g)) for b in range(len(g[0])) if g[a][b] == 'R'), lambda ch: ch != '#').get(
                next((a, b) for a in range(len(g)) for b in range(len(g[0])) if g[a][b] == 'D'))))(i['grid'])),
    'can-go': dict(gen=lambda r: (lambda g: (lambda cells: {'grid': put(put(g, *cells[0], 'A'), *cells[1], 'B')})(
        r.sample([(a, b) for a in range(len(g)) for b in range(len(g[0]))], 2)))(grid(r, n=r.randint(1, 6), m=r.randint(2, 6))),
        oracle=lambda i, r: r == ('YES' if next((a, b) for a in range(len(i['grid'])) for b in range(len(i['grid'][0])) if i['grid'][a][b] == 'B') in grid_bfs(
            i['grid'], next((a, b) for a in range(len(i['grid'])) for b in range(len(i['grid'][0])) if i['grid'][a][b] == 'A'), lambda ch: ch != '#') else 'NO')),
    'same-component': dict(
        gen=lambda r: (lambda g: (lambda si, sj, di, dj: {'grid': put(put(g, si, sj, '.'), di, dj, '.'), 'si': si, 'sj': sj, 'di': di, 'dj': dj})(
            r.randrange(len(g)), r.randrange(len(g[0])), r.randrange(len(g)), r.randrange(len(g[0]))))(grid(r, wall='-')),
        oracle=lambda i, r: r == ('YES' if (i['di'], i['dj']) in grid_bfs(i['grid'], (i['si'], i['sj']), lambda ch: ch == '.') else 'NO')),
    'count-rooms': dict(gen=lambda r: {'grid': grid(r, p=0.45)}, oracle=lambda i, r: r == (sorted(grid_components(i['grid'])) or [0])),
    'count-apartments': dict(gen=lambda r: {'grid': grid(r, p=0.45)}, oracle=lambda i, r: r == len(grid_components(i['grid']))),
    'min-component-area': dict(gen=lambda r: {'grid': grid(r, wall='-', p=0.45)}, oracle=lambda i, r: r == min(grid_components(i['grid']), default=-1)),
    # Backtracking and greedy
    'backtracking-on-array': dict(gen=lambda r: {'n': r.randint(0, 7)},
                                  oracle=lambda i, r: r == [' '.join(str(k + 1) for k in range(i['n'])), ' '.join(str(k - 1) for k in range(i['n']))]),
    'knights-tour': dict(gen=lambda r: {'grid': r.choice([
        [[0, 3, 6], [5, 8, 1], [2, 7, 4]],
        [[0, 11, 16, 7, 20], [17, 6, 21, 12, 15], [10, 1, 8, 19, 4], [5, 18, 3, 14, 9], [22, 13, 24, 23, 2]],
        [[0, 5, 2], [3, 8, 7], [6, 1, 4]], [[0]], [[1]]])}),
    'graph-coloring-optimization': dict(gen=lambda r: (lambda V: {'V': V, 'edges': edges(r, V, r.randint(0, V * 2))})(r.randint(1, 6)),
                                        oracle=lambda i, r: r[0] == chromatic(i['V'], i['edges']) and all(r[1][u] != r[1][v] for u, v in i['edges'])),
    'optimal-merge-pattern': dict(gen=lambda r: {'files': arr(r, 1, 8, 1, 50)}, oracle=lambda i, r: r == merge_cost(i['files'])),
}
