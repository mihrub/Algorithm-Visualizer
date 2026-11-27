"""Backtracking/ and Greedy/ programs not covered by the original catalog."""
import random

from . import entry

BACK = 'Backtracking'
GREEDY = 'Greedy Algorithms'


BACKTRACK_ARRAY = entry(
    id='backtracking-on-array', name='Backtracking on an Array (Set, Recurse, Undo)', category=BACK,
    source='Backtracking/Backtracking_On_Array.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'n': 4}, bench=lambda n: {'n': n}, bench_sizes=[4, 8, 16, 32],
    view={'type': '1d_array', 'expr': 'arr', 'pointers': [['i', 'i']],
          'extras': [{'expr': '@calls', 'label': 'calls waiting'}, {'expr': 'out', 'label': 'printed'}]},
    desc=['The pattern every backtracking algorithm follows: make a choice, recurse, then undo the choice on the way back.',
          'Going down, arr[i] = i + 1; at the bottom (i = n) the array is printed: 1 2 … n.',
          'Coming back up, each call changes its own slot (arr[i] -= 2), so main prints the array after every undo.',
          'One call per index: O(n).'],
    pseudo='''
        assign(arr, n, i)
            if i = n: print arr; return
            arr[i] <- i + 1           (choose)
            assign(arr, n, i + 1)     (explore)
            arr[i] <- arr[i] - 2      (undo)
    ''',
    python='''
        out = []


        def print_arr(arr, n):
            out.append(' '.join(str(arr[i]) for i in range(n)))   # @c 10


        def assign(arr, n, i):
            if i == n:                                # @c 16 @p 2 @if i == n => Every slot is set: print it | Set slot {i}
                print_arr(arr, n)                     # @c 17 @p 2
                return                                # @c 18 @p 2
            arr[i] = i + 1                            # @c 20 @p 3 @say Choose: arr[{i}] = {arr[i]}
            assign(arr, n, i + 1)                     # @c 21 @p 4
            arr[i] -= 2                               # @c 22 @p 5 @say Undo on the way back: arr[{i}] = {arr[i]}


        def execute(params):
            n = params['n']
            arr = [0] * n                             # @c 30
            assign(arr, n, 0)                         # @c 32
            print_arr(arr, n)                         # @c 33
            return out                                # @c 35
    ''',
)

KNIGHT_TOUR = entry(
    id='knights-tour', name="Validate a Knight's Tour", category=BACK, source='Backtracking/Knight_Tour.cpp',
    complexity=('O(1)', 'O(8ⁿ²)', 'O(8ⁿ²)', 'O(n²)'),
    default_input={'grid': [[0, 3, 6], [5, 8, 1], [2, 7, 4]]},
    bench=lambda n: {'grid': [[(i * 3 + j * 5) % 9 for j in range(3)] for i in range(3)]}, bench_sizes=[1, 2, 3, 4],
    view={'type': 'grid', 'grid': 'grid', 'nums': 'grid', 'walls': [], 'pointers': [['cur', ['(r, c)']]],
          'extras': [{'expr': 'expected_value', 'label': 'looking for', 'kind': 'value'}, {'expr': '@calls', 'label': 'calls waiting'}]},
    desc=['The board is numbered with the order a knight visited its squares, 0 to n² - 1. Is that a real knight\'s tour?',
          'Start at the 0 square. From each square, try all eight knight moves and look for the next number.',
          'A move off the board, or onto the wrong number, fails; reaching n² - 1 succeeds.',
          'It is a tour if any chain of moves succeeds. (A 3 × 3 board has no tour: the centre cannot be reached, as here.)',
          'If the 0 is not in the corner, the first check fails at once: O(1).'],
    pseudo='''
        isValid(r, c, expected)
            if (r, c) is off the board or grid[r][c] != expected: return false
            if expected = n² - 1: return true
            try the 8 knight moves from (r, c) with expected + 1
            return true if any of them does
    ''',
    python='''
        def is_valid(grid, r, c, n, expected_value):
            if r < 0 or c < 0 or r >= n or c >= n or grid[r][c] != expected_value:   # @c 10 @p 2 @if r < 0 or c < 0 or r >= n or c >= n or grid[r][c] != expected_value => ({r}, {c}) is not square {expected_value} | ({r}, {c}) holds {expected_value}
                return False                          # @c 11 @p 2
            if expected_value == n * n - 1:           # @c 14 @p 3 @if expected_value == n * n - 1 => The last square: a tour | Look for {expected_value + 1}
                return True                           # @c 15 @p 3
            ans1 = is_valid(grid, r - 2, c + 1, n, expected_value + 1)   # @c 18 @p 4
            ans2 = is_valid(grid, r - 1, c + 2, n, expected_value + 1)   # @c 19 @p 4
            ans3 = is_valid(grid, r + 1, c + 2, n, expected_value + 1)   # @c 20 @p 4
            ans4 = is_valid(grid, r + 2, c + 1, n, expected_value + 1)   # @c 21 @p 4
            ans5 = is_valid(grid, r + 2, c - 1, n, expected_value + 1)   # @c 22 @p 4
            ans6 = is_valid(grid, r + 1, c - 2, n, expected_value + 1)   # @c 23 @p 4
            ans7 = is_valid(grid, r - 1, c - 2, n, expected_value + 1)   # @c 24 @p 4
            ans8 = is_valid(grid, r - 2, c - 1, n, expected_value + 1)   # @c 25 @p 4
            return ans1 or ans2 or ans3 or ans4 or ans5 or ans6 or ans7 or ans8   # @c 27 @p 5


        def execute(params):
            grid = params['grid']
            ans = is_valid(grid, 0, 0, len(grid), 0)  # @c 37 @say {'Knight Tour Possible' if ans else 'Knight Tour Not Possible'}
            return 'Knight Tour Possible' if ans else 'Knight Tour Not Possible'   # @c 39
    ''',
)

GRAPH_COLORING_MIN = entry(
    id='graph-coloring-optimization', name='Graph Coloring: Fewest Colors (Branch and Bound)', category=BACK,
    source='Backtracking/graph_coloring_optimization.cpp',
    complexity=('O(V²)', 'O(V^V)', 'O(V^V)', 'O(V)'),
    default_input={'V': 4, 'edges': [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]]},
    bench=lambda n: {'V': n, 'edges': [[i, (i + 1) % n] for i in range(n)]}, bench_sizes=[3, 4, 5, 6],
    view={'type': 'graph', 'adj': 'adj', 'matrix': True, 'n': 'V', 'colors': 'color', 'pointers': [['u', 'v']],
          'extras': [{'expr': 'best', 'label': 'best so far (colours)', 'kind': 'value'}, {'expr': 'bestColor', 'label': 'best colouring'}]},
    desc=['Find the chromatic number: the fewest colours so that no edge joins two nodes of the same colour.',
          'Colour the nodes in order. Node v may take any colour already used or one new colour (used + 1), if no neighbour has it.',
          'When every node is coloured, a solution with "used" colours is found: keep it if it beats the best.',
          'Prune: a partial colouring that already uses as many colours as the best is abandoned.',
          'Exponential in the worst case (up to V choices for each of V nodes); a graph with no edges takes one path, O(V²).'],
    pseudo='''
        solve(v, used)
            if used >= best: return              (cannot beat the best)
            if v = V: best <- used; save the colouring; return
            for c from 1 to used + 1
                if no neighbour of v has colour c
                    color[v] <- c
                    solve(v + 1, max(used, c))
                    color[v] <- 0                (undo)
    ''',
    python='''
        V = 0
        best = 0
        adj = []
        color = []
        bestColor = []


        def is_safe(v, c):
            for u in range(V):                        # @c 9 @p 5
                if adj[v][u] and color[u] == c:       # @c 10 @p 5
                    return False                      # @c 10 @p 5
            return True                               # @c 11 @p 5


        def solve(v, used):
            global best, bestColor
            if used >= best:                          # @c 16 @p 2 @if used >= best => {used} colours already, no better than {best}: prune | {used} colours so far
                return                                # @c 16 @p 2
            if v == V:                                # @c 17 @p 3 @if v == V => Every node is coloured with {used} colours | Colour node {v}
                best = used                           # @c 18 @p 3 @say A new best: {best} colours
                bestColor = list(color)               # @c 19 @p 3
                return                                # @c 20 @p 3
            for c in range(1, used + 2):              # @c 22 @p 4
                if is_safe(v, c):                     # @c 23 @p 5 @if is_safe(v, c) => Colour {c} is free for node {v} | A neighbour of {v} already has colour {c}
                    color[v] = c                      # @c 24 @p 6 @say Node {v} gets colour {c}
                    solve(v + 1, max(used, c))        # @c 25 @p 7
                    color[v] = 0                      # @c 26 @p 8 @say Undo node {v}


        def execute(params):
            global V, best, adj, color
            V, edges = params['V'], params['edges']
            adj = [[0] * V for _ in range(V)]         # @c 36
            color = [0] * V                           # @c 37
            for u, v in edges:                        # @c 40
                adj[u][v] = adj[v][u] = 1             # @c 43
            best = V + 1                              # @c 46 @p 1
            solve(0, 0)                               # @c 47 @p 1
            return [best, list(bestColor)]            # @c 49
    ''',
)

OPTIMAL_MERGE = entry(
    id='optimal-merge-pattern', name='Optimal Merge Pattern', category=GREEDY, source='Greedy/optimal_merge_pattern.cpp',
    complexity=('O(n log n)', 'O(n log n)', 'O(n log n)', 'O(n)'),
    default_input={'files': [20, 30, 10, 5, 30]},
    bench=lambda n: {'files': [random.Random(n).randint(1, 50) for _ in range(n)]},
    view={'type': 'containers', 'items': [
        {'expr': 'sorted(pq)', 'kind': 'list', 'label': 'files waiting (min-heap)'},
        {'expr': 'cost', 'kind': 'value', 'label': 'total cost'},
    ]},
    desc=['Merging two files of sizes a and b costs a + b. Merge all files into one as cheaply as possible.',
          'Greedy: always merge the two smallest, then put the merged file back.',
          'Small files get merged early and their sizes are re-counted the most times, which is what keeps the total low (the same idea as Huffman coding).',
          'A min-heap gives the two smallest in O(log n): O(n log n) overall. (The files are listed smallest first; the heap itself keeps only the smallest on top.)'],
    pseudo='''
        push every file size into a min-heap
        cost <- 0
        while more than one file is left
            a <- pop the smallest; b <- pop the smallest
            cost <- cost + a + b
            push a + b
        print cost
    ''',
    python='''
        import heapq


        def execute(params):
            files = params['files']
            n = len(params['files'])                  # @c 7
            pq = []                                   # @c 9 @p 1
            for i in range(n):                        # @c 11 @p 1
                heapq.heappush(pq, files[i])          # @c 14 @p 1
            cost = 0                                  # @c 17 @p 2
            while len(pq) > 1:                        # @c 19 @p 3
                a = pq[0]                             # @c 20 @p 4
                heapq.heappop(pq)                     # @c 21 @p 4
                b = pq[0]                             # @c 23 @p 4
                heapq.heappop(pq)                     # @c 24 @p 4 @say Merge the two smallest, {a} and {b}
                s = a + b                             # @c 26 @p 5
                cost += s                             # @c 27 @p 5 @say That costs {s}; total {cost}
                heapq.heappush(pq, s)                 # @c 29 @p 6 @say Put the merged file ({s}) back
            return cost                               # @c 32 @p 7
    ''',
)

ENTRIES = [BACKTRACK_ARRAY, KNIGHT_TOUR, GRAPH_COLORING_MIN, OPTIMAL_MERGE]
