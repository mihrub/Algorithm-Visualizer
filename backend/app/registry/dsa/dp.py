"""Dynamic Programming/ programs not covered by the original catalog."""
import random

from . import entry

CAT = 'Dynamic Programming'
_CALLS = {'expr': '@calls', 'label': 'calls waiting'}
_OUT = {'expr': 'out', 'label': 'printed'}


def _rand(n, lo=1, hi=20):
    rnd = random.Random(n)
    return [rnd.randint(lo, hi) for _ in range(n)]


def _arr(expr, *pointers, size=None, extras=None):
    v = {'type': '1d_array', 'expr': expr, 'pointers': [p if isinstance(p, list) else [p, p] for p in pointers]}
    if size:
        v['size'] = size
    if extras:
        v['extras'] = extras
    return v


def _table(expr, row, col, extras=None):
    v = {'type': '2d_matrix', 'expr': expr, 'pointers': [['row', row], ['col', col]]}
    if extras:
        v['extras'] = extras
    return v


FIB_BOTTOM_UP = entry(
    id='fibonacci-bottom-up', name='Fibonacci (Bottom-Up Table)', category=CAT, source='Dynamic Programming/fibonacci_bottom_up.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'n': 10}, bench=lambda n: {'n': n}, bench_sizes=[10, 20, 40, 80],
    view=_arr('fibo', 'i', size='n + 1'),
    desc=['fibo[0] = 0 and fibo[1] = 1.', 'Fill the table upward: fibo[i] = fibo[i - 1] + fibo[i - 2].',
          'Each value is computed once from two already stored ones: O(n), instead of the exponential plain recursion.'],
    pseudo='''
        fibo[0] <- 0; fibo[1] <- 1
        for i from 2 to n
            fibo[i] <- fibo[i - 1] + fibo[i - 2]
        print fibo[n]
    ''',
    python='''
        def execute(params):
            n = params['n']
            fibo = [-1] * 1005                        # @c 14 @p 1
            fibo[0] = 0                               # @c 17 @p 1
            fibo[1] = 1                               # @c 18 @p 1
            for i in range(2, n + 1):                 # @c 20 @p 2
                fibo[i] = fibo[i - 1] + fibo[i - 2]   # @c 21 @p 3 @say fibo[{i}] = {fibo[i - 1]} + {fibo[i - 2]} = {fibo[i]}
            return fibo[n]                            # @c 24 @p 4
    ''',
)

_FIB_MEMO_PSEUDO = '''
    fibo(n)
        if n is a base case: return it
        if dp[n] is stored: return dp[n]
        dp[n] <- fibo(n - 1) + fibo(n - 2)
        return dp[n]
'''

FIB_TOP_DOWN = entry(
    id='fibonacci-top-down', name='Fibonacci (Top-Down Memoization)', category=CAT, source='Dynamic Programming/fibonacci_top_down.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'n': 8}, bench=lambda n: {'n': n}, bench_sizes=[10, 20, 40, 80],
    view=_arr('dp', ['i', 'n'], size='^n + 1', extras=[_CALLS]),
    desc=['fibo(n) = fibo(n - 1) + fibo(n - 2), with fibo(0) = 0 and fibo(1) = 1.',
          'Before computing, look in dp: a stored value is returned at once.',
          'So each fibo(k) is computed once and every later call is O(1): O(n) instead of O(2ⁿ).'],
    pseudo=_FIB_MEMO_PSEUDO,
    python='''
        dp = []


        def fibo(n):
            if n == 0 or n == 1:                      # @c 12 @p 2 @if n == 0 or n == 1 => fibo({n}) = {n} | fibo({n}) needs work
                return n                              # @c 13 @p 2
            if dp[n] != -1:                           # @c 15 @p 3 @if dp[n] != -1 => fibo({n}) is already stored: {dp[n]} | fibo({n}) is not stored yet
                return dp[n]                          # @c 16 @p 3
            dp[n] = fibo(n - 1) + fibo(n - 2)         # @c 18 @p 4 @say dp[{n}] = {dp[n]}
            return dp[n]                              # @c 19 @p 5


        def execute(params):
            global dp
            n = params['n']
            dp = [-1] * 1005                          # @c 27
            result = fibo(n)                          # @c 29 @say fibo({n}) = {result}
            return result                             # @c 31
    ''',
)

CLIMBING_STAIRS = entry(
    id='climbing-stairs', name='Climbing Stairs', category=CAT, source='Dynamic Programming/climbing_stairs.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'n': 5}, bench=lambda n: {'n': n}, bench_sizes=[5, 10, 20, 40],
    view=_arr('dp', ['i', 'n'], size='^n + 1', extras=[_CALLS]),
    desc=['Count the ways to climb n steps taking 1 or 2 at a time.',
          'The last move is a 1-step or a 2-step, so ways(n) = ways(n - 1) + ways(n - 2): a Fibonacci sequence.',
          'ways(1) = 1 and ways(2) = 2. Memoized in dp, it is O(n).'],
    pseudo=_FIB_MEMO_PSEUDO,
    python='''
        dp = []


        def fibo(n):
            if n == 1 or n == 2:                      # @c 12 @p 2 @if n == 1 or n == 2 => {n} steps: {n} ways | {n} steps needs work
                return n                              # @c 13 @p 2
            if dp[n] != -1:                           # @c 15 @p 3 @if dp[n] != -1 => ways({n}) is stored: {dp[n]} | ways({n}) is not stored yet
                return dp[n]                          # @c 16 @p 3
            dp[n] = fibo(n - 1) + fibo(n - 2)         # @c 18 @p 4 @say ways({n}) = {dp[n]}
            return dp[n]                              # @c 19 @p 5


        def execute(params):
            global dp
            n = params['n']
            dp = [-1] * 50                            # @c 24
            result = fibo(n)                          # @c 29 @say {result} ways to climb {n} steps
            return result                             # @c 31
    ''',
)

FROG_1 = entry(
    id='frog-1', name='Frog 1 (Jump 1 or 2)', category=CAT, source='Dynamic Programming/frog-1.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'h': [10, 30, 40, 20]}, bench=lambda n: {'h': _rand(n, 1, 100)},
    view=_arr('dp', 'i', extras=[{'expr': 'v', 'label': 'heights (1-indexed)'}]),
    desc=['A frog on stone 1 must reach stone n, jumping 1 or 2 stones; a jump costs the height difference.',
          'dp[i] = the cheapest cost to reach stone i.',
          'dp[i] = min(dp[i - 1] + |h[i] - h[i - 1]|, dp[i - 2] + |h[i] - h[i - 2]|). O(n). (AtCoder DP Contest, problem A.)'],
    pseudo='''
        dp[1] <- 0
        if n >= 2: dp[2] <- |v[2] - v[1]|
        for i from 3 to n
            dp[i] <- min(dp[i-1] + |v[i] - v[i-1]|, dp[i-2] + |v[i] - v[i-2]|)
        print dp[n]
    ''',
    python='''
        def execute(params):
            h = params['h']
            n = len(params['h'])
            v = [0] + list(h)                         # @c 16
            dp = [0] * (n + 1)                        # @c 20 @p 1
            dp[1] = 0                                 # @c 21 @p 1
            if n >= 2:                                # @c 22 @p 2 @if n >= 2 => A second stone: one jump from the first | Only one stone: the cost is 0
                dp[2] = abs(v[2] - v[1])              # @c 22 @p 2 @say dp[2] = |{v[2]} - {v[1]}| = {dp[2]}
            for i in range(3, n + 1):                 # @c 24 @p 3
                dp[i] = min(dp[i - 1] + abs(v[i] - v[i - 1]), dp[i - 2] + abs(v[i] - v[i - 2]))   # @c 25 @p 4 @say dp[{i}] = min({dp[i - 1] + abs(v[i] - v[i - 1])}, {dp[i - 2] + abs(v[i] - v[i - 2])}) = {dp[i]}
            return dp[n]                              # @c 29 @p 5
    ''',
)

FROG_2 = entry(
    id='frog-2', name='Frog 2 (Jump Up to K)', category=CAT, source='Dynamic Programming/frog-2.cpp',
    complexity=('O(n·k)', 'O(n·k)', 'O(n·k)', 'O(n)'),
    default_input={'h': [10, 30, 40, 50, 20], 'k': 3}, bench=lambda n: {'h': _rand(n, 1, 100), 'k': 3},
    view=_arr('dp', 'i', 'j', extras=[{'expr': 'v', 'label': 'heights (1-indexed)'}]),
    desc=['Like Frog 1, but the frog may jump up to k stones ahead.',
          'dp[i] = min over the k stones j before i of dp[j] + |h[i] - h[j]|.',
          'Every stone checks k predecessors: O(n·k). (AtCoder DP Contest, problem B.)'],
    pseudo='''
        dp[1] <- 0; every other dp[i] <- infinity
        for i from 2 to n
            for j from max(1, i - k) to i - 1
                dp[i] <- min(dp[i], dp[j] + |v[i] - v[j]|)
        print dp[n]
    ''',
    python='''
        INT_MAX = 2147483647


        def execute(params):
            h, k = params['h'], params['k']
            n = len(params['h'])
            v = [0] + list(h)                         # @c 17
            dp = [INT_MAX] * (n + 1)                  # @c 21 @p 1
            dp[1] = 0                                 # @c 22 @p 1
            for i in range(2, n + 1):                 # @c 24 @p 2
                for j in range(max(1, i - k), i):     # @c 25 @p 3
                    dp[i] = min(dp[i], dp[j] + abs(v[i] - v[j]))   # @c 26 @p 4 @say From stone {j}: {dp[j] + abs(v[i] - v[j])}; dp[{i}] = {dp[i]}
            return dp[n]                              # @c 30 @p 5
    ''',
)

VACATION = entry(
    id='vacation', name='Vacation (No Activity Twice in a Row)', category=CAT, source='Dynamic Programming/vacation.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'hp': [[10, 40, 70], [20, 50, 80], [30, 60, 90]]},
    bench=lambda n: {'hp': [_rand(3, 1, 100) for _ in range(n)]},
    view=_table('dp', 'i', 'j', extras=[{'expr': 'hp', 'label': 'happiness', 'kind': 'value'}]),
    desc=['Each day pick one of three activities, never the same one two days running, to maximise total happiness.',
          'dp[i][j] = the best total up to day i if day i is activity j.',
          'dp[i][j] = hp[i][j] + the best of yesterday\'s other two activities. O(3·n). (AtCoder DP Contest, problem C.)'],
    pseudo='''
        dp[0] <- hp[0]
        for i from 1 to n - 1
            for j from 0 to 2
                b <- max of dp[i - 1][k] for k != j
                dp[i][j] <- hp[i][j] + b
        print max(dp[n - 1])
    ''',
    python='''
        def execute(params):
            hp = params['hp']
            n = len(params['hp'])
            dp = [[0, 0, 0] for _ in range(n)]        # @c 22 @p 1
            dp[0] = list(hp[0])                       # @c 23 @p 1
            for i in range(1, n):                     # @c 25 @p 2
                for j in range(3):                    # @c 26 @p 3
                    b = 0                             # @c 27 @p 4
                    for k in range(3):                # @c 28 @p 4
                        if k != j:                    # @c 29 @p 4
                            b = max(b, dp[i - 1][k])  # @c 30 @p 4
                    dp[i][j] = hp[i][j] + b           # @c 32 @p 5 @say Day {i}, activity {j}: {hp[i][j]} + {b} = {dp[i][j]}
            return max(dp[n - 1])                     # @c 36 @p 6
    ''',
)

GRID_PATHS = entry(
    id='grid-paths', name='Grid 1 (Paths Around Walls)', category=CAT, source='Dynamic Programming/grid-1.cpp',
    complexity=('O(h·w)', 'O(h·w)', 'O(h·w)', 'O(h·w)'),
    default_input={'grid': ['...#', '.#..', '....']},
    bench=lambda n: {'grid': ['.' * max(2, n // 4)] * max(2, n // 4)},
    view=_table('dp', 'i', 'j', extras=[{'expr': 'grid[1:]', 'label': 'grid'}]),
    desc=['Count the paths from the top-left to the bottom-right cell moving only right or down, never through a wall (#).',
          'dp[i][j] = paths reaching (i, j) = paths from above + paths from the left; a wall gets 0.',
          'Counts are taken mod 1,000,000,007. O(h·w). (AtCoder DP Contest, problem H.)'],
    pseudo='''
        dp[1][1] <- 1
        for each cell (i, j) in row order
            if it is the start: skip
            if it is a wall: dp[i][j] <- 0
            else dp[i][j] <- (dp[i - 1][j] + dp[i][j - 1]) mod 1e9+7
        print dp[h][w]
    ''',
    python='''
        MOD = 1000000007


        def execute(params):
            rows = params['grid']
            h, w = len(params['grid']), len(params['grid'][0])
            grid = [''] + [' ' + r for r in rows]     # @c 21
            dp = [[0] * (w + 1) for _ in range(h + 1)]   # @c 24 @p 1
            dp[1][1] = 1                              # @c 25 @p 1
            for i in range(1, h + 1):                 # @c 27 @p 2
                for j in range(1, w + 1):             # @c 28 @p 2
                    if i == 1 and j == 1:             # @c 29 @p 3
                        continue                      # @c 30 @p 3
                    if grid[i][j] == '#':             # @c 32 @p 4 @if grid[i][j] == '#' => ({i}, {j}) is a wall: 0 paths | ({i}, {j}) is open
                        dp[i][j] = 0                  # @c 33 @p 4
                        continue                      # @c 34 @p 4
                    dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % MOD   # @c 37 @p 5 @say {dp[i - 1][j]} from above + {dp[i][j - 1]} from the left = {dp[i][j]}
            return dp[h][w]                           # @c 41 @p 6
    ''',
)

_KNAP_INPUT = {'items': [[10, 4], [4, 3], [7, 2], [5, 5]], 'W': 8}


def _knap_bench(n):
    rnd = random.Random(n)
    return {'items': [[rnd.randint(1, 20), rnd.randint(1, 8)] for _ in range(n)], 'W': 2 * n}


KNAPSACK_RECURSIVE = entry(
    id='knapsack-recursive', name='0/1 Knapsack (Plain Recursion)', category=CAT, source='Dynamic Programming/knapsack_naive.cpp',
    complexity=('O(2ⁿ)', 'O(2ⁿ)', 'O(2ⁿ)', 'O(n)'),
    default_input=_KNAP_INPUT, bench=_knap_bench, bench_sizes=[4, 6, 8, 10],
    view={'type': 'containers', 'items': [
        {'expr': 'val', 'kind': 'list', 'label': 'value', 'at': 'i'},
        {'expr': 'weight', 'kind': 'list', 'label': 'weight', 'at': 'i'},
        {'expr': '@calls', 'kind': 'stack', 'label': 'knapsack(i, room) waiting'},
    ]},
    desc=['knapsack(i, room) = the best value from items 0..i with room capacity left.',
          'No items or no room: 0. If item i fits, take the better of taking it and leaving it; otherwise leave it.',
          'The same subproblems are solved again and again: O(2ⁿ). The memoized version below fixes that.'],
    pseudo='''
        knapsack(i, room)
            if i < 0 or room <= 0: return 0
            if weight[i] <= room
                take <- knapsack(i - 1, room - weight[i]) + val[i]
                leave <- knapsack(i - 1, room)
                return max(take, leave)
            else return knapsack(i - 1, room)
    ''',
    python='''
        val = []
        weight = []


        def knapsack(i, max_weight):
            if i < 0 or max_weight <= 0:              # @c 23 @p 2 @if i < 0 or max_weight <= 0 => Nothing left: 0 | Item {i} (value {val[i]}, weight {weight[i]}), room {max_weight}
                return 0                              # @c 24 @p 2
            if weight[i] <= max_weight:               # @c 26 @p 3 @if weight[i] <= max_weight => Item {i} fits: try taking and leaving it | Item {i} does not fit
                op1 = knapsack(i - 1, max_weight - weight[i]) + val[i]   # @c 27 @p 4 @say Taking item {i}: {op1}
                op2 = knapsack(i - 1, max_weight)     # @c 28 @p 5 @say Leaving item {i}: {op2}
                return max(op1, op2)                  # @c 29 @p 6
            else:
                return knapsack(i - 1, max_weight)    # @c 32 @p 7


        def execute(params):
            global val, weight
            items, max_weight = params['items'], params['W']
            n = len(params['items'])
            val = [v for v, w in items]               # @c 43
            weight = [w for v, w in items]            # @c 43
            best = knapsack(n - 1, max_weight)        # @c 46 @say The best value is {best}
            return best                               # @c 48
    ''',
)

KNAPSACK_MEMO = entry(
    id='knapsack-memo', name='0/1 Knapsack (Top-Down Memoization)', category=CAT, source='Dynamic Programming/knapsack_top_down.cpp',
    complexity=('O(n·W)', 'O(n·W)', 'O(n·W)', 'O(n·W)'),
    default_input=_KNAP_INPUT, bench=_knap_bench, bench_sizes=[4, 8, 12, 16],
    view=_table('dp', 'i', 'max_weight', extras=[{'expr': 'val', 'label': 'value'}, {'expr': 'weight', 'label': 'weight'}, _CALLS]),
    desc=['The same recursion as the plain version, but every answer is stored in dp[i][room] (-1 = not yet known).',
          'A stored answer is returned at once, so each of the n·W subproblems is solved once.',
          'O(n·W) time and space.'],
    pseudo='''
        knapsack(i, room)
            if i < 0 or room <= 0: return 0
            if dp[i][room] != -1: return dp[i][room]
            if weight[i] <= room
                dp[i][room] <- max(knapsack(i-1, room - weight[i]) + val[i], knapsack(i-1, room))
            else dp[i][room] <- knapsack(i-1, room)
            return dp[i][room]
    ''',
    python='''
        val = []
        weight = []
        dp = []


        def knapsack(i, max_weight):
            if i < 0 or max_weight <= 0:              # @c 24 @p 2
                return 0                              # @c 25 @p 2
            if dp[i][max_weight] != -1:               # @c 27 @p 3 @if dp[i][max_weight] != -1 => dp[{i}][{max_weight}] is stored: {dp[i][max_weight]} | dp[{i}][{max_weight}] is new
                return dp[i][max_weight]              # @c 28 @p 3
            if weight[i] <= max_weight:               # @c 31 @p 4
                op1 = knapsack(i - 1, max_weight - weight[i]) + val[i]   # @c 32 @p 5 @say Taking item {i}: {op1}
                op2 = knapsack(i - 1, max_weight)     # @c 33 @p 5 @say Leaving item {i}: {op2}
                dp[i][max_weight] = max(op1, op2)     # @c 34 @p 5 @say dp[{i}][{max_weight}] = {dp[i][max_weight]}
                return dp[i][max_weight]              # @c 35 @p 7
            else:
                dp[i][max_weight] = knapsack(i - 1, max_weight)   # @c 38 @p 6 @say dp[{i}][{max_weight}] = {dp[i][max_weight]}
                return dp[i][max_weight]              # @c 39 @p 7


        def execute(params):
            global val, weight, dp
            items, max_weight = params['items'], params['W']
            n = len(params['items'])
            val = [v for v, w in items]               # @c 50
            weight = [w for v, w in items]            # @c 50
            dp = [[-1] * (max_weight + 1) for _ in range(n + 1)]   # @c 55
            best = knapsack(n - 1, max_weight)        # @c 59 @say The best value is {best}
            return best                               # @c 61
    ''',
)

KNAPSACK_2 = entry(
    id='knapsack-large-weights', name='Knapsack 2 (DP over Value)', category=CAT, source='Dynamic Programming/knapsack-2.cpp',
    complexity=('O(n·V)', 'O(n·V)', 'O(n·V)', 'O(V)'),
    default_input={'items': [[3, 30], [4, 50], [5, 60]], 'W': 8},
    bench=lambda n: {'items': [[w, v] for v, w in _knap_bench(n)['items']], 'W': 2 * n},
    view=_arr('dp', 'j', 'i', extras=[{'expr': 'w', 'label': 'weights'}, {'expr': 'v', 'label': 'values'}]),
    desc=['When weights are huge but values are small, index the table by value instead of weight.',
          'dp[x] = the lightest set of items with total value exactly x (∞ if impossible).',
          'For each item, for x from the top down: dp[x] = min(dp[x], dp[x - v] + w), as in 0/1 knapsack.',
          'The answer is the largest x with dp[x] ≤ W. O(n·V), V = total value. (AtCoder DP Contest, problem E.)'],
    pseudo='''
        dp[0] <- 0; every other dp[x] <- infinity
        for each item (w, v)
            for x from total down to v
                dp[x] <- min(dp[x], dp[x - v] + w)
        answer <- largest x with dp[x] <= W
    ''',
    python='''
        INF = float('inf')


        def execute(params):
            items, a = params['items'], params['W']
            n = len(params['items'])
            w = [x[0] for x in items]                 # @c 24
            v = [x[1] for x in items]                 # @c 24
            total = sum(v)                            # @c 25
            dp = [INF] * (total + 1)                  # @c 29 @p 1
            dp[0] = 0                                 # @c 30 @p 1
            for i in range(n):                        # @c 32 @p 2
                for j in range(total, v[i] - 1, -1):  # @c 33 @p 3
                    if dp[j - v[i]] + w[i] < dp[j]:   # @c 34 @p 4
                        dp[j] = dp[j - v[i]] + w[i]   # @c 35 @p 4 @say Value {j} now weighs {dp[j]}
            ans = 0                                   # @c 40 @p 5
            for j in range(total + 1):                # @c 41 @p 5
                if dp[j] <= a:                        # @c 42 @p 5
                    ans = j                           # @c 43 @p 5 @say Value {j} fits in {a}
            return ans                                # @c 47
    ''',
)


def _subset_entry(*, id, name, source, fn, desc, pseudo, py, execute_py, default, bench, out=False):
    extras = [{'expr': 'arr', 'label': 'arr'}, _CALLS] + ([_OUT] if out else [])
    return entry(
        id=id, name=name, category=CAT, source=source,
        complexity=('O(n·S)', 'O(n·S)', 'O(n·S)', 'O(n·S)'),
        default_input=default, bench=bench, bench_sizes=[4, 6, 8, 10],
        view=_table('dp', 'i', 'sum', extras=extras),
        desc=desc, pseudo=pseudo, python=py + execute_py,
    )


COUNT_SUBSET_SUM = _subset_entry(
    id='count-subset-sum', name='Count Subsets with a Given Sum', source='Dynamic Programming/count_sum.cpp', fn='count_sum',
    default={'arr': [1, 2, 3, 4, 5], 'sum': 5},
    bench=lambda n: {'arr': _rand(n, 1, 6), 'sum': n},
    desc=['count_sum(i, sum) = how many subsets of items 0..i add up to sum.',
          'With no items left, the empty subset counts only if sum is 0.',
          'If item i fits, add the counts with it and without it; otherwise only without it.',
          'dp[i][sum] stores each answer: O(n·S).'],
    pseudo='''
        count_sum(i, sum)
            if i < 0: return 1 if sum = 0 else 0
            if dp[i][sum] is stored: return it
            if sum >= arr[i]: dp[i][sum] <- count_sum(i-1, sum - arr[i]) + count_sum(i-1, sum)
            else dp[i][sum] <- count_sum(i-1, sum)
            return dp[i][sum]
    ''',
    py='''
        arr = []
        dp = []


        def count_sum(i, sum):
            if i < 0:                                 # @c 13 @p 2
                if sum == 0:                          # @c 14 @p 2 @if sum == 0 => The sum is reached: 1 way | {sum} is left over: 0 ways
                    return 1                          # @c 15 @p 2
                else:
                    return 0                          # @c 18 @p 2
            if dp[i][sum] != -1:                      # @c 22 @p 3
                return dp[i][sum]                     # @c 23 @p 3
            if sum >= arr[i]:                         # @c 26 @p 4
                op1 = count_sum(i - 1, sum - arr[i])  # @c 27 @p 4 @say With {arr[i]}: {op1} ways
                op2 = count_sum(i - 1, sum)           # @c 28 @p 4 @say Without {arr[i]}: {op2} ways
                dp[i][sum] = op1 + op2                # @c 29 @p 4 @say dp[{i}][{sum}] = {dp[i][sum]}
                return dp[i][sum]                     # @c 30 @p 6
            else:
                dp[i][sum] = count_sum(i - 1, sum)    # @c 33 @p 5 @say dp[{i}][{sum}] = {dp[i][sum]}
                return dp[i][sum]                     # @c 34 @p 6
    ''',
    execute_py='''

        def execute(params):
            global arr, dp
            values, total = params['arr'], params['sum']
            n = len(params['arr'])
            arr = list(values)                        # @c 44
            dp = [[-1] * (total + 1) for _ in range(n + 1)]   # @c 52
            ways = count_sum(n - 1, total)            # @c 56 @say {ways} subsets add up to {total}
            return ways                               # @c 59
    ''',
)

EQUAL_SUM = _subset_entry(
    id='equal-sum-partition', name='Equal Sum Partition', source='Dynamic Programming/equal_sum.cpp', fn='equal_sum',
    default={'arr': [1, 5, 11, 5]}, bench=lambda n: {'arr': _rand(n, 1, 6)}, out=True,
    desc=['Can the array be split into two groups with the same sum?',
          'An odd total cannot be halved: NO.',
          'Otherwise ask whether some subset adds up to half the total (subset sum).',
          'Each (i, sum) is worked out once and stored in dp: O(n · sum).'],
    pseudo='''
        total <- sum of arr
        if total is odd: print NO
        else print YES if equal_sum(n - 1, total / 2) else NO
        equal_sum(i, sum)
            if i < 0: return sum = 0
            if sum >= arr[i]: return equal_sum(i-1, sum - arr[i]) or equal_sum(i-1, sum)
            else return equal_sum(i-1, sum)
    ''',
    py='''
        arr = []
        dp = []
        out = []


        def equal_sum(i, sum):
            if i < 0:                                 # @c 13 @p 5
                if sum == 0:                          # @c 14 @p 5
                    return True                       # @c 15 @p 5
                else:
                    return False                      # @c 18 @p 5
            if dp[i][sum] != -1:                      # @c "if(dp[i][sum] != -1) return dp[i][sum];" @p 6 @if dp[i][sum] != -1 => Already worked out: {dp[i][sum]} | Not stored yet
                return dp[i][sum]                     # @c "if(dp[i][sum] != -1) return dp[i][sum];" @p 6
            if sum >= arr[i]:                         # @c 22 @p 6
                op1 = equal_sum(i - 1, sum - arr[i])  # @c 23 @p 6
                op2 = equal_sum(i - 1, sum)           # @c 24 @p 6
                dp[i][sum] = op1 or op2               # @c 25 @p 6 @say Can items 0..{i} make {sum}? {op1 or op2}
                return dp[i][sum]                     # @c 26 @p 6
            else:
                dp[i][sum] = equal_sum(i - 1, sum)    # @c 29 @p 7
                return dp[i][sum]                     # @c 30 @p 7
    ''',
    execute_py='''

        def execute(params):
            global arr, dp
            values = params['arr']
            n = len(params['arr'])
            arr = list(values)                        # @c 40
            sum = 0                                   # @c 43 @p 1
            for i in range(n):                        # @c 44 @p 1
                sum += arr[i]                         # @c 45 @p 1
            if sum % 2 == 0:                          # @c 48 @p 2 @if sum % 2 == 0 => The total {sum} is even: look for {sum // 2} | The total {sum} is odd: NO
                dp = [[-1] * (sum + 1) for _ in range(n + 1)]   # @c 51 @p 3
                if equal_sum(n - 1, sum // 2):        # @c 54 @p 3
                    out.append('YES')                 # @c 55 @p 3
                else:
                    out.append('NO')                  # @c 58 @p 3
            else:
                out.append('NO')                      # @c 63 @p 2
            return out                                # @c 66
    ''',
)

SUBSET_SUM_MEMO = _subset_entry(
    id='subset-sum-memo', name='Subset Sum (Top-Down Memoization)', source='Dynamic Programming/subset_sum_dp.cpp', fn='subset_sum',
    default={'arr': [3, 34, 4, 12, 5, 2], 'sum': 9}, bench=lambda n: {'arr': _rand(n, 1, 9), 'sum': n}, out=True,
    desc=['subset_sum(i, sum) answers: can some of items 0..i add up to sum?',
          'With no items left, only sum 0 works.',
          'If item i fits, try with it and without it; otherwise without it.',
          'dp[i][sum] stores each answer, so each (i, sum) is solved once: O(n·S).'],
    pseudo='''
        subset_sum(i, sum)
            if i < 0: return sum = 0
            if dp[i][sum] is stored: return it
            if sum >= arr[i]: dp[i][sum] <- subset_sum(i-1, sum - arr[i]) or subset_sum(i-1, sum)
            else dp[i][sum] <- subset_sum(i-1, sum)
            return dp[i][sum]
    ''',
    py='''
        arr = []
        dp = []
        out = []


        def subset_sum(i, sum):
            if i < 0:                                 # @c 13 @p 2
                if sum == 0:                          # @c 14 @p 2
                    return True                       # @c 15 @p 2
                else:
                    return False                      # @c 18 @p 2
            if dp[i][sum] != -1:                      # @c 22 @p 3
                return dp[i][sum]                     # @c 23 @p 3
            if sum >= arr[i]:                         # @c 26 @p 4
                op1 = subset_sum(i - 1, sum - arr[i]) # @c 27 @p 4
                op2 = subset_sum(i - 1, sum)          # @c 28 @p 4
                dp[i][sum] = op1 or op2               # @c 29 @p 4 @say dp[{i}][{sum}] = {dp[i][sum]}
                return dp[i][sum]                     # @c 30 @p 6
            else:
                dp[i][sum] = subset_sum(i - 1, sum)   # @c 34 @p 5 @say dp[{i}][{sum}] = {dp[i][sum]}
                return dp[i][sum]                     # @c 35 @p 6
    ''',
    execute_py='''

        def execute(params):
            global arr, dp
            values, total = params['arr'], params['sum']
            n = len(params['arr'])
            arr = list(values)                        # @c 45
            dp = [[-1] * (total + 1) for _ in range(n + 1)]   # @c 53
            if subset_sum(n - 1, total):              # @c 57
                out.append('YES')                     # @c 58
            else:
                out.append('NO')                      # @c 61
            return out                                # @c 65
    ''',
)

COINS = entry(
    id='coins-probability', name='Coins (Probability of More Heads)', category=CAT, source='Dynamic Programming/coins.cpp',
    complexity=('O(n²)', 'O(n²)', 'O(n²)', 'O(n²)'),
    default_input={'p': [0.30, 0.60, 0.80]}, bench=lambda n: {'p': [round(0.1 + 0.8 * x / 20, 2) for x in _rand(n | 1, 0, 20)]},
    bench_sizes=[3, 5, 9, 15],
    view=_table('dp', 'i', 'j', extras=[{'expr': 'p', 'label': 'P(heads)'}]),
    desc=['Toss n coins (n odd); coin i shows heads with probability p[i]. What is the probability of more heads than tails?',
          'dp[i][j] = the probability that the first i coins show at least j heads.',
          'dp[i][j] = dp[i-1][j-1]·p[i] (coin i is heads) + dp[i-1][j]·(1 - p[i]) (tails). dp[i][0] = 1.',
          'The answer is dp[n][n/2 + 1]. O(n²). (AtCoder DP Contest, problem I.)'],
    pseudo='''
        dp[i][0] <- 1 for every i
        for i from 1 to n
            for j from 1 to n/2 + 1
                dp[i][j] <- dp[i-1][j-1]·p[i-1] + dp[i-1][j]·(1 - p[i-1])
        print dp[n][n/2 + 1]
    ''',
    python='''
        def execute(params):
            p = params['p']
            n = len(params['p'])
            least_heads = n // 2 + 1                  # @c 26
            dp = [[0.0] * (least_heads + 1) for _ in range(n + 1)]   # @c 10
            for i in range(n + 1):                    # @c 28 @p 1
                dp[i][0] = 1                          # @c 29 @p 1
            for i in range(1, n + 1):                 # @c 32 @p 2
                for j in range(1, least_heads + 1):   # @c 33 @p 3
                    dp[i][j] = dp[i - 1][j - 1] * p[i - 1] + dp[i - 1][j] * (1 - p[i - 1])   # @c 34 @p 4 @say P(at least {j} heads in {i} coins) = {round(dp[i][j], 4)}
            return dp[n][least_heads]                 # @c 38 @p 5
    ''',
)

SUSHI = entry(
    id='sushi', name='Sushi (Expected Operations)', category=CAT, source='Dynamic Programming/sushi.cpp',
    complexity=('O(n³)', 'O(n³)', 'O(n³)', 'O(n³)'),
    default_input={'a': [1, 1, 1]}, bench=lambda n: {'a': _rand(n, 1, 3)}, bench_sizes=[2, 3, 4, 5],
    view={'type': 'containers', 'items': [
        {'expr': '[x, y, z]', 'kind': 'list', 'label': 'dishes with 1, 2, 3 pieces'},
        {'expr': '@calls', 'kind': 'stack', 'label': 'expected(x, y, z) waiting'},
        {'expr': 'len(dp)', 'kind': 'value', 'label': 'states solved'},
    ]},
    desc=['n dishes, each with 1 to 3 sushi pieces. Each turn a random dish is picked; if it has a piece, one is eaten.',
          'Only the counts matter: x dishes with 1 piece, y with 2, z with 3.',
          'E(x, y, z) = (n + x·E(x-1, y, z) + y·E(x+1, y-1, z) + z·E(x, y+1, z-1)) / (x + y + z), with E(0, 0, 0) = 0.',
          'Each state is memoized: O(n³). (AtCoder DP Contest, problem J.)'],
    pseudo='''
        E(x, y, z)
            if any count < 0 or all are 0: return 0
            if E(x, y, z) is stored: return it
            ret <- n + x·E(x-1, y, z) + y·E(x+1, y-1, z) + z·E(x, y+1, z-1)
            store and return ret / (x + y + z)
    ''',
    python='''
        n = 0
        dp = {}


        def memo(x, y, z):
            if x < 0 or y < 0 or z < 0:               # @c 15 @p 2
                return 0                              # @c 16 @p 2
            if x == 0 and y == 0 and z == 0:          # @c 18 @p 2
                return 0                              # @c 19 @p 2
            if dp.get((x, y, z), -1) > 0:             # @c 21 @p 3 @if dp.get((x, y, z), -1) > 0 => E({x}, {y}, {z}) is stored | E({x}, {y}, {z}) is new
                return dp[(x, y, z)]                  # @c 22 @p 3
            ret = n + x * memo(x - 1, y, z) + y * memo(x + 1, y - 1, z) + z * memo(x, y + 1, z - 1)   # @c 25 @p 4
            dp[(x, y, z)] = ret / (x + y + z)         # @c 27 @p 5 @say E({x}, {y}, {z}) = {round(dp[(x, y, z)], 4)}
            return dp[(x, y, z)]                      # @c 27 @p 5


        def execute(params):
            global n
            a = params['a']
            n = len(params['a'])                      # @c 35
            freq = [0, 0, 0]                          # @c 42
            for x in a:                               # @c 43
                freq[x - 1] += 1                      # @c 44
            expected = memo(freq[0], freq[1], freq[2])   # @c 48 @say The expected number of picks is {round(expected, 10)}
            return expected                           # @c 50
    ''',
)

LONGEST_PATH = entry(
    id='longest-path-dag', name='Longest Path in a DAG', category=CAT, source='Dynamic Programming/longest_path.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'n': 4, 'edges': [[1, 2], [1, 3], [3, 2], [2, 4], [3, 4]]},
    bench=lambda n: {'n': n, 'edges': [[i, i + 1] for i in range(1, n)] + [[i, i + 2] for i in range(1, n - 1)]},
    view={'type': 'graph', 'adj': 'adj', 'n': 'n_nodes', 'base': 1, 'directed': True, 'visited': 'visited', 'dist': 'dp',
          'pointers': [['u', 'v']]},
    desc=['In a directed acyclic graph, find the most edges on any path. (AtCoder DP Contest, problem G.)',
          'longestPath(v) = the longest path starting at v = 1 + the longest path of its best successor (0 for a sink).',
          'visited marks nodes whose answer is already in dp, so each node and edge is handled once: O(V + E).',
          'The answer is the best longestPath(v) over all v. The numbers under the nodes are dp.'],
    pseudo='''
        longestPath(v)
            if visited[v]: return dp[v]
            visited[v] <- true; best <- 0
            for each edge v -> u
                best <- max(best, longestPath(u) + 1)
            dp[v] <- best
            return best
        answer <- max over v of longestPath(v)
    ''',
    python='''
        adj = []
        dp = []
        visited = []
        n_nodes = 0


        def longest_path(v):
            if visited[v]:                            # @c 15 @p 2 @if visited[v] => Node {v} is done: {dp[v]} | Explore node {v}
                return dp[v]                          # @c 16 @p 2
            visited[v] = True                         # @c 19 @p 3
            best = 0                                  # @c 20 @p 3
            for u in adj[v]:                          # @c 22 @p 4 @say Edge {v} -> {u}
                best = max(best, longest_path(u) + 1) # @c 23 @p 5 @say Through {u}: {best} so far
            dp[v] = best                              # @c 25 @p 6 @say The longest path from {v} has {best} edges
            return dp[v]                              # @c 27 @p 7


        def execute(params):
            global adj, dp, visited, n_nodes
            n_nodes = params['n']
            edges = params['edges']
            adj = [[] for _ in range(n_nodes + 1)]    # @c 36
            dp = [0] * (n_nodes + 1)                  # @c 36
            visited = [False] * (n_nodes + 1)         # @c 36
            for x, y in edges:                        # @c 38
                adj[x].append(y)                      # @c 41
            ans = 0                                   # @c 44 @p 8
            for i in range(1, n_nodes + 1):           # @c 45 @p 8
                ans = max(ans, longest_path(i))       # @c 46 @p 8 @say Best so far: {ans}
            return ans                                # @c 49
    ''',
)

SCS = entry(
    id='shortest-common-supersequence', name='Shortest Common Supersequence', category=CAT,
    source='Dynamic Programming/shortest_common_super_sequence.cpp',
    complexity=('O(m·n)', 'O(m·n)', 'O(m·n)', 'O(m·n)'),
    default_input={'X': 'AGGTAB', 'Y': 'GXTXAYB'},
    bench=lambda n: {'X': ''.join('ACGT'[x % 4] for x in _rand(n, 0, 3)), 'Y': ''.join('ACGT'[x % 4] for x in _rand(n + 1, 0, 3))},
    view=_table('dp', 'i', 'j', extras=[{'expr': 'scs', 'label': 'built (reversed)', 'kind': 'value'}]),
    desc=['The shortest string that contains both X and Y as subsequences.',
          'Fill the LCS table: dp[i][j] = LCS length of X[0..i) and Y[0..j).',
          'Walk back from dp[m][n]: a shared character is written once; otherwise write the character from the side the LCS came from.',
          'Add what is left of either string and reverse. Its length is m + n - LCS. O(m·n).'],
    pseudo='''
        fill dp: dp[i][j] <- dp[i-1][j-1] + 1 if X[i-1] = Y[j-1], else max(dp[i-1][j], dp[i][j-1])
        i <- m; j <- n
        while i > 0 and j > 0
            if X[i-1] = Y[j-1]: add it; i--, j--
            else if dp[i-1][j] >= dp[i][j-1]: add X[i-1]; i--
            else: add Y[j-1]; j--
        add the rest of X, then of Y
        reverse
    ''',
    python='''
        def shortest_common_supersequence(X, Y):
            m = len(X); n = len(Y)                    # @c 9
            dp = [[0] * (n + 1) for _ in range(m + 1)]   # @c 10 @p 1
            for i in range(1, m + 1):                 # @c 12 @p 1
                for j in range(1, n + 1):             # @c 13 @p 1
                    dp[i][j] = dp[i - 1][j - 1] + 1 if X[i - 1] == Y[j - 1] else max(dp[i - 1][j], dp[i][j - 1])   # @c 14 @p 1
            scs = ''                                  # @c 18 @p 2
            i = m; j = n                              # @c 19 @p 2
            while i > 0 and j > 0:                    # @c 20 @p 3
                if X[i - 1] == Y[j - 1]:              # @c 21 @p 4 @if X[i - 1] == Y[j - 1] => Both have '{X[i - 1]}': write it once | X has '{X[i - 1]}', Y has '{Y[j - 1]}'
                    scs += X[i - 1]                   # @c 22 @p 4
                    i -= 1                            # @c 23 @p 4
                    j -= 1                            # @c 24 @p 4
                elif dp[i - 1][j] >= dp[i][j - 1]:    # @c 26 @p 5
                    scs += X[i - 1]                   # @c 27 @p 5 @say Write '{scs[-1]}' from X
                    i -= 1                            # @c 28 @p 5
                else:
                    scs += Y[j - 1]                   # @c 31 @p 6 @say Write '{scs[-1]}' from Y
                    j -= 1                            # @c 32 @p 6
            while i > 0:                              # @c 36 @p 7
                scs += X[i - 1]; i -= 1               # @c 37 @p 7
            while j > 0:                              # @c 40 @p 7
                scs += Y[j - 1]; j -= 1               # @c 41 @p 7
            scs = scs[::-1]                           # @c 44 @p 8 @say Reversed: {scs}
            return scs                                # @c 45 @p 8


        def execute(params):
            X, Y = params['X'], params['Y']
            scs = shortest_common_supersequence(X, Y) # @c 56 @say {scs} (length {len(scs)})
            return scs                                # @c 60
    ''',
)

REACH_N = entry(
    id='reach-n', name='Make It (Reach N by +3 or ×2)', category=CAT, source='Dynamic Programming/make_it.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'queries': [1, 3, 5, 15, 16]}, bench=lambda n: {'queries': [n, n + 1]},
    view={'type': 'containers', 'items': [{'expr': 'queries', 'kind': 'list', 'label': 'queries'},
                                          {'expr': '@calls', 'kind': 'stack', 'label': 'choice(n) waiting'}],
          'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=['Starting from 1, adding 3 or doubling, can you reach N?',
          'Work backwards: an even N may come from N / 2; an odd N must come from N - 3.',
          'Below 1 is a dead end; reaching exactly 1 is a yes.'],
    pseudo='''
        choice(n)
            if n = 1: return true
            if n < 1: return false
            if n is even: l <- choice(n / 2)
            else: r <- choice(n - 3)
            return l or r
    ''',
    python='''
        dp = []
        out = []


        def choice(n):
            if n == 1:                                # @c 48 @p 2 @if n == 1 => Reached 1: yes | At {n}
                return True                           # @c 49 @p 2
            if n < 1:                                 # @c 51 @p 3 @if n < 1 => Went below 1: no | {n} is still above 1
                return False                          # @c 52 @p 3
            if dp[n] != -1:                           # @c 54
                return dp[n]                          # @c 55
            l = False; r = False                      # @c 57
            if n % 2 == 0:                            # @c 58 @p 4 @if n % 2 == 0 => {n} is even: it could be {n // 2} doubled | {n} is odd: it must be {n - 3} plus 3
                l = choice(n // 2)                    # @c 59 @p 4
            else:
                r = choice(n - 3)                     # @c 62 @p 5
            dp[n] = l or r                            # @c 64 @p 6
            return dp[n]                              # @c 64 @p 6


        def execute(params):
            global dp
            queries = params['queries']
            for n in queries:                         # @c 71 @say Can we reach {n}?
                dp = [-1] * (n + 1)                   # @c 74
                if choice(n):                         # @c 77
                    out.append('YES')                 # @c 78
                else:
                    out.append('NO')                  # @c 81
            return out                                # @c 84
    ''',
)

GRID_COINS = entry(
    id='grid-coins', name='Grid Coins (Coin Counts on Monotone Paths)', category=CAT, source='Dynamic Programming/grid_coins.cpp',
    complexity=('O(n²)', 'O(n²)', 'O(n²)', 'O(n)'),
    default_input={'grid': ['.@@', '..@', '@..']},
    bench=lambda n: {'grid': [''.join('@' if (i * 7 + j * 3) % 4 == 0 else '.' for j in range(max(2, n // 4))) for i in range(max(2, n // 4))]},
    view={'type': 'grid', 'grid': 'cells', 'walls': [], 'pointers': [['cur', ['(i - 1, j - 1)']]],
          'extras': [{'expr': 'curL[1:]', 'label': 'fewest coins (this row)'}, {'expr': 'curU[1:]', 'label': 'most coins (this row)'},
                     {'expr': 'diff', 'label': 'difference array'}]},
    desc=['Moving right or down from the top-left, for each x count the cells you can reach holding exactly x coins (@).',
          'For each cell, L = the fewest coins on any path to it, U = the most. Every count between L and U is possible.',
          'L and U come from the cell above and the cell to the left (min and max), plus this cell\'s coin.',
          'Add 1 to every x in [L, U] with a difference array (diff[L]++, diff[U+1]--); its running sums are the answers. O(n²).'],
    pseudo='''
        for each cell (i, j) in row order
            coin <- 1 if it holds a coin
            L <- min(L above, L left) + coin; U <- max(U above, U left) + coin
            diff[L] += 1; diff[U + 1] -= 1
        print the running sums of diff for x = 0 .. 2n - 2
    ''',
    python='''
        def execute(params):
            cells = params['grid']
            n = len(params['grid'])
            prevL = [0] * (n + 1); prevU = [0] * (n + 1)   # @c 95
            curL = [0] * (n + 1); curU = [0] * (n + 1)     # @c 96
            diff = [0] * (2 * n + 2)                  # @c 100
            for i in range(1, n + 1):                 # @c 102 @p 1 @core
                row = ' ' + cells[i - 1]              # @c 105 @p 1
                for j in range(1, n + 1):             # @c 107 @p 1
                    coin = 1 if row[j] == '@' else 0  # @c 108 @p 2
                    if i == 1 and j == 1:             # @c 111 @p 3
                        L = U = 0                     # @c 112 @p 3
                    elif i == 1:                      # @c 114 @p 3
                        L = curL[j - 1] + coin        # @c 116 @p 3
                        U = curU[j - 1] + coin        # @c 117 @p 3
                    elif j == 1:                      # @c 119 @p 3
                        L = prevL[j] + coin           # @c 121 @p 3
                        U = prevU[j] + coin           # @c 122 @p 3
                    else:
                        L = min(prevL[j], curL[j - 1]) + coin   # @c 125 @p 3
                        U = max(prevU[j], curU[j - 1]) + coin   # @c 126 @p 3
                    curL[j] = L                       # @c 129 @p 3
                    curU[j] = U                       # @c 130 @p 3 @say Cell ({i}, {j}) can hold {L} to {U} coins
                    diff[L] += 1                      # @c 132 @p 4
                    diff[U + 1] -= 1                  # @c 133 @p 4
                prevL = list(curL)                    # @c 136
                prevU = list(curU)                    # @c 137
            running = 0                               # @c 140 @p 5
            answer = []                               # @c 140 @p 5
            for x in range(2 * n - 1):                # @c 141 @p 5
                running += diff[x]                    # @c 142 @p 5
                answer.append(running)                # @c 143 @p 5 @say {running} cells with exactly {x} coins
            return answer                             # @c 146
    ''',
)

ALL_LCS = entry(
    id='all-lcs', name='All Longest Common Subsequences', category=CAT, source='Dynamic Programming/lcs_iterative.cpp',
    complexity=('O(m·n)', 'O(m·n + output)', 'exponential output', 'O(m·n)'),
    default_input={'a': 'ABCBDAB', 'b': 'BDCABA'},
    bench=lambda n: {'a': ''.join('AB'[x % 2] for x in _rand(n, 0, 1)), 'b': ''.join('AB'[x % 2] for x in _rand(n + 1, 0, 1))},
    bench_sizes=[3, 4, 5, 6],
    view=_table('dp', 'i', 'j', extras=[{'expr': 'current', 'label': 'current (reversed)', 'kind': 'value'},
                                         {'expr': 'sorted(allLCS)', 'label': 'found so far'}]),
    desc=['Fill the LCS table as usual (lcsTable).',
          'printSequence walks back once and gives one LCS.',
          'printAllLCS walks back every way that keeps the length optimal: on a tie it follows both directions.',
          'Each complete walk is one LCS, collected in a set so repeats count once. The number of LCSs can grow exponentially.'],
    pseudo='''
        lcsTable: dp[i][j] <- dp[i-1][j-1] + 1 if a[i-1] = b[j-1], else max(dp[i-1][j], dp[i][j-1])
        printAllLCS(i, j, current)
            if i = 0 or j = 0: add reverse(current) to the set; return
            if a[i-1] = b[j-1]: printAllLCS(i-1, j-1, current + a[i-1])
            else
                if dp[i-1][j] >= dp[i][j-1]: printAllLCS(i-1, j, current)
                if dp[i][j-1] >= dp[i-1][j]: printAllLCS(i, j-1, current)
    ''',
    python='''
        out = []


        def lcs_table(a, b, dp):
            m = len(a)                                # @c 11 @p 1
            n = len(b)                                # @c 12 @p 1
            dp[:] = [[0] * (n + 1) for _ in range(m + 1)]   # @c 13 @p 1
            for i in range(1, m + 1):                 # @c 15 @p 1
                for j in range(1, n + 1):             # @c 16 @p 1
                    if a[i - 1] == b[j - 1]:          # @c 17 @p 1
                        dp[i][j] = dp[i - 1][j - 1] + 1   # @c 18 @p 1
                    else:
                        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])   # @c 21 @p 1
            return dp[m][n]                           # @c 25 @p 1


        def print_sequence(a, b, dp):  # @core
            i = len(a)                                # @c 30
            j = len(b)                                # @c 31
            lcs = ''                                  # @c 32
            while i > 0 and j > 0:                    # @c 33
                if a[i - 1] == b[j - 1]:              # @c 34
                    lcs += a[i - 1]                   # @c 35
                    i -= 1                            # @c 36
                    j -= 1                            # @c 37
                elif dp[i - 1][j] >= dp[i][j - 1]:    # @c 39
                    i -= 1                            # @c 40
                else:
                    j -= 1                            # @c 43
            return lcs[::-1]                          # @c 46


        def print_all_lcs(a, b, i, j, dp, current, allLCS):  # @core
            if i == 0 or j == 0:                      # @c 51 @p 3 @if i == 0 or j == 0 => A complete LCS: {current[::-1]} | At ({i}, {j})
                allLCS.add(current[::-1])             # @c 54 @p 3
                return                                # @c 55 @p 3
            if a[i - 1] == b[j - 1]:                  # @c 57 @p 4 @if a[i - 1] == b[j - 1] => Both have '{a[i - 1]}': take it | '{a[i - 1]}' and '{b[j - 1]}' differ
                print_all_lcs(a, b, i - 1, j - 1, dp, current + a[i - 1], allLCS)   # @c 58 @p 4
            else:
                if dp[i - 1][j] >= dp[i][j - 1]:      # @c 61 @p 6
                    print_all_lcs(a, b, i - 1, j, dp, current, allLCS)   # @c 62 @p 6
                if dp[i][j - 1] >= dp[i - 1][j]:      # @c 64 @p 7
                    print_all_lcs(a, b, i, j - 1, dp, current, allLCS)   # @c 65 @p 7


        def execute(params):
            a, b = params['a'], params['b']
            dp = []                                   # @c 75
            allLCS = set()                            # @c 76
            m = len(a)                                # @c 78
            n = len(b)                                # @c 79
            out.append(lcs_table(a, b, dp))           # @c 81 @say The LCS has length {out[-1]}
            out.append(print_sequence(a, b, dp))      # @c 82 @say One LCS: {out[-1]}
            print_all_lcs(a, b, m, n, dp, '', allLCS) # @c 83
            out.extend(sorted(allLCS))                # @c 85 @say All of them: {sorted(allLCS)}
            return out                                # @c 89
    ''',
)

ALL_LIS = entry(
    id='all-lis', name='All Longest Increasing Subsequences (DNA)', category=CAT, source='Dynamic Programming/lis_print_all.cpp',
    complexity=('O(n²)', 'O(n² + output)', 'exponential output', 'O(n²)'),
    default_input={'dna': 'GATTACAGCT'},
    bench=lambda n: {'dna': ''.join('ACGT'[x % 4] for x in _rand(n, 0, 3))}, bench_sizes=[4, 6, 8, 10],
    view={'type': 'containers', 'items': [
        {'expr': 'dna', 'kind': 'list', 'label': 'dna', 'at': 'i'},
        {'expr': 'val', 'kind': 'list', 'label': 'rank (A<C<G<T)'},
        {'expr': 'dp', 'kind': 'list', 'label': 'dp (LIS ending here)'},
        {'expr': 'path', 'kind': 'stack', 'label': 'path (indices)'},
        {'expr': 'sorted(allLIS)', 'kind': 'list', 'label': 'found'},
    ]},
    desc=['Map A, C, G, T to 1, 2, 3, 4; "increasing" means strictly increasing in that order.',
          'dp[i] = the length of the longest increasing subsequence ending at i: 1 + the best dp[j] before it with a smaller base. O(n²).',
          'Record, for every i, the predecessors j that achieve dp[i] - 1.',
          'From every position with the maximum length, follow predecessors back in every possible way: each path is one LIS (a set removes repeats).'],
    pseudo='''
        dp[i] <- 1 + max dp[j] over j < i with val[j] < val[i]
        predecessors[i] <- every j < i with val[j] < val[i] and dp[j] = dp[i] - 1
        for each i with dp[i] = maxLen: collect(i)
        collect(i)
            path.push(i)
            if i has no predecessors: record the path reversed as one LIS
            else for each predecessor p: collect(p)
            path.pop()
    ''',
    python='''
        out = []


        def map_base(c):
            if c == 'A':                              # @c 11
                return 1                              # @c 11
            if c == 'C':                              # @c 12
                return 2                              # @c 12
            if c == 'G':                              # @c 13
                return 3                              # @c 13
            if c == 'T':                              # @c 14
                return 4                              # @c 14
            return 0                                  # @c 16


        def collect_all_lis(i, predecessors, dna, path, allLIS):
            path.append(i)                            # @c 20 @p 5
            if not predecessors[i]:                   # @c 21 @p 6
                seq = ''                              # @c 22 @p 6
                for k in range(len(path) - 1, -1, -1):   # @c 23 @p 6
                    seq += dna[path[k]]               # @c 24 @p 6
                allLIS.add(seq)                       # @c 26 @p 6 @say Found {seq}
            else:
                for p in predecessors[i]:             # @c 29 @p 7
                    collect_all_lis(p, predecessors, dna, path, allLIS)   # @c 30 @p 7
            path.pop()                                # @c 33 @p 8


        def execute(params):
            dna = params['dna']
            n = len(params['dna'])                    # @c 41
            val = [0] * n                             # @c 43
            for i in range(n):                        # @c 44
                val[i] = map_base(dna[i])             # @c 45
            dp = [1] * n                              # @c 48 @p 1
            for i in range(1, n):                     # @c 49 @p 1
                for j in range(i):                    # @c 50 @p 1
                    if val[j] < val[i] and dp[j] + 1 > dp[i]:   # @c 51 @p 1
                        dp[i] = dp[j] + 1             # @c 52 @p 1 @say dp[{i}] = {dp[i]}: {dna[j]} before {dna[i]}
            max_len = max(dp)                         # @c 57 @p 1 @say The longest has length {max_len}
            predecessors = [[] for _ in range(n)]     # @c 59 @p 2
            for i in range(n):                        # @c 60 @p 2
                if dp[i] == 1:                        # @c 61 @p 2
                    continue                          # @c 62 @p 2
                for j in range(i):                    # @c 64 @p 2
                    if val[j] < val[i] and dp[j] == dp[i] - 1:   # @c 65 @p 2
                        predecessors[i].append(j)     # @c 66 @p 2
            allLIS = set()                            # @c 71 @p 3
            path = []                                 # @c 72 @p 3
            for i in range(n):                        # @c 73 @p 3
                if dp[i] == max_len:                  # @c 74 @p 3
                    collect_all_lis(i, predecessors, dna, path, allLIS)   # @c 75 @p 3
            out.append(max_len)                       # @c 79
            out.extend(sorted(allLIS))                # @c 82
            return out                                # @c 86
    ''',
)

ENTRIES = [FIB_BOTTOM_UP, FIB_TOP_DOWN, CLIMBING_STAIRS, FROG_1, FROG_2, VACATION, GRID_PATHS, KNAPSACK_RECURSIVE,
           KNAPSACK_MEMO, KNAPSACK_2, COUNT_SUBSET_SUM, EQUAL_SUM, SUBSET_SUM_MEMO, COINS, SUSHI, LONGEST_PATH, SCS,
           REACH_N, GRID_COINS, ALL_LCS, ALL_LIS]
