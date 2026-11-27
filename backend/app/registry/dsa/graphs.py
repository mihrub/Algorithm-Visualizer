"""Graph programs from Graph/ and Disjoint Set Union/ not covered by the
original catalog: grid searches, cycle detection, components, representations."""
from . import entry

CAT = 'Graphs'


def _grid_bench(n):
    side = max(2, int(n ** 0.5))
    return {'n': side, 'm': side, 'grid': ['.' * side] * side, 'si': 0, 'sj': 0}


GRID_BFS = entry(
    id='grid-bfs',
    name='BFS on a 2D Grid',
    category=CAT,
    source='Graph/bfs_on_2D_grid.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'n': 3, 'm': 4, 'grid': ['....', '....', '....'], 'si': 1, 'sj': 1},
    bench=_grid_bench,
    bench_sizes=[9, 16, 36, 64],
    view={'type': 'grid', 'grid': 'grid', 'visited': 'visited', 'walls': [],
          'pointers': [['cur', ['(par_i, par_j)']]],
          'extras': [{'expr': 'qp', 'label': 'queue'}, {'expr': 'out', 'label': 'visit order'}]},
    desc=[
        'Push the start cell into a queue and mark it visited.',
        'Take the cell at the front of the queue and print it.',
        'Look at its four neighbours: right, left, up, down.',
        'A neighbour inside the grid that is not visited yet is pushed and marked.',
        'Repeat until the queue is empty. Cells come out in order of their distance from the start.',
        'This program only checks the grid bounds, so every cell is reachable.',
    ],
    pseudo='''
        bfs(si, sj)
            push (si, sj); visited[si][sj] <- true
            while the queue is not empty
                (pi, pj) <- pop the front; print it
                for each direction (di, dj)
                    ci <- pi + di; cj <- pj + dj
                    if (ci, cj) is inside the grid and not visited
                        push (ci, cj); visited[ci][cj] <- true
    ''',
    python='''
        from collections import deque

        n, m = 0, 0
        grid = []
        visited = []
        out = []
        vp = [(0, 1), (0, -1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 16 @p 7
                return False                          # @c 17 @p 7
            else:
                return True                           # @c 20 @p 7


        def breadth_first_search(si, sj):
            qp = deque()                              # @c 25 @p 2
            qp.append((si, sj))                       # @c 26 @p 2 @say Start at ({si}, {sj})
            visited[si][sj] = True                    # @c 27 @p 2 @say Mark ({si}, {sj}) visited
            while qp:                                 # @c 28 @p 3 @if qp => {len(qp)} cells waiting in the queue | The queue is empty: BFS is done
                p = qp[0]                             # @c 29 @p 4 @say The front of the queue is {p}
                par_i = p[0]                          # @c 30 @p 4
                par_j = p[1]                          # @c 31 @p 4
                qp.popleft()                          # @c 32 @p 4 @say Pop ({par_i}, {par_j})
                out.append((par_i, par_j))            # @c 34 @p 4 @say Print ({par_i}, {par_j})
                for i in range(4):                    # @c 36 @p 5
                    ci = par_i + vp[i][0]             # @c 37 @p 6
                    cj = par_j + vp[i][1]             # @c 38 @p 6 @say Neighbour ({ci}, {cj})
                    if valid(ci, cj) and not visited[ci][cj]:   # @c 39 @p 7 @if valid(ci, cj) and not visited[ci][cj] => ({ci}, {cj}) is new: queue it | ({ci}, {cj}) is outside the grid or already visited
                        qp.append((ci, cj))           # @c 40 @p 8 @say Push ({ci}, {cj})
                        visited[ci][cj] = True        # @c 41 @p 8 @say Mark ({ci}, {cj}) visited


        def execute(params):
            global n, m, grid, visited
            n, m = params['n'], params['m']
            grid = [list(row) for row in params['grid']]
            si, sj = params['si'], params['sj']
            visited = [[False] * m for _ in range(n)]  # @c 57
            breadth_first_search(si, sj)               # @c 61
            return out                                 # @c 63
    ''',
)

# ─── Shared input helpers ───────────────────────────────────────────────────

import random as _random  # noqa: E402

SAMPLE_EDGES = [[0, 1], [0, 2], [3, 0], [1, 3], [3, 4]]


def _graph_bench(n):
    rnd = _random.Random(n)
    edges = [[i, i + 1] for i in range(n - 1)] + [[rnd.randrange(n), rnd.randrange(n)] for _ in range(n // 2)]
    return {'node': n, 'edges': [e for e in edges if e[0] != e[1]]}


def _grid_rows_bench(n):
    side = max(3, int(n ** 0.5))
    return [''.join('#' if (i * 3 + j * 5) % 7 == 0 and (i, j) != (0, 0) else '.' for j in range(side)) for i in range(side)]


_GRAPH_VIEW = lambda **kw: {'type': 'graph', 'adj': 'adjacency_list', 'n': 'node', 'visited': 'visited', **kw}  # noqa: E731


def _undirected_build():
    return '''
            for i in range(edge):                     # @c "for(int i = 0; i<edge; i++){"
                a, b = edges[i]                       # @c "cin >> a >> b;"
                adjacency_list[a].append(b)           # @c "adjacency_list[a].push_back(b);"
                adjacency_list[b].append(a)           # @c "adjacency_list[b].push_back(a);"
'''


# ─── Representations ────────────────────────────────────────────────────────

ADJ_MATRIX = entry(
    id='adjacency-matrix', name='Graph as an Adjacency Matrix', category=CAT,
    source='Graph/adjacency_matrix_of_undirected_graph.cpp',
    complexity=('O(V² + E)', 'O(V² + E)', 'O(V² + E)', 'O(V²)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES}, bench=_graph_bench,
    view={'type': '2d_matrix', 'expr': 'adjacency_matrix', 'pointers': [['row', 'a'], ['col', 'b']]},
    desc=['A V × V table: matrix[a][b] = 1 when there is an edge between a and b.',
          'Undirected, so every edge is written twice: [a][b] and [b][a].',
          'This program also puts 1 on the diagonal (each node "connected" to itself).',
          'Checking an edge is O(1), but the table always takes O(V²) space. (The directed version writes only [a][b].)'],
    pseudo='''
        matrix <- V × V zeros
        matrix[i][i] <- 1 for every node i
        for each edge (a, b)
            matrix[a][b] <- 1; matrix[b][a] <- 1
    ''',
    python='''
        def execute(params):
            node, edge = params['node'], len(params['edges'])
            edges = params['edges']
            adjacency_matrix = [[0] * node for _ in range(node)]   # @c 42 @p 1
            for i in range(node):                     # @c 44 @p 2
                adjacency_matrix[i][i] = 1            # @c 45 @p 2
            for i in range(edge):                     # @c 48 @p 3
                a, b = edges[i]                       # @c 50 @p 3
                adjacency_matrix[a][b] = 1            # @c 51 @p 4 @core @say Edge {a} – {b}: matrix[{a}][{b}] = 1
                adjacency_matrix[b][a] = 1            # @c 52 @p 4 @core @say ...and matrix[{b}][{a}] = 1
            return adjacency_matrix                   # @c 62
    ''',
)

ADJ_LIST = entry(
    id='adjacency-list', name='Graph as an Adjacency List', category=CAT,
    source='Graph/adjacency_list_of_undirected_graph.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V + E)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES}, bench=_graph_bench,
    view={'type': 'graph', 'adj': 'adjacency_list', 'n': 'node', 'pointers': [['u', 'a'], ['v', 'b']], 'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=['Every node keeps a list of its neighbours.',
          'Undirected: each edge goes into both endpoints\' lists.',
          'O(V + E) space, and visiting a node\'s neighbours costs only its degree. (Directed and weighted versions store one direction, or (node, weight) pairs.)'],
    pseudo='''
        adj <- V empty lists
        for each edge (a, b)
            adj[a].append(b); adj[b].append(a)
        print each list
    ''',
    python='''
        out = []


        def execute(params):
            node, edge = params['node'], len(params['edges'])
            edges = params['edges']
            adjacency_list = [[] for _ in range(node)]    # @c 30 @p 1
            for i in range(edge):                     # @c 32 @p 2
                a, b = edges[i]                       # @c 34 @p 2
                adjacency_list[a].append(b)           # @c 35 @p 3 @core @say Edge {a} – {b}: {b} joins {a}'s list
                adjacency_list[b].append(a)           # @c 36 @p 3 @core @say ...and {a} joins {b}'s list
            for i in range(node):                     # @c 39 @p 4
                out.append(f"Index = {i} -> " + ' '.join(map(str, adjacency_list[i])))   # @c 40 @p 4
            return out                                # @c 47
    ''',
)

EDGE_LIST = entry(
    id='edge-list', name='Graph as an Edge List', category=CAT, source='Graph/edge_list.cpp',
    complexity=('O(E)', 'O(E)', 'O(E)', 'O(E)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES}, bench=_graph_bench,
    view={'type': 'graph', 'edge_list': 'edge_list', 'n': 'node', 'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=['Just the list of edges as (a, b) pairs.',
          'The smallest representation (O(E)), and the one Kruskal and Bellman-Ford walk through.',
          'Finding a node\'s neighbours means scanning every edge.'],
    pseudo='''
        for each edge (a, b): edge_list.append((a, b))
        print every pair
    ''',
    python='''
        out = []


        def execute(params):
            node, edge = params['node'], len(params['edges'])
            edges = params['edges']
            edge_list = []                            # @c 30 @p 1
            for i in range(edge):                     # @c 32 @p 1
                a, b = edges[i]                       # @c 34 @p 1
                edge_list.append((a, b))              # @c 35 @p 1 @core @say Edge ({a}, {b})
            for p in edge_list:                       # @c 38 @p 2
                out.append(f'{p[0]} {p[1]}')          # @c 39 @p 2
            return out                                # @c 42
    ''',
)

# ─── Traversal questions ────────────────────────────────────────────────────

COMPONENTS = entry(
    id='connected-components', name='Count Connected Components', category=CAT, source='Graph/number_of_component.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 6, 'edges': [[0, 1], [1, 2], [3, 4]]}, bench=_graph_bench,
    view=_GRAPH_VIEW(pointers=[['u', 'src'], ['v', 'child']], extras=[{'expr': 'count', 'label': 'components', 'kind': 'value'}]),
    desc=['Scan the nodes in order; an unvisited node starts a new component.',
          'A DFS from it marks everything it can reach.',
          'The number of DFS starts is the number of components. Each node and edge is touched once: O(V + E).'],
    pseudo='''
        count <- 0
        for each node i
            if i is not visited
                dfs(i); count <- count + 1
        dfs(u): mark u; dfs every unvisited neighbour
    ''',
    python='''
        adjacency_list = []
        visited = []
        node = 0


        def depth_first_search(src):
            visited[src] = True                       # @c 13 @p 5 @say Visit {src}
            for child in adjacency_list[src]:         # @c 14 @p 5
                if not visited[child]:                # @c 15 @p 5
                    depth_first_search(child)         # @c 16 @p 5


        def execute(params):
            global adjacency_list, visited, node
            node, edge = params['node'], len(params['edges'])
            edges = params['edges']
            adjacency_list = [[] for _ in range(node)]    # @c 9
    ''' + _undirected_build() + '''
            visited = [False] * node                  # @c 34
            count = 0                                 # @c 35 @p 1
            for i in range(node):                     # @c 37 @p 2
                if not visited[i]:                    # @c 38 @p 3 @if not visited[i] => Node {i} is new: a new component | Node {i} is already in a component
                    depth_first_search(i)             # @c 39 @p 4
                    count += 1                        # @c 40 @p 4 @say {count} components so far
            return count                              # @c 44
    ''',
)

CONNECTIVITY = entry(
    id='node-connectivity', name='Are Two Nodes Connected? (BFS)', category=CAT,
    source='Graph/check_if_a_node_is_connected_or_not.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES, 'source': 0, 'destination': 4},
    bench=lambda n: {**_graph_bench(n), 'source': 0, 'destination': n - 1},
    view=_GRAPH_VIEW(pointers=[['u', 'parent'], ['v', 'child']], extras=[{'expr': 'q', 'label': 'queue'}, {'expr': 'out', 'label': 'printed'}]),
    desc=['Breadth-first search from the source marks every node it can reach.',
          'The destination is connected exactly when it ends up visited. O(V + E).'],
    pseudo='''
        push source; visited[source] <- true
        while the queue is not empty
            parent <- pop the queue
            for each child of parent
                if not visited: push child; visited[child] <- true
        print "connected" if visited[destination]
    ''',
    python='''
        from collections import deque

        out = []


        def check_node(source, destination, adjacency_list, node):
            visited = [False] * (node + 1)            # @c 11 @p 1
            q = deque()                               # @c 13 @p 1
            q.append(source)                          # @c 14 @p 1
            visited[source] = True                    # @c 15 @p 1
            while q:                                  # @c 16 @p 2
                parent = q[0]                         # @c 17 @p 3
                q.popleft()                           # @c 18 @p 3 @say Take {parent}
                for child in adjacency_list[parent]:  # @c 19 @p 4
                    if not visited[child]:            # @c 20 @p 5
                        q.append(child)               # @c 21 @p 5 @say Reach {child}
                        visited[child] = True         # @c 22 @p 5
            if visited[destination]:                  # @c 27 @p 6 @if visited[destination] => {destination} was reached | {destination} was never reached
                out.append('Node is connected')       # @c 28 @p 6
            else:
                out.append('Not Connected')           # @c 31 @p 6


        def execute(params):
            node, edge = params['node'], len(params['edges'])
            edges, source, destination = params['edges'], params['source'], params['destination']
            adjacency_list = [[] for _ in range(node)]    # @c 41
    ''' + _undirected_build() + '''
            check_node(source, destination, adjacency_list, node)   # @c 52
            return out                                # @c 55
    ''',
)

BFS_DISTANCE = entry(
    id='single-source-bfs-distance', name='Shortest Distance in an Unweighted Graph (BFS)', category=CAT,
    source='Graph/single_source_shortest_distance.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES, 'source': 2, 'destination': 4},
    bench=lambda n: {**_graph_bench(n), 'source': 0, 'destination': n - 1},
    view=_GRAPH_VIEW(visited='check_node', dist='level', pointers=[['u', 'parent'], ['v', 'child']],
                     extras=[{'expr': 'q', 'label': 'queue'}, {'expr': 'out', 'label': 'printed'}]),
    desc=['BFS reaches nodes in order of distance, so the first time a node is reached is along a shortest path (counting edges).',
          'level[child] = level[parent] + 1 when a child is first reached.',
          'O(V + E).'],
    pseudo='''
        level[*] <- -1; push source; level[source] <- 0
        while the queue is not empty
            parent <- pop the queue
            for each unreached child of parent
                mark it; level[child] <- level[parent] + 1; push child
        print level[destination]
    ''',
    python='''
        from collections import deque

        out = []


        def shortest_distance(source, destination, adjacency_list, node):
            check_node = [False] * (node + 1)         # @c 12 @p 1
            level = [-1] * (node + 1)                 # @c 15 @p 1
            q = deque()                               # @c 18 @p 1
            q.append(source)                          # @c 19 @p 1
            check_node[source] = True                 # @c 20 @p 1
            level[source] = 0                         # @c 21 @p 1
            while q:                                  # @c 23 @p 2
                parent = q[0]                         # @c 24 @p 3
                q.popleft()                           # @c 25 @p 3 @say Take {parent} (distance {level[parent]})
                for child in adjacency_list[parent]:  # @c 26 @p 4
                    if not check_node[child]:         # @c 27 @p 4
                        check_node[child] = True      # @c 28 @p 5
                        level[child] = level[parent] + 1   # @c 29 @p 5 @say {child} is {level[child]} edges away
                        q.append(child)               # @c 29 @p 5
            out.append('Shortest Distance : ' + str(level[destination]))   # @c 34 @p 6


        def execute(params):
            node, edge = params['node'], len(params['edges'])
            edges, source, destination = params['edges'], params['source'], params['destination']
            adjacency_list = [[] for _ in range(node)]    # @c 44
    ''' + _undirected_build() + '''
            shortest_distance(source, destination, adjacency_list, node)   # @c 56
            return out                                # @c 59
    ''',
)

BFS_PATH = entry(
    id='bfs-shortest-path-print', name='Print a Shortest Path (BFS Parents)', category=CAT,
    source='Graph/shortest_path_printing.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES, 'source': 2, 'destination': 4},
    bench=lambda n: {**_graph_bench(n), 'source': 0, 'destination': n - 1},
    view=_GRAPH_VIEW(dist='parent_node', path='path', pointers=[['u', 'parent'], ['v', 'child']],
                     extras=[{'expr': 'q', 'label': 'queue'}, {'expr': 'out', 'label': 'printed'}]),
    desc=['Run BFS from the source and remember, for each node, the node it was first reached from (parent_node).',
          'Walk back from the destination through parent_node to the source, then reverse: a shortest path.',
          'The numbers under the nodes are their parents. O(V + E).'],
    pseudo='''
        BFS from source, recording parent_node[child] <- parent
        node <- destination
        while node != -1: path.append(node); node <- parent_node[node]
        reverse path; print it
    ''',
    python='''
        from collections import deque

        out = []


        def shortest_path_print(source, destination, adjacency_list, node):
            visited = [False] * (node + 1)            # @c 12 @p 1
            level = [-1] * (node + 1)                 # @c 13 @p 1
            parent_node = [-1] * (node + 1)           # @c 14 @p 1
            q = deque()                               # @c 19 @p 1
            q.append(source)                          # @c 20 @p 1
            visited[source] = True                    # @c 21 @p 1
            level[source] = 0                         # @c 21 @p 1
            while q:                                  # @c 23 @p 1
                parent = q[0]                         # @c 24 @p 1
                q.popleft()                           # @c 25 @p 1 @say Take {parent}
                for child in adjacency_list[parent]:  # @c 27 @p 1
                    if not visited[child]:            # @c 28 @p 1
                        level[child] = level[parent] + 1   # @c 29 @p 1
                        visited[child] = True         # @c 30 @p 1
                        parent_node[child] = parent   # @c 31 @p 1 @say {child} is reached from {parent}
                        q.append(child)               # @c 31 @p 1
            for i in range(node + 1):                 # @c 36
                out.append(f'{i} {parent_node[i]}')   # @c 37
            path = []                                 # @c 40 @p 2
            new_node = destination                    # @c 41 @p 2
            while new_node != -1:                     # @c 43 @p 3
                path.append(new_node)                 # @c 44 @p 3 @say Step back to {new_node}
                new_node = parent_node[new_node]      # @c 45 @p 3
            path.reverse()                            # @c 48 @p 4 @say Path: {path}
            out.append(' '.join(map(str, path)))      # @c 50 @p 4


        def execute(params):
            node, edge = params['node'], len(params['edges'])
            edges, source, destination = params['edges'], params['source'], params['destination']
            adjacency_list = [[] for _ in range(node)]    # @c 62
    ''' + _undirected_build() + '''
            shortest_path_print(source, destination, adjacency_list, node)   # @c 74
            return out                                # @c 77
    ''',
)

# ─── Cycle detection ────────────────────────────────────────────────────────

CYCLE_DIRECTED = entry(
    id='cycle-directed-dfs', name='Detect a Cycle in a Directed Graph (DFS)', category=CAT,
    source='Graph/detect_cycle_directed_graph_using_dfs.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 4, 'edges': [[0, 1], [1, 2], [2, 0], [2, 3]]},
    bench=lambda n: {'node': n, 'edges': [[i, i + 1] for i in range(n - 1)] + [[n - 1, 0]]},
    view={'type': 'graph', 'adj': 'adjacency_list', 'n': 'node', 'directed': True, 'visited': 'visited',
          'pointers': [['u', 'source'], ['v', 'child']],
          'extras': [{'expr': '[i for i in range(len(path_visited)) if path_visited[i]]', 'label': 'current DFS path'},
                     {'expr': 'cycle', 'label': 'cycle', 'kind': 'value'}]},
    desc=['DFS keeps two marks: visited (ever seen) and path_visited (on the current DFS path).',
          'Reaching a node that is on the current path closes a loop: a cycle.',
          'A node seen earlier but no longer on the path is just a shared descendant, not a cycle.',
          'When DFS leaves a node it comes off the path. O(V + E). The current path is listed under the graph.'],
    pseudo='''
        dfs(u)
            visited[u] <- true; onPath[u] <- true
            for each edge u -> v
                if visited[v] and onPath[v]: cycle <- true
                if not visited[v]: dfs(v)
            onPath[u] <- false
    ''',
    python='''
        adjacency_list = []
        visited = []
        path_visited = []
        cycle = False
        node = 0


        def depth_first_search(source):
            global cycle
            visited[source] = True                    # @c 15 @p 2
            path_visited[source] = True               # @c 16 @p 2 @say {source} joins the current path
            for child in adjacency_list[source]:      # @c 17 @p 3
                if visited[child] and path_visited[child]:   # @c 18 @p 4 @if visited[child] and path_visited[child] => {child} is on the current path: a cycle | {source} -> {child} closes no loop
                    cycle = True                      # @c 19 @p 4
                if not visited[child]:                # @c 21 @p 5
                    depth_first_search(child)         # @c 22 @p 5
            path_visited[source] = False              # @c 25 @p 6 @say {source} leaves the path


        def execute(params):
            global adjacency_list, visited, path_visited, cycle, node
            node, edges = params['node'], params['edges']
            adjacency_list = [[] for _ in range(node)]    # @c 9
            for a, b in edges:                        # @c 33
                adjacency_list[a].append(b)           # @c 36
            visited = [False] * node                  # @c 39
            path_visited = [False] * node             # @c 40
            cycle = False                             # @c 41
            for i in range(node):                     # @c 43
                if not visited[i]:                    # @c 44
                    depth_first_search(i)             # @c 45
            return 'Cycle Detected' if cycle else 'No Cycle'   # @c 49
    ''',
)

CYCLE_UNDIRECTED_BFS = entry(
    id='cycle-undirected-bfs', name='Detect a Cycle in an Undirected Graph (BFS)', category=CAT,
    source='Graph/detect_cycle_in_undirected_graph_using_bfs.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES}, bench=_graph_bench,
    view=_GRAPH_VIEW(dist='par', pointers=[['u', 'parent'], ['v', 'child']],
                     extras=[{'expr': 'q', 'label': 'queue'}, {'expr': 'cycle', 'label': 'cycle', 'kind': 'value'}]),
    desc=['BFS from every unvisited node, remembering each node\'s parent (par).',
          'Meeting an already visited neighbour that is not the node\'s own parent means two different routes reach it: a cycle.',
          'The edge back to the parent does not count: in an undirected graph every edge is seen from both ends. O(V + E).'],
    pseudo='''
        for each unvisited node s: bfs(s)
        bfs(s)
            push s; visited[s] <- true
            while the queue is not empty
                u <- pop
                for each neighbour v of u
                    if visited[v] and par[u] != v: cycle <- true
                    if not visited[v]: push v; visited[v] <- true; par[v] <- u
    ''',
    python='''
        from collections import deque

        adjacency_list = []
        visited = []
        par = []
        cycle = False
        node = 0


        def breadth_first_search(source):
            global cycle
            q = deque()                               # @c 16 @p 3
            q.append(source)                          # @c 17 @p 3
            visited[source] = True                    # @c 18 @p 3
            while q:                                  # @c 19 @p 4
                parent = q[0]                         # @c 20 @p 5
                q.popleft()                           # @c 21 @p 5 @say Take {parent}
                for child in adjacency_list[parent]:  # @c 22 @p 6
                    if visited[child] and par[parent] != child:   # @c 24 @p 7 @if visited[child] and par[parent] != child => {child} was already reached another way: a cycle | {parent} – {child} closes no loop
                        cycle = True                  # @c 25 @p 7
                    if not visited[child]:            # @c 28 @p 8
                        q.append(child)               # @c 29 @p 8
                        visited[child] = True         # @c 30 @p 8
                        par[child] = parent           # @c 31 @p 8 @say {child}'s parent is {parent}


        def execute(params):
            global adjacency_list, visited, par, cycle, node
            node, edges = params['node'], params['edges']
            adjacency_list = [[] for _ in range(node)]    # @c 10
            for a, b in edges:                        # @c 42
                adjacency_list[a].append(b)           # @c 45
                adjacency_list[b].append(a)           # @c 46
            visited = [False] * node                  # @c 49
            par = [-1] * node                         # @c 50
            cycle = False                             # @c 51
            for i in range(node):                     # @c 53 @p 1
                if not visited[i]:                    # @c 54 @p 1
                    breadth_first_search(i)           # @c 55 @p 1
            return 'Cycle Detected' if cycle else 'No Cycle'   # @c 59
    ''',
)

CYCLE_UNDIRECTED_DFS = entry(
    id='cycle-undirected-dfs', name='Detect a Cycle in an Undirected Graph (DFS)', category=CAT,
    source='Graph/detect_cycle_in_undirected_graph_using_dfs.cpp',
    complexity=('O(V + E)', 'O(V + E)', 'O(V + E)', 'O(V)'),
    default_input={'node': 5, 'edges': SAMPLE_EDGES}, bench=_graph_bench,
    view=_GRAPH_VIEW(dist='parent', pointers=[['u', 'source'], ['v', 'child']],
                     extras=[{'expr': 'cycle', 'label': 'cycle', 'kind': 'value'}, {'expr': 'out', 'label': 'printed'}]),
    desc=['DFS from every unvisited node, recording each node\'s parent.',
          'A visited neighbour other than the parent means a back edge: a cycle.',
          'The program prints every node\'s DFS parent, then the verdict. O(V + E).'],
    pseudo='''
        dfs(u)
            visited[u] <- true
            for each neighbour v of u
                if visited[v] and parent[u] != v: cycle <- true
                if not visited[v]: parent[v] <- u; dfs(v)
    ''',
    python='''
        adjacency_list = []
        visited = []
        parent = []
        cycle = False
        out = []
        node = 0


        def depth_first_search(source):
            global cycle
            visited[source] = True                    # @c 15 @p 2 @say Visit {source}
            for child in adjacency_list[source]:      # @c 16 @p 3
                if visited[child] and parent[source] != child:   # @c 17 @p 4 @if visited[child] and parent[source] != child => {child} is visited and not {source}'s parent: a cycle | {source} – {child} closes no loop
                    cycle = True                      # @c 18 @p 4
                if not visited[child]:                # @c 20 @p 5
                    parent[child] = source            # @c 21 @p 5
                    depth_first_search(child)         # @c 22 @p 5


        def execute(params):
            global adjacency_list, visited, parent, cycle, node
            node, edges = params['node'], params['edges']
            adjacency_list = [[] for _ in range(node)]    # @c 9
            for a, b in edges:                        # @c 32
                adjacency_list[a].append(b)           # @c 35
                adjacency_list[b].append(a)           # @c 36
            visited = [False] * node                  # @c 39
            parent = [-1] * node                      # @c 40
            cycle = False                             # @c 41
            for i in range(node):                     # @c 43
                if not visited[i]:                    # @c 44
                    depth_first_search(i)             # @c 45
            for i in range(node):                     # @c 49
                out.append(f'{i} -> {parent[i]}')     # @c 50
            out.append('Cycle Detected' if cycle else 'No Cycle')   # @c 53
            return out                                # @c 61
    ''',
)

NEGATIVE_CYCLE_FLOYD = entry(
    id='negative-cycle-floyd', name='Detect a Negative Cycle (Floyd-Warshall)', category=CAT,
    source='Graph/detect_negative_weighted_cycle_using_floyd_warshall.cpp',
    complexity=('O(V³)', 'O(V³)', 'O(V³)', 'O(V²)'),
    default_input={'node': 4, 'edges': [[0, 1, 3], [2, 0, -6], [1, 2, 2], [1, 3, 5], [2, 3, 4]]},
    bench=lambda n: {'node': max(2, n // 4), 'edges': [[i, i + 1, 2] for i in range(max(2, n // 4) - 1)]},
    view={'type': '2d_matrix', 'expr': 'adjacency_matrix', 'pointers': [['row', 'i'], ['col', 'j']],
          'extras': [{'expr': 'k', 'label': 'through node k', 'kind': 'value'}]},
    desc=['Run Floyd-Warshall: for every k, i, j, a path i -> k -> j shorter than the best known i -> j replaces it.',
          'The diagonal starts at 0 (a node to itself). If it ever goes negative, some cycle through that node has negative total weight.',
          'With a negative cycle, shortest paths do not exist (go round again to get shorter). O(V³).'],
    pseudo='''
        d[i][i] <- 0; d[a][b] <- weight; everything else infinity
        for k, i, j: d[i][j] <- min(d[i][j], d[i][k] + d[k][j])
        if some d[i][i] < 0: negative cycle
        else print d
    ''',
    python='''
        INF = float('inf')


        def execute(params):
            node, edges = params['node'], params['edges']
            adjacency_matrix = [[0 if i == j else INF for j in range(node)] for i in range(node)]   # @c 35 @p 1
            for a, b, c in edges:                     # @c 46 @p 1
                adjacency_matrix[a][b] = c            # @c 49 @p 1
            for k in range(node):                     # @c 52 @p 2
                for i in range(node):                 # @c 53 @p 2
                    for j in range(node):             # @c 54 @p 2
                        if adjacency_matrix[i][k] != INF and adjacency_matrix[k][j] != INF and (adjacency_matrix[i][k] + adjacency_matrix[k][j] < adjacency_matrix[i][j]):   # @c 55 @p 2
                            adjacency_matrix[i][j] = adjacency_matrix[i][k] + adjacency_matrix[k][j]   # @c 56 @p 2 @say {i} -> {k} -> {j} is shorter: {adjacency_matrix[i][j]}
            cycle = False                             # @c 62 @p 3
            for i in range(node):                     # @c 64 @p 3
                if adjacency_matrix[i][i] < 0:        # @c 65 @p 3 @if adjacency_matrix[i][i] < 0 => d[{i}][{i}] = {adjacency_matrix[i][i]} < 0: a negative cycle | d[{i}][{i}] is not negative
                    cycle = True                      # @c 66 @p 3
                    break                             # @c 67 @p 3
            if cycle:                                 # @c 71 @p 3
                return 'Negative Weighted Cycle Detected'   # @c 72 @p 3
            return [['Infinity' if x == INF else x for x in row] for row in adjacency_matrix]   # @c 75 @p 4
    ''',
)

BELLMAN_CYCLE = entry(
    id='bellman-ford-negative-cycle', name='Detect a Negative Cycle (Bellman-Ford)', category=CAT,
    source='Graph/bellman_ford_detect_cycle.cpp',
    complexity=('O(V·E)', 'O(V·E)', 'O(V·E)', 'O(V)'),
    default_input={'node': 4, 'edges': [[0, 1, 5], [1, 2, 3], [2, 3, 2], [3, 1, -6]]},
    bench=lambda n: {'node': n, 'edges': [[i, i + 1, 3] for i in range(n - 1)]},
    view={'type': 'graph', 'edge_list': 'edge_list', 'edge_fields': ['a', 'b', 'c'], 'n': 'node', 'directed': True, 'dist': 'dis',
          'pointers': [['u', 'a'], ['v', 'b']], 'extras': [{'expr': 'cycle', 'label': 'cycle', 'kind': 'value'}]},
    desc=['Relax every edge V - 1 times: dis[b] = min(dis[b], dis[a] + c). After that every shortest distance is final, if there is no negative cycle.',
          'Relax once more: if anything still improves, a negative cycle is reachable from the source.',
          'Otherwise print the distances. O(V·E).'],
    pseudo='''
        dis[*] <- infinity; dis[0] <- 0
        repeat V - 1 times: for each edge (a, b, c): relax
        for each edge (a, b, c)
            if dis[a] + c < dis[b]: negative cycle; stop
        print dis
    ''',
    python='''
        INT_MAX = 2147483647


        class Edge:
            def __init__(self, a, b, c):
                self.a = a
                self.b = b
                self.c = c


        edge_list = []
        node = 0
        dis = []


        def bellman_ford_cycle():
            for i in range(node - 1):                 # @c 45 @p 2
                for it in edge_list:                  # @c 46 @p 2
                    a = it.a                          # @c 47 @p 2
                    b = it.b                          # @c 48 @p 2
                    c = it.c                          # @c 49 @p 2
                    if dis[a] != INT_MAX and dis[a] + c < dis[b]:   # @c 50 @p 2 @if dis[a] != INT_MAX and dis[a] + c < dis[b] => {a} -> {b} gives {dis[a] + c}, shorter | {a} -> {b} does not improve {b}
                        dis[b] = dis[a] + c           # @c 51 @p 2
            cycle = False                             # @c 56 @p 3
            for it in edge_list:                      # @c 58 @p 3
                a = it.a                              # @c 59 @p 3
                b = it.b                              # @c 60 @p 3
                c = it.c                              # @c 61 @p 3
                if dis[a] != INT_MAX and dis[a] + c < dis[b]:   # @c 62 @p 4 @if dis[a] != INT_MAX and dis[a] + c < dis[b] => {a} -> {b} still improves: a negative cycle | {a} -> {b} is settled
                    cycle = True                      # @c 63 @p 4
                    break                             # @c 64 @p 4
            if cycle:                                 # @c 68 @p 4
                return 'Cycle Detected For negative weighted graph'   # @c 69 @p 4
            return [f'{i} -> {dis[i]}' for i in range(node)]   # @c 73 @p 5


        def execute(params):
            global edge_list, node, dis
            node, edges = params['node'], params['edges']
            edge_list = [Edge(a, b, c) for a, b, c in edges]   # @c 85 @io
            dis = [INT_MAX] * node                    # @c 89 @p 1
            dis[0] = 0                                # @c 92 @p 1
            result = bellman_ford_cycle()             # @c 94
            return result                             # @c 96
    ''',
)

DIJKSTRA_PQ = entry(
    id='dijkstra-priority-queue', name="Dijkstra's Algorithm (Priority Queue)", category=CAT, source='Graph/dijkstra_optimized.cpp',
    complexity=('O((V + E) log V)', 'O((V + E) log V)', 'O((V + E) log V)', 'O(V + E)'),
    default_input={'node': 5, 'edges': [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5], [3, 4, 3]]},
    bench=lambda n: {'node': n, 'edges': [[i, i + 1, (i % 5) + 1] for i in range(n - 1)] + [[0, n - 1, 3 * n]]},
    view={'type': 'graph', 'adj': 'adjacency_list', 'n': 'node', 'dist': 'dis', 'pointers': [['u', 'par_node'], ['v', 'child_node']],
          'extras': [{'expr': 'sorted(pq)', 'label': 'queue (dist, node)'}]},
    desc=['A min-priority queue always hands out the closest unfinished node.',
          'For each neighbour, if going through this node is shorter, update its distance and push it again.',
          'Stale queue entries (pushed before a later improvement) are processed but improve nothing.',
          'With a binary heap: O((V + E) log V). Weights must not be negative.'],
    pseudo='''
        dis[*] <- infinity; dis[source] <- 0; push (0, source)
        while the queue is not empty
            (d, u) <- pop the smallest
            for each edge u -> v with weight w
                if d + w < dis[v]
                    dis[v] <- d + w; push (dis[v], v)
    ''',
    python='''
        import heapq

        INT_MAX = 2147483647
        adjacency_list = []
        dis = []
        node = 0


        def dijkstra(source):
            pq = []                                   # @c 18 @p 1
            heapq.heappush(pq, (0, source))           # @c 19 @p 1
            dis[source] = 0                           # @c 20 @p 1
            while pq:                                 # @c 22 @p 2
                par = pq[0]                           # @c 24 @p 3
                par_node = par[1]                     # @c 25 @p 3
                par_dis = par[0]                      # @c 26 @p 3 @say The closest is {par_node} at {par_dis}
                heapq.heappop(pq)                     # @c 27 @p 3
                for child in adjacency_list[par_node]:   # @c 29 @p 4
                    child_node = child[0]             # @c 31 @p 4
                    child_dis = child[1]              # @c 32 @p 4
                    if par_dis + child_dis < dis[child_node]:   # @c 34 @p 5 @if par_dis + child_dis < dis[child_node] => Through {par_node}, {child_node} costs {par_dis + child_dis}: shorter | {child_node} stays at {dis[child_node]}
                        dis[child_node] = par_dis + child_dis   # @c 35 @p 6
                        heapq.heappush(pq, (dis[child_node], child_node))   # @c 36 @p 6


        def execute(params):
            global adjacency_list, dis, node
            node, edges = params['node'], params['edges']
            adjacency_list = [[] for _ in range(node)]    # @c 9
            for a, b, c in edges:                     # @c 47
                adjacency_list[a].append((b, c))      # @c 50
                adjacency_list[b].append((a, c))      # @c 51
            dis = [INT_MAX] * node                    # @c 55
            dijkstra(0)                               # @c 58
            return list(dis)                          # @c 61
    ''',
)

DSU_CYCLE = entry(
    id='cycle-detection-dsu', name='Detect a Cycle with Union-Find', category=CAT,
    source='Disjoint Set Union/detect_cycle_in_undirected_graph_using_dsu.cpp',
    complexity=('O(E α(V))', 'O(E α(V))', 'O(E log V)', 'O(V)'),
    default_input={'node': 4, 'edges': [[0, 1], [1, 2], [2, 3], [3, 1]]},
    bench=lambda n: {'node': n, 'edges': [[i, i + 1] for i in range(n - 1)] + [[n - 1, 0]]},
    view={'type': 'disjoint_set', 'expr': 'parent', 'pointers': [['i', 'a'], ['j', 'b']],
          'extras': [{'expr': 'cycle', 'label': 'cycle', 'kind': 'value'}]},
    desc=['Every node starts as its own group (parent = -1).',
          'For each edge, find both endpoints\' leaders. The same leader means the endpoints are already connected: this edge closes a cycle.',
          'Otherwise union the two groups (the smaller under the larger). find compresses paths as it goes.',
          'Nearly O(1) per edge.'],
    pseudo='''
        parent[*] <- -1; size[*] <- 1
        for each edge (a, b)
            if find(a) = find(b): cycle <- true
            else union(a, b)
        find(x): follow parents to the root, pointing each node at it on the way back
    ''',
    python='''
        parent = []
        group_size = []


        def find(node):
            if parent[node] == -1:                    # @c 29 @p 5 @if parent[node] == -1 => {node} is a leader | Follow {node} to {parent[node]}
                return node                           # @c 30 @p 5
            leader = find(parent[node])               # @c 32 @p 5
            parent[node] = leader                     # @c 33 @p 5 @say Point {node} straight at {leader}
            return leader                             # @c 34 @p 5


        def dsu_union(node1, node2):
            leader1 = find(node1)                     # @c 38 @p 4
            leader2 = find(node2)                     # @c 39 @p 4
            if group_size[leader1] >= group_size[leader2]:   # @c 40 @p 4
                parent[leader2] = leader1             # @c 41 @p 4 @say {leader2}'s group joins {leader1}
                group_size[leader1] += group_size[leader2]   # @c 42 @p 4
            else:
                parent[leader1] = leader2             # @c 45 @p 4 @say {leader1}'s group joins {leader2}
                group_size[leader2] += group_size[leader1]   # @c 46 @p 4


        def execute(params):
            global parent, group_size
            node, edges = params['node'], params['edges']
            parent = [-1] * node                      # @c 52 @p 1
            group_size = [1] * node                   # @c 53 @p 1
            cycle = False                             # @c 57 @p 1
            for a, b in edges:                        # @c 59 @p 2 @say Edge {a} – {b}
                leader_A = find(a)                    # @c 62 @p 3
                leader_B = find(b)                    # @c 63 @p 3
                if leader_A == leader_B:              # @c 65 @p 3 @if leader_A == leader_B => Both are led by {leader_A}: this edge closes a cycle | Different groups ({leader_A}, {leader_B}): join them
                    cycle = True                      # @c 66 @p 3
                else:
                    dsu_union(a, b)                   # @c 69 @p 4
            return 'Cycle Detected' if cycle else 'No Cycle'   # @c 73
    ''',
)

# ─── Grids ──────────────────────────────────────────────────────────────────


def _grid_view(visited='visited', nums=None, walls=('#',), cur='(si, sj)', extras=None, path=None):
    v = {'type': 'grid', 'grid': 'grid', 'visited': visited, 'walls': list(walls), 'pointers': [['cur', [cur]]]}
    if nums:
        v['nums'] = nums
    if extras:
        v['extras'] = extras
    if path:
        v['path'] = path
    return v


GRID_DISTANCE = entry(
    id='grid-shortest-distance', name='Shortest Distance on a Grid with Walls (BFS)', category=CAT,
    source='Graph/2D_grid_shortest_distance_extended.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'grid': ['..#..', '.#...', '...#.', '#....'], 'si': 0, 'sj': 0, 'di': 3, 'dj': 4},
    bench=lambda n: {'grid': _grid_rows_bench(n), 'si': 0, 'sj': 0, 'di': 0, 'dj': 0},
    view=_grid_view(nums='level', cur='(par_i, par_j)', extras=[{'expr': 'qp', 'label': 'queue'}]),
    desc=['BFS from the start over open cells (.), moving right, left, down and up.',
          'Each newly reached cell gets level = its parent\'s level + 1: the fewest moves from the start.',
          'Walls (#) are never entered. The answer is the destination\'s level, or -1. O(n·m).',
          '(The version without walls, 2D_grid_shortest_distance.cpp, is the same search over every cell.)'],
    pseudo='''
        push (si, sj); visited <- true; level <- 0
        while the queue is not empty
            (pi, pj) <- pop the queue
            for each direction
                (ci, cj) <- neighbour
                if inside, unvisited and open
                    push it; visited <- true; level <- level[pi][pj] + 1
        print level[di][dj]
    ''',
    python='''
        from collections import deque

        n, m = 0, 0
        grid = []
        visited = []
        level = []
        vp = [(0, 1), (0, -1), (1, 0), (-1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 17
                return False                          # @c 18
            else:
                return True                           # @c 21


        def breadth_first_search(si, sj):
            qp = deque()                              # @c 26 @p 1
            qp.append((si, sj))                       # @c 27 @p 1
            visited[si][sj] = True                    # @c 28 @p 1
            level[si][sj] = 0                         # @c 29 @p 1
            while qp:                                 # @c 30 @p 2
                p = qp[0]                             # @c 31 @p 3
                par_i = p[0]                          # @c 32 @p 3
                par_j = p[1]                          # @c 33 @p 3
                qp.popleft()                          # @c 34 @p 3 @say Take ({par_i}, {par_j}), {level[par_i][par_j]} moves away
                for i in range(4):                    # @c 35 @p 4
                    ci = par_i + vp[i][0]             # @c 36 @p 5
                    cj = par_j + vp[i][1]             # @c 37 @p 5
                    if valid(ci, cj) and not visited[ci][cj] and grid[ci][cj] == '.':   # @c 38 @p 6
                        qp.append((ci, cj))           # @c 39 @p 7
                        visited[ci][cj] = True        # @c 40 @p 7
                        level[ci][cj] = level[par_i][par_j] + 1   # @c 41 @p 7 @say ({ci}, {cj}) is {level[ci][cj]} moves away


        def execute(params):
            global n, m, grid, visited, level
            rows = params['grid']
            si, sj, di, dj = params['si'], params['sj'], params['di'], params['dj']
            n, m = len(rows), len(rows[0])            # @c 49
            grid = [list(r) for r in rows]            # @c 53
            visited = [[False] * m for _ in range(n)] # @c 57
            level = [[-1] * m for _ in range(n)]      # @c 58
            breadth_first_search(si, sj)              # @c 63
            return level[di][dj]                      # @c 68 @p 8
    ''',
)

GRID_DFS = entry(
    id='grid-dfs', name='DFS on a 2D Grid', category=CAT, source='Graph/dfs_on_2D_grid.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'n': 3, 'm': 4, 'grid': ['....', '....', '....'], 'si': 1, 'sj': 1},
    bench=_grid_bench, bench_sizes=[9, 16, 25, 36],
    view=_grid_view(walls=(), extras=[{'expr': '@calls', 'label': 'calls waiting'}, {'expr': 'out', 'label': 'visit order'}]),
    desc=['Depth-first search: from each cell, go as far as possible in the first direction (left, right, up, down) before trying the next.',
          'Each cell is printed when first visited and never visited twice.',
          'This program only checks the grid bounds, so every cell is reachable. O(n·m); the recursion can be n·m deep.'],
    pseudo='''
        dfs(si, sj)
            print (si, sj); visited <- true
            for each direction
                (ci, cj) <- neighbour
                if inside and not visited: dfs(ci, cj)
    ''',
    python='''
        n, m = 0, 0
        grid = []
        visited = []
        out = []
        vp = [(0, -1), (0, 1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 15
                return False                          # @c 16
            else:
                return True                           # @c 19


        def depth_first_search(si, sj):
            out.append((si, sj))                      # @c 25 @p 2 @say Visit ({si}, {sj})
            visited[si][sj] = True                    # @c 26 @p 2
            for i in range(4):                        # @c 28 @p 3
                ci = si + vp[i][0]                    # @c 30 @p 4
                cj = sj + vp[i][1]                    # @c 31 @p 4
                if valid(ci, cj) and not visited[ci][cj]:   # @c 33 @p 5
                    depth_first_search(ci, cj)        # @c 34 @p 5


        def execute(params):
            global n, m, grid, visited
            n, m = params['n'], params['m']
            grid = [list(row) for row in params['grid']]
            si, sj = params['si'], params['sj']
            visited = [[False] * m for _ in range(n)] # @c 53
            depth_first_search(si, sj)                # @c 55
            return out                                # @c 57
    ''',
)

KNIGHT_MOVES = entry(
    id='knight-moves', name='Knight Moves (BFS on a Board)', category=CAT, source='Graph/knight_moves.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'tests': [{'n': 5, 'm': 5, 'si': 0, 'sj': 0, 'di': 4, 'dj': 4}]},
    bench=lambda n: {'tests': [{'n': max(3, int(n ** 0.5)), 'm': max(3, int(n ** 0.5)), 'si': 0, 'sj': 0, 'di': 1, 'dj': 2}]},
    view={'type': 'grid', 'grid': "[['.'] * m for _ in range(n)]", 'visited': 'visited', 'nums': 'level', 'walls': [],
          'pointers': [['cur', ['(par_i, par_j)']]], 'extras': [{'expr': 'qp', 'label': 'queue'}, {'expr': 'out', 'label': 'printed'}]},
    desc=['The fewest knight moves between two squares of an n × m board.',
          'BFS over squares: the eight L-shaped moves are the edges.',
          'Each square gets level = moves from the start the first time it is reached. -1 means unreachable. O(n·m) per test.'],
    pseudo='''
        push (si, sj); level <- 0
        while the queue is not empty
            (pi, pj) <- pop
            for each of the 8 knight moves
                if the square is on the board and unvisited
                    mark it; level <- level[pi][pj] + 1; push it
        print level[di][dj]
    ''',
    python='''
        from collections import deque

        n, m = 0, 0
        visited = []
        level = []
        out = []
        vp = [(-2, 1), (-2, -1), (2, 1), (2, -1), (-1, 2), (1, 2), (-1, -2), (1, -2)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 59
                return False                          # @c 60
            else:
                return True                           # @c 63


        def breadth_first_search(si, sj):
            qp = deque()                              # @c 69 @p 1
            qp.append((si, sj))                       # @c 70 @p 1
            visited[si][sj] = True                    # @c 71 @p 1
            level[si][sj] = 0                         # @c 72 @p 1
            while qp:                                 # @c 74 @p 2
                p = qp[0]                             # @c 76 @p 3
                par_i = p[0]                          # @c 77 @p 3
                par_j = p[1]                          # @c 78 @p 3
                qp.popleft()                          # @c 80 @p 3 @say Knight on ({par_i}, {par_j}) after {level[par_i][par_j]} moves
                for i in range(8):                    # @c 82 @p 4
                    ci = par_i + vp[i][0]             # @c 84 @p 4
                    cj = par_j + vp[i][1]             # @c 85 @p 4
                    if valid(ci, cj) and not visited[ci][cj]:   # @c 87 @p 5
                        visited[ci][cj] = True        # @c 88 @p 6
                        qp.append((ci, cj))           # @c 89 @p 6
                        level[ci][cj] = level[par_i][par_j] + 1   # @c 90 @p 6 @say ({ci}, {cj}) in {level[ci][cj]} moves


        def execute(params):
            global n, m, visited, level
            tests = params['tests']
            for t in tests:                           # @c 101
                n, m = t['n'], t['m']                 # @c 103
                si, sj, di, dj = t['si'], t['sj'], t['di'], t['dj']   # @c 106
                visited = [[False] * m for _ in range(n)]   # @c 113
                level = [[-1] * m for _ in range(n)]  # @c 114
                breadth_first_search(si, sj)          # @c 116
                out.append(level[di][dj])             # @c 118 @say {level[di][dj]} moves
            return out                                # @c 120
    ''',
)

MAZE = entry(
    id='maze-path', name='Escape a Maze (BFS Path)', category=CAT, source='Graph/maze.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'grid': ['...D.#', '.##..#', '....#.', '.R#...', '.#.##.']},
    bench=lambda n: {'grid': ['R' + _grid_rows_bench(n)[0][1:]] + _grid_rows_bench(n)[1:-1] + [_grid_rows_bench(n)[-1][:-1] + 'D']},
    view=_grid_view(visited='vis', cur='(par_i, par_j)', extras=[{'expr': 'qp', 'label': 'queue'}], path='path'),
    desc=['BFS from R over open cells (., D) records each cell\'s parent.',
          'If D was reached, follow parents back from D to R; those cells are the shortest route.',
          'Mark the route with X, put R and D back, and print the maze. Directions are tried right, left, up, down. O(n·m).'],
    pseudo='''
        find R and D
        BFS from R over open cells, recording parent_node
        if D was reached
            walk back from D to R through parent_node, collecting the path
        mark every path cell X; print the maze
    ''',
    python='''
        from collections import deque

        n, m = 0, 0
        grid = []
        vis = []
        parent_node = []
        d = [(0, 1), (0, -1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 106
                return False                          # @c 107
            return True                               # @c 108


        def bfs(si, sj):
            qp = deque()                              # @c 113 @p 2
            qp.append((si, sj))                       # @c 114 @p 2
            vis[si][sj] = True                        # @c 115 @p 2
            while qp:                                 # @c 116 @p 2
                p = qp[0]                             # @c 118 @p 2
                par_i = p[0]                          # @c 119 @p 2
                par_j = p[1]                          # @c 120 @p 2
                qp.popleft()                          # @c 122 @p 2 @say Take ({par_i}, {par_j})
                for i in range(4):                    # @c 124 @p 2
                    ci = par_i + d[i][0]              # @c 126 @p 2
                    cj = par_j + d[i][1]              # @c 127 @p 2
                    if valid(ci, cj) and not vis[ci][cj] and (grid[ci][cj] == '.' or grid[ci][cj] == 'D' or grid[ci][cj] == 'R'):   # @c 129 @p 2
                        vis[ci][cj] = True            # @c 130 @p 2
                        qp.append((ci, cj))           # @c 131 @p 2
                        parent_node[ci][cj] = p       # @c 132 @p 2 @say ({ci}, {cj}) is reached from {p}


        def execute(params):
            global n, m, grid, vis, parent_node
            rows = params['grid']
            n, m = len(rows), len(rows[0])            # @c 140
            grid = [list(r) for r in rows]            # @c 144
            s1 = s2 = d1 = d2 = 0
            for i in range(n):                        # @c 148 @p 1
                for j in range(m):                    # @c 149 @p 1
                    if grid[i][j] == 'R':             # @c 150 @p 1
                        s1 = i; s2 = j                # @c 151 @p 1
                    elif grid[i][j] == 'D':           # @c 154 @p 1
                        d1 = i; d2 = j                # @c 155 @p 1
            vis = [[False] * m for _ in range(n)]     # @c 161
            parent_node = [[(-1, -1)] * m for _ in range(n)]   # @c 162
            bfs(s1, s2)                               # @c 164
            path = []                                 # @c 166 @p 4
            new_node = (d1, d2)                       # @c 167 @p 4
            if vis[d1][d2]:                           # @c 170 @p 3 @if vis[d1][d2] => D was reached: trace the route back | D cannot be reached: leave the maze as it is
                while True:                           # @c 171 @p 4
                    if new_node[0] == s1 and new_node[1] == s2:   # @c 172 @p 4
                        break                         # @c 173 @p 4
                    path.append(new_node)             # @c 175 @p 4 @say Back through {new_node}
                    ni = new_node[0]                  # @c 176 @p 4
                    nj = new_node[1]                  # @c 177 @p 4
                    new_node = parent_node[ni][nj]    # @c 178 @p 4
            for a, b in path:                         # @c 184 @p 5
                grid[a][b] = 'X'                      # @c 187 @p 5
            grid[s1][s2] = 'R'                        # @c 190 @p 5
            grid[d1][d2] = 'D'                        # @c 191 @p 5
            return [''.join(row) for row in grid]     # @c 193 @p 5
    ''',
)

CAN_GO = entry(
    id='can-go', name='Can You Go from Room A to Room B? (BFS)', category=CAT, source='Graph/can_go.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'grid': ['########', '#.A#...#', '#.##.#B#', '#......#', '########']},
    bench=lambda n: {'grid': ['A' + _grid_rows_bench(n)[0][1:]] + _grid_rows_bench(n)[1:-1] + [_grid_rows_bench(n)[-1][:-1] + 'B']},
    view=_grid_view(nums='level', cur='(par_i, par_j)', extras=[{'expr': 'qp', 'label': 'queue'}]),
    desc=['BFS from room A over floor cells (.).',
          'If room B is ever reached, print YES; otherwise NO.',
          'O(n·m).'],
    pseudo='''
        find A and B
        BFS from A over cells that are inside, unvisited and floor (or B)
        print YES if B got a level, else NO
    ''',
    python='''
        from collections import deque

        n, m = 0, 0
        grid = []
        visited = []
        level = []
        vp = [(0, 1), (0, -1), (1, 0), (-1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c "if(i<0 || i>=n || j<0 || j>=m){"
                return False                          # @c "return false;"
            else:
                return True                           # @c "return true;"


        def breadth_first_search(si, sj):
            qp = deque()                              # @c 59 @p 2
            qp.append((si, sj))                       # @c 60 @p 2
            visited[si][sj] = True                    # @c 61 @p 2
            level[si][sj] = 0                         # @c 62 @p 2
            while qp:                                 # @c 63 @p 2
                p = qp[0]                             # @c 64 @p 2
                par_i = p[0]                          # @c 65 @p 2
                par_j = p[1]                          # @c 66 @p 2
                qp.popleft()                          # @c 67 @p 2 @say Take ({par_i}, {par_j})
                for i in range(4):                    # @c 68 @p 2
                    ci = par_i + vp[i][0]             # @c 69 @p 2
                    cj = par_j + vp[i][1]             # @c 70 @p 2
                    if valid(ci, cj) and not visited[ci][cj] and (grid[ci][cj] == '.' or grid[ci][cj] == 'A' or grid[ci][cj] == 'B'):   # @c 71 @p 2
                        qp.append((ci, cj))           # @c 72 @p 2
                        visited[ci][cj] = True        # @c 73 @p 2
                        level[ci][cj] = level[par_i][par_j] + 1   # @c 74 @p 2 @say ({ci}, {cj}) is reached


        def execute(params):
            global n, m, grid, visited, level
            rows = params['grid']
            n, m = len(rows), len(rows[0])            # @c 82
            grid = [list(r) for r in rows]            # @c 87
            si = sj = di = dj = 0                     # @c 83
            for i in range(n):                        # @c 91 @p 1
                for j in range(m):                    # @c 92 @p 1
                    if grid[i][j] == 'A':             # @c 93 @p 1
                        si = i; sj = j                # @c 94 @p 1
                    elif grid[i][j] == 'B':           # @c 97 @p 1
                        di = i; dj = j                # @c 98 @p 1
            visited = [[False] * m for _ in range(n)] # @c 104
            level = [[-1] * m for _ in range(n)]      # @c 105
            breadth_first_search(si, sj)              # @c 107
            return 'YES' if level[di][dj] != -1 else 'NO'   # @c 109 @p 3
    ''',
)

SAME_COMPONENT = entry(
    id='same-component', name='Are Two Cells in the Same Component? (DFS)', category=CAT, source='Graph/same_component.cpp',
    complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
    default_input={'grid': ['..-.', '---.', '..-.', '--..', '....'], 'si': 0, 'sj': 1, 'di': 4, 'dj': 3},
    bench=lambda n: {'grid': [r.replace('#', '-') for r in _grid_rows_bench(n)], 'si': 0, 'sj': 0, 'di': 0, 'dj': 0},
    view=_grid_view(visited='vis', walls=('-',), extras=[{'expr': '@calls', 'label': 'calls waiting'}]),
    desc=['Dots are open cells and dashes are walls.',
          'A DFS from S marks every open cell it can reach with up, down, left and right moves.',
          'S and D are in the same component exactly when D gets marked. O(n·m).'],
    pseudo='''
        dfs(i, j)
            mark (i, j)
            for each direction: if the neighbour is inside, unmarked and open: dfs(it)
        dfs(S); print YES if D is marked, else NO
    ''',
    python='''
        n, m = 0, 0
        grid = []
        vis = []
        d = [(0, -1), (0, 1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c "if(i<0 || i>=n || j<0 || j>=m)"
                return False                          # @c "return false;"
            return True                               # @c "return true;"


        def dfs(si, sj):
            vis[si][sj] = True                        # @c 69 @p 2 @say Visit ({si}, {sj})
            for i in range(4):                        # @c 70 @p 3
                ci = si + d[i][0]                     # @c 71 @p 3
                cj = sj + d[i][1]                     # @c 72 @p 3
                if valid(ci, cj) and not vis[ci][cj] and grid[ci][cj] == '.':   # @c 73 @p 3
                    dfs(ci, cj)                       # @c 74 @p 3


        def execute(params):
            global n, m, grid, vis
            rows = params['grid']
            si, sj, di, dj = params['si'], params['sj'], params['di'], params['dj']
            n, m = len(rows), len(rows[0])            # @c 80
            grid = [list(r) for r in rows]            # @c 84
            vis = [[False] * m for _ in range(n)]     # @c 88
            dfs(si, sj)                               # @c 93 @p 4
            return 'YES' if vis[di][dj] else 'NO'     # @c 95 @p 4
    ''',
)


def _grid_components(*, id, name, source, desc, pseudo, dfs_py, main_py, default, extras):
    return entry(
        id=id, name=name, category=CAT, source=source,
        complexity=('O(n·m)', 'O(n·m)', 'O(n·m)', 'O(n·m)'),
        default_input={'grid': default},
        bench=lambda n: {'grid': _grid_rows_bench(n)},
        view=_grid_view(walls=('#', '-'), cur='(si, sj)', extras=extras),
        desc=desc, pseudo=pseudo, python=dfs_py + main_py,
    )


_ROOMS = ['########', '#..#...#', '####.#.#', '#..#...#', '########']

COUNT_ROOMS = _grid_components(
    id='count-rooms', name='Room Sizes (Connected Floor Areas)', source='Graph/count_room.cpp', default=_ROOMS,
    extras=[{'expr': '@calls', 'label': 'calls waiting'}, {'expr': 'v', 'label': 'room sizes'}],
    desc=['Each group of connected floor cells (.) is a room; # is a wall.',
          'Scan the grid; every unvisited floor cell starts a DFS that returns how many cells it covered.',
          'Print the room sizes sorted (0 if there are none). O(n·m).'],
    pseudo='''
        dfs(i, j) returns the size: 1 + the sizes of the DFS calls into open neighbours
        for each cell
            if it is unvisited floor: v.append(dfs(cell))
        sort v; print it
    ''',
    dfs_py='''
        n, m = 0, 0
        grid = []
        visited = []
        v = []
        vp = [(0, -1), (0, 1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 65
                return False                          # @c 66
            else:
                return True                           # @c 69


        def depth_first_search(si, sj):
            p = 1                                     # @c 74 @p 1
            visited[si][sj] = True                    # @c 75 @p 1 @say Visit ({si}, {sj})
            for i in range(4):                        # @c 77 @p 1
                ci = si + vp[i][0]                    # @c 79 @p 1
                cj = sj + vp[i][1]                    # @c 80 @p 1
                if valid(ci, cj) and not visited[ci][cj] and grid[ci][cj] == '.':   # @c 82 @p 1
                    p += depth_first_search(ci, cj)   # @c 83 @p 1 @say {p} cells so far
            return p                                  # @c 86 @p 1
    ''',
    main_py='''

        def execute(params):
            global n, m, grid, visited, v
            rows = params['grid']
            n, m = len(rows), len(rows[0])            # @c 92
            grid = [list(r) for r in rows]            # @c 96
            visited = [[False] * m for _ in range(n)] # @c 100
            for i in range(n):                        # @c 103 @p 2
                for j in range(m):                    # @c 104 @p 2
                    if not visited[i][j] and grid[i][j] == '.':   # @c 105 @p 3
                        x = depth_first_search(i, j)  # @c 106 @p 3 @say A room of {x} cells
                        v.append(x)                   # @c 107 @p 3
            if len(v) == 0:                           # @c 112 @p 4
                return [0]                            # @c 113 @p 4
            v.sort()                                  # @c 117 @p 4
            return v                                  # @c 123 @p 4
    ''',
)

COUNT_APARTMENTS = _grid_components(
    id='count-apartments', name='Count Apartments (Connected Components)', source='Graph/count_appartments.cpp', default=_ROOMS,
    extras=[{'expr': '@calls', 'label': 'calls waiting'}, {'expr': 'count', 'label': 'apartments', 'kind': 'value'}],
    desc=['Connected room cells (.) form an apartment; # is a wall.',
          'Every unvisited room cell starts a DFS that marks its whole apartment; count the starts.',
          'O(n·m).'],
    pseudo='''
        count <- 0
        for each cell
            if it is unvisited and a room: dfs(cell); count <- count + 1
        print count
    ''',
    dfs_py='''
        n, m = 0, 0
        grid = []
        visited = []
        vp = [(0, -1), (0, 1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c 55
                return False                          # @c 56
            else:
                return True                           # @c 59


        def depth_first_search(si, sj):
            visited[si][sj] = True                    # @c 64 @p 3 @say Visit ({si}, {sj})
            for i in range(4):                        # @c 66 @p 3
                ci = si + vp[i][0]                    # @c 68 @p 3
                cj = sj + vp[i][1]                    # @c 69 @p 3
                if valid(ci, cj) and not visited[ci][cj] and grid[ci][cj] == '.':   # @c 71 @p 3
                    depth_first_search(ci, cj)        # @c 72 @p 3
    ''',
    main_py='''

        def execute(params):
            global n, m, grid, visited
            rows = params['grid']
            n, m = len(rows), len(rows[0])            # @c 80
            grid = [list(r) for r in rows]            # @c 84
            visited = [[False] * m for _ in range(n)] # @c 88
            count = 0                                 # @c 89 @p 1
            for i in range(n):                        # @c 91 @p 2
                for j in range(m):                    # @c 92 @p 2
                    if not visited[i][j] and grid[i][j] == '.':   # @c 93 @p 3
                        depth_first_search(i, j)      # @c 94 @p 3
                        count += 1                    # @c 95 @p 3 @say Apartment {count}
            return count                              # @c 100 @p 4
    ''',
)

MIN_AREA = _grid_components(
    id='min-component-area', name='Smallest Component Area', source='Graph/area_of_component.cpp',
    default=['..-..', '..-..', '-----', '.-...', '.----', '.....'],
    extras=[{'expr': 'cnt', 'label': 'this area', 'kind': 'value'}, {'expr': 'mn', 'label': 'smallest so far', 'kind': 'value'}],
    desc=['Dots are open cells, dashes are walls. The area of a component is its number of dots.',
          'Each unvisited dot starts a DFS that counts its component\'s cells.',
          'Keep the smallest count; print it, or -1 if there are no dots. O(n·m).'],
    pseudo='''
        mn <- infinity
        for each cell
            if it is an unvisited dot: cnt <- 0; dfs(cell); mn <- min(mn, cnt)
        print -1 if mn is still infinity, else mn
    ''',
    dfs_py='''
        INT_MAX = 2147483647
        n, m = 0, 0
        grid = []
        vis = []
        cnt = 0
        mn = 0
        d = [(0, -1), (0, 1), (-1, 0), (1, 0)]


        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:    # @c "if(i<0 || i>=n || j<0 || j>=m)"
                return False                          # @c "return false;"
            return True                               # @c "return true;"


        def dfs(si, sj):
            global cnt
            vis[si][sj] = True                        # @c 62 @p 3
            cnt += 1                                  # @c 63 @p 3 @say ({si}, {sj}) is cell {cnt} of this area
            for i in range(4):                        # @c 64 @p 3
                ci = si + d[i][0]                     # @c 65 @p 3
                cj = sj + d[i][1]                     # @c 66 @p 3
                if valid(ci, cj) and not vis[ci][cj] and grid[ci][cj] == '.':   # @c 67 @p 3
                    dfs(ci, cj)                       # @c 68 @p 3
    ''',
    main_py='''

        def execute(params):
            global n, m, grid, vis, cnt, mn
            rows = params['grid']
            n, m = len(rows), len(rows[0])            # @c 74
            grid = [list(r) for r in rows]            # @c 78
            vis = [[False] * m for _ in range(n)]     # @c 82
            mn = INT_MAX                              # @c 83 @p 1
            for i in range(n):                        # @c 85 @p 2
                for j in range(m):                    # @c 86 @p 2
                    if not vis[i][j] and grid[i][j] == '.':   # @c 87 @p 3
                        cnt = 0                       # @c 88 @p 3
                        dfs(i, j)                     # @c 89 @p 3
                        mn = min(cnt, mn)             # @c 90 @p 3 @say That area has {cnt} cells; the smallest is {mn}
            if mn == INT_MAX:                         # @c 95 @p 4
                return -1                             # @c 96 @p 4
            return mn                                 # @c 99 @p 4
    ''',
)

ENTRIES = [ADJ_MATRIX, ADJ_LIST, EDGE_LIST, COMPONENTS, CONNECTIVITY, BFS_DISTANCE, BFS_PATH, CYCLE_DIRECTED,
           CYCLE_UNDIRECTED_BFS, CYCLE_UNDIRECTED_DFS, NEGATIVE_CYCLE_FLOYD, BELLMAN_CYCLE, DIJKSTRA_PQ, DSU_CYCLE,
           GRID_BFS, GRID_DFS, GRID_DISTANCE, KNIGHT_MOVES, MAZE, CAN_GO, SAME_COMPONENT, COUNT_ROOMS, COUNT_APARTMENTS,
           MIN_AREA]
