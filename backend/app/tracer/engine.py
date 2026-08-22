import sys
import copy

class Tracer:
    # Hard ceiling on recorded steps. Protects against pathological inputs
    # (e.g. a 9x9 backtracking search) generating an unusably large trace or
    # hanging the request. Once hit, we stop instrumenting (sys.settrace(None))
    # so the algorithm finishes running at native speed instead of stalling.
    MAX_STEPS = 5000

    def __init__(self, code_str: str, input_data: list, record_steps: bool = True, max_steps: int = MAX_STEPS):
        self.code_str = code_str
        self.input_data = copy.deepcopy(input_data)
        self.steps = []
        self.step_index = 0
        self.comparisons = 0
        self.swaps = 0
        self.prev_arr = copy.deepcopy(input_data)
        self.call_stack = []
        # Sticky "last known good" raw (unsanitized) values for structures
        # that are lists-of-lists — hull and pts/points are both lists of
        # [x, y] pairs, and _extract_locals() below deliberately strips any
        # such nested-list local out of what it stores per call-stack frame
        # (it only keeps flat scalars/lists, to keep the Call Stack panel
        # readable). That's fine for the Call Stack panel, but it means any
        # fallback that re-derives hull/points by searching back through
        # self.call_stack can never find them — they were never stored.
        # Concretely: whenever execution is inside a small helper like
        # side()/ccw()/distanceFromLine() that doesn't itself reference
        # hull or pts, every such fallback silently produced hull=[] and
        # the untouched full point set instead of current progress, so the
        # convex-hull visualization flickered between correct and wrong
        # every time it stepped through one of these (very frequently
        # called) helpers. These two fields are updated directly from the
        # *raw* frame locals (see below), bypassing that sanitization.
        self._last_hull_raw = None
        self._last_pts_raw = None
        # Same idea, for graph search algorithms (independent-set, clique-
        # problem) whose "best answer found so far" variable (max_ind_set,
        # max_clique, ...) isn't visible from small nested-helper frames
        # like is_independent()'s own inner loop — without this it flickers
        # to empty every time execution dips into one of those helpers.
        self._last_result_raw = None
        self.record_steps = record_steps
        self.max_steps = max_steps
        self.truncated = False
        # Counts every 'line' trace event seen, independent of record_steps —
        # record_steps=False (used by the complexity estimator) still runs the
        # full per-line dispatch/deepcopy work below, so it needs the same cap.
        self._line_events = 0

    def _extract_locals(self, local_vars):
        import math
        clean_locals = {}
        for k, v in local_vars.items():
            if k.startswith('_') or k in ('self', 'sys', 'copy', 'math'):
                continue
            if isinstance(v, float) and math.isinf(v):
                clean_locals[k] = 999999 if v > 0 else -999999
            elif isinstance(v, (int, float, str, bool)):
                clean_locals[k] = v
            elif isinstance(v, tuple):
                clean_locals[k] = list(v)
            elif isinstance(v, set):
                clean_locals[k] = list(v)
            elif isinstance(v, list):
                if all(isinstance(x, (int, float, str, bool)) for x in v):
                    clean_list = []
                    for x in v:
                        if isinstance(x, float) and math.isinf(x):
                            clean_list.append(999999 if x > 0 else -999999)
                        else:
                            clean_list.append(x)
                    clean_locals[k] = clean_list
            elif isinstance(v, dict):
                clean_dict = {}
                for dk, dv in v.items():
                    if isinstance(dv, (int, float, str, bool)):
                        if isinstance(dv, float) and math.isinf(dv):
                            clean_dict[str(dk)] = 999999 if dv > 0 else -999999
                        else:
                            clean_dict[str(dk)] = dv
                if clean_dict:
                    clean_locals[k] = clean_dict
        return clean_locals

    def trace_calls_and_lines(self, frame, event, arg):
        func_name = frame.f_code.co_name
        
        # Filter out builtins/internals
        if func_name.startswith('<') or func_name in ['__init__', 'run']:
            return self.trace_calls_and_lines

        if event == 'call':
            self.call_stack.append({
                "func_name": func_name,
                "locals": self._extract_locals(frame.f_locals),
                "depth": len(self.call_stack)
            })
            return self.trace_calls_and_lines

        if event == 'return':
            if len(self.call_stack) > 0:
                self.call_stack.pop()
            return self.trace_calls_and_lines

        if event == 'line':
            # Safety valve: once we've seen max_steps line events, stop
            # instrumenting entirely so the algorithm can finish running at
            # native speed instead of the trace overhead compounding into a
            # hang. Applies whether or not steps are being recorded, since
            # the dispatch work below runs either way.
            self._line_events += 1
            if self._line_events > self.max_steps:
                self.truncated = True
                sys.settrace(None)
                return None

            # Update the top of the stack's locals
            if self.call_stack:
                self.call_stack[-1]["locals"] = self._extract_locals(frame.f_locals)

            # We only record steps for execution within stack frames
            if not self.call_stack:
                return self.trace_calls_and_lines

            local_vars = frame.f_locals
            line_no = frame.f_lineno
            lines = self.code_str.split('\n')
            if 0 < line_no <= len(lines):
                line_code = lines[line_no - 1].strip()
            else:
                line_code = "Executing"

            # Find tracking target
            target_val = None
            data_type = '1d_array'

            # Helper: check if a value looks like a list of coordinate pairs
            def _is_coord_list(v):
                return (isinstance(v, list) and len(v) > 0 and
                        isinstance(v[0], (list, tuple)) and len(v[0]) == 2 and
                        all(isinstance(x, (int, float)) for x in v[0]))

            # Keep the sticky hull/points cache current whenever *this*
            # frame's raw locals actually have them (see __init__ for why
            # this can't be recovered later from self.call_stack). An empty
            # hull is a legitimate, common state (right at the start), so
            # it's cached too — only a totally absent/non-list value is
            # skipped, to avoid overwriting real progress with nothing.
            raw_hull = local_vars.get('hull')
            if isinstance(raw_hull, (list, set)):
                self._last_hull_raw = list(raw_hull) if isinstance(raw_hull, set) else raw_hull
            raw_pts = local_vars.get('pts') if local_vars.get('pts') is not None else local_vars.get('points')
            if _is_coord_list(raw_pts):
                self._last_pts_raw = raw_pts
            raw_result = local_vars.get('max_ind_set') if local_vars.get('max_ind_set') is not None else local_vars.get('max_clique')
            if isinstance(raw_result, (list, set)):
                self._last_result_raw = list(raw_result) if isinstance(raw_result, set) else raw_result

            # Helper: normalize graph adjacency to dict-of-dicts format for edges
            # Handles both {"A": {"B": 10}} and {"A": ["B", "C"]} patterns
            def _normalize_graph_edges(g):
                if not isinstance(g, dict):
                    return g
                normalized = {}
                for u, neighbors in g.items():
                    u_key = str(u)
                    if isinstance(neighbors, dict):
                        normalized[u_key] = {str(k): v for k, v in neighbors.items()}
                    elif isinstance(neighbors, (list, set, tuple)):
                        normalized[u_key] = {str(v): 1 for v in neighbors}
                    else:
                        normalized[u_key] = {}
                return normalized

            # Helper: check if a dict looks like a graph adjacency structure
            def _is_graph_adjacency(v):
                if not isinstance(v, dict) or len(v) == 0:
                    return False
                for key, val in v.items():
                    if isinstance(val, dict):
                        return True  # dict-of-dicts (weighted adjacency)
                    if isinstance(val, (list, set, tuple)):
                        return True  # dict-of-lists (unweighted adjacency)
                    break  # first value isn't adjacency-like
                return False

            def _get_callstack_points():
                # self._last_hull_raw / self._last_pts_raw are kept current
                # from *raw* frame locals every line event (see above) —
                # searching self.call_stack here instead doesn't work, since
                # the sanitized copy stored there never has hull/pts at all
                # (see the comment on those fields in __init__).
                hull = self._last_hull_raw if self._last_hull_raw is not None else []
                pts = self._last_pts_raw
                if not _is_coord_list(pts):
                    if isinstance(self.input_data, dict):
                        pts = self.input_data.get('points') or self.input_data.get('pts')
                    elif isinstance(self.input_data, list) and _is_coord_list(self.input_data):
                        pts = self.input_data
                if not (_is_coord_list(pts) or _is_coord_list(hull)):
                    return None
                return {
                    "points": pts if _is_coord_list(pts) else [],
                    "hull": hull,
                    "left": local_vars.get('left'),
                    "right": local_vars.get('right'),
                    # See the matching fallback in the Points/Convex Hull
                    # branch below — ccw(p1, p2, p3) (Graham Scan, Jarvis
                    # March) is its own tiny frame with no hull/points of
                    # its own, so calls to it are handled here instead.
                    "A": local_vars.get('A') if local_vars.get('A') is not None else local_vars.get('p1'),
                    "B": local_vars.get('B') if local_vars.get('B') is not None else local_vars.get('p2'),
                    "C": local_vars.get('C') or local_vars.get('curr') or local_vars.get('farthest') or local_vars.get('p3'),
                    "upper": local_vars.get('upper') or [],
                    "lower": local_vars.get('lower') or []
                }

            def _get_callstack_graph():
                for sf in reversed(self.call_stack):
                    slocals = sf.get("locals", {})
                    if 'graph' in slocals and _is_graph_adjacency(slocals['graph']):
                        raw_graph = slocals['graph']
                        return {
                            "edges": _normalize_graph_edges(raw_graph),
                            "mst": slocals.get('mst', []) or local_vars.get('mst', []),
                            "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else (list(slocals.get('visited', [])) if isinstance(slocals.get('visited'), (set, list)) else []),
                            "path": local_vars.get('path', []) if isinstance(local_vars.get('path'), list) else (slocals.get('path', []) if isinstance(slocals.get('path'), list) else []),
                            "result": list(local_vars.get('result', [])) if isinstance(local_vars.get('result'), list) else (slocals.get('result', []) if isinstance(slocals.get('result'), list) else [])
                        }
                return None
            
            # 1. Matrix Multiplication (Strassen) & Karatsuba
            # Guard: check A/B actually look like matrices (list-of-lists),
            # not just "any two variables named A and B" — quick-hull's
            # findHull(points, A, B) also has parameters literally named A
            # and B (the current baseline's two endpoints, each a flat
            # [x, y] point), which were matching this branch and hijacking
            # every line inside findHull into the matrix-multiplication view
            # instead of the points/hull view.
            def _looks_like_matrix(v):
                return isinstance(v, list) and len(v) > 0 and isinstance(v[0], list)
            if (('A' in local_vars and 'B' in local_vars and (_looks_like_matrix(local_vars.get('A')) or _looks_like_matrix(local_vars.get('B'))))
                    or ('strassen' in self.code_str or 'strassen2_2' in self.code_str)):
                A_mat = local_vars.get('A')
                B_mat = local_vars.get('B')
                if not (isinstance(A_mat, list) and A_mat and isinstance(A_mat[0], list)):
                    A_mat = [[1, 2], [3, 4]]
                if not (isinstance(B_mat, list) and B_mat and isinstance(B_mat[0], list)):
                    B_mat = [[5, 6], [7, 8]]
                grid_mat = local_vars.get('grid') or local_vars.get('C')
                if not (isinstance(grid_mat, list) and grid_mat and isinstance(grid_mat[0], list)):
                    grid_mat = [[0, 0], [0, 0]]

                target_val = {
                    "matrix_A": A_mat,
                    "matrix_B": B_mat,
                    "result": grid_mat,
                    "p1": local_vars.get('p1'),
                    "p2": local_vars.get('p2'),
                    "p3": local_vars.get('p3'),
                    "p4": local_vars.get('p4'),
                    "p5": local_vars.get('p5'),
                    "p6": local_vars.get('p6'),
                    "p7": local_vars.get('p7'),
                    "c11": local_vars.get('c11'),
                    "c12": local_vars.get('c12'),
                    "c21": local_vars.get('c21'),
                    "c22": local_vars.get('c22'),
                }
                data_type = 'matrix_multiplication'

            elif 'karatsuba' in self.code_str or 'num1' in local_vars or 'high1' in local_vars:
                num1 = local_vars.get('num1', local_vars.get('x', 1234))
                num2 = local_vars.get('num2', local_vars.get('y', 5678))
                target_val = {
                    "num1": num1,
                    "num2": num2,
                    "high1": local_vars.get('high1'),
                    "low1": local_vars.get('low1'),
                    "high2": local_vars.get('high2'),
                    "low2": local_vars.get('low2'),
                    "z0": local_vars.get('z0'),
                    "z1": local_vars.get('z1'),
                    "z2": local_vars.get('z2'),
                    "res": local_vars.get('res')
                }
                data_type = 'karatsuba_multiplication'

            # 2. Points / Convex Hull
            elif 'hull' in local_vars or 'pts' in local_vars or 'points' in local_vars:

                pts_list = local_vars.get('pts') or local_vars.get('points') or local_vars.get('sub_pts') or local_vars.get('pts_set') or []
                hull_list = local_vars.get('hull')
                if hull_list is None:
                    # This specific frame doesn't reference `hull` at all
                    # (e.g. findHull's own points/A/B params without hull
                    # itself, on a Python version/pattern where it isn't
                    # captured) — use the sticky cache rather than showing
                    # an empty hull for a step where nothing really changed.
                    hull_list = self._last_hull_raw
                hull_list = hull_list or []
                if isinstance(hull_list, set):
                    hull_list = list(hull_list)
                if not _is_coord_list(pts_list):
                    cs_pts = _get_callstack_points()
                    if cs_pts and _is_coord_list(cs_pts.get("points", [])):
                        pts_list = cs_pts["points"]
                target_val = {
                    "points": pts_list,
                    "hull": hull_list,
                    "left": local_vars.get('left'),
                    "right": local_vars.get('right'),
                    # Graham Scan and Jarvis March both test turns via
                    # ccw(p1, p2, p3) rather than quick-hull's A/B/C — fall
                    # back to those so the "current line being tested"
                    # indicator works for them too, instead of always
                    # showing nothing.
                    "A": local_vars.get('A') if local_vars.get('A') is not None else local_vars.get('p1'),
                    "B": local_vars.get('B') if local_vars.get('B') is not None else local_vars.get('p2'),
                    "C": local_vars.get('C') or local_vars.get('curr') or local_vars.get('farthest') or local_vars.get('p3'),
                    "upper": local_vars.get('upper') or local_vars.get('set1') or [],
                    "lower": local_vars.get('lower') or local_vars.get('set2') or []
                }
                data_type = 'points'

            # 2. DP Tables & Matrices (dp, table, board, grid, matrix, dist_matrix)
            elif 'dp' in local_vars or 'table' in local_vars or 'board' in local_vars or 'grid' in local_vars or 'matrix' in local_vars or 'dist_matrix' in local_vars:
                target_val = local_vars.get('dp') if 'dp' in local_vars else local_vars.get('table')
                if target_val is None:
                    target_val = local_vars.get('board') or local_vars.get('grid') or local_vars.get('matrix') or local_vars.get('dist_matrix')
                if isinstance(target_val, list) and target_val and isinstance(target_val[0], list):
                    data_type = '2d_matrix'
                else:
                    data_type = '1d_array'

            # 3. Graph Data Structures
            elif ('dist' in local_vars or 'parent' in local_vars) and 'graph' in local_vars:
                raw_graph = local_vars.get('graph', {})
                target_val = {
                    "nodes": local_vars.get('dist', {}) or local_vars.get('parent', {}),
                    "edges": _normalize_graph_edges(raw_graph),
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                    "path": local_vars.get('path', []) if isinstance(local_vars.get('path'), list) else [],
                    "result": list(local_vars.get('result', [])) if isinstance(local_vars.get('result'), list) else []
                }
                data_type = 'graph'
            elif 'residual' in local_vars:
                target_val = {
                    "edges": local_vars['residual'],
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                }
                data_type = 'graph'
            elif 'edges' in local_vars and isinstance(local_vars.get('edges'), (dict, list)):
                target_val = {
                    "edges": _normalize_graph_edges(local_vars['edges']) if isinstance(local_vars['edges'], dict) else local_vars['edges'],
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                }
                data_type = 'graph'
            elif 'graph' in local_vars and _is_graph_adjacency(local_vars['graph']):
                raw_graph = local_vars['graph']
                # Fallbacks for search algorithms that build up a candidate
                # node set under their own name instead of 'visited'/
                # 'result' — without these, independent-set (subset /
                # max_ind_set) and clique-problem (bron_kerbosch's r / 
                # max_clique) have no highlighting hook at all, so the
                # graph just sits static for the algorithm's entire run.
                visited_val = local_vars.get('visited')
                if not visited_val:
                    visited_val = local_vars.get('subset') or local_vars.get('r')
                result_val = local_vars.get('result')
                if not result_val:
                    result_val = local_vars.get('max_ind_set') or local_vars.get('max_clique') or self._last_result_raw
                target_val = {
                    "edges": _normalize_graph_edges(raw_graph),
                    "mst": local_vars.get('mst', []),
                    "visited": list(visited_val) if isinstance(visited_val, (set, list)) else [],
                    "path": local_vars.get('path', []) if isinstance(local_vars.get('path'), list) else [],
                    "result": list(result_val) if isinstance(result_val, (set, list)) else []
                }
                data_type = 'graph'

            # 4. Heap Tree
            elif 'arr' in local_vars and ('heapify' in self.code_str or any(frame.get('func_name') == 'heapify' for frame in self.call_stack)):
                target_val = local_vars['arr']
                data_type = 'heap_tree'

            # 4b. Trie (nested-dict structure) — must be checked before the
            # generic 'arr' fallback below, since trie-building code also
            # keeps an unrelated static input list around in a variable
            # named 'arr', which would otherwise always win and show a
            # frozen, uninformative list instead of the trie actually being
            # built.
            elif 'trie' in local_vars and isinstance(local_vars['trie'], dict):
                target_val = local_vars['trie']
                data_type = 'object'

            # 4c. Disjoint Set / Union-Find (parent-pointer array). The
            # co-presence of a 'rank' array alongside 'arr' is unique to
            # this algorithm in the registry, so it's safe to special-case:
            # the parent-pointer array *is* an implicit forest (arr[i]==i
            # means i is a root), which is far more informative rendered as
            # trees than as a flat bar chart.
            elif 'arr' in local_vars and 'rank' in local_vars and isinstance(local_vars.get('rank'), list):
                target_val = local_vars['arr']
                data_type = 'disjoint_set'

            # 4d. Segment Tree / Fenwick Tree — same shadowing problem as
            # trie above: both keep the original input around in 'arr'
            # alongside their real working structure ('tree' / 'bit'), so
            # these must also be checked before the generic 'arr' fallback
            # or the build phase would show a frozen input array instead of
            # the structure actually being built.
            elif 'tree' in local_vars and isinstance(local_vars['tree'], list):
                target_val = local_vars['tree']
                data_type = 'segment_tree'
            elif 'bit' in local_vars and isinstance(local_vars['bit'], list):
                target_val = local_vars['bit']
                data_type = 'fenwick_tree'

            # 4e. Bucket Sort — the actual distribution/per-bucket-sort work
            # happens entirely inside 'buckets' (a list of lists); 'arr'
            # itself sits untouched until the single final `arr = res` line,
            # so without this the whole algorithm looked frozen right up
            # until a sudden final "reveal" of the sorted array. Flatten
            # the buckets in order as a live, informative stand-in — reuses
            # the existing 1D array view rather than needing a new one.
            elif 'buckets' in local_vars and isinstance(local_vars['buckets'], list) and all(isinstance(b, list) for b in local_vars['buckets']):
                target_val = [x for b in local_vars['buckets'] for x in b]
                data_type = '1d_array'

            # 4f. Counting Sort (also radix-sort's per-digit counting-sort
            # helper) — same "invisible computation" issue as buckets above:
            # the real work (histogram in 'count', stable placement into
            # 'output') is invisible, and 'arr' only gets overwritten in a
            # single final copy-back loop, so most of the algorithm looked
            # completely frozen. 'output' only exists once the placement
            # phase starts, so this naturally shows 'count' building up
            # during the histogram/prefix-sum phase beforehand, then
            # switches to 'output' once placement begins.
            elif 'output' in local_vars and isinstance(local_vars['output'], list):
                target_val = local_vars['output']
                data_type = '1d_array'
            elif 'count' in local_vars and isinstance(local_vars['count'], list):
                target_val = local_vars['count']
                data_type = '1d_array'

            # 5. Generic 1D Arrays
            elif 'arr' in local_vars:
                target_val = local_vars['arr']
                data_type = '1d_array'
            elif 'cover' in local_vars:
                target_val = list(local_vars['cover'])
                data_type = '1d_array'
            elif 'A' in local_vars and isinstance(local_vars['A'], list) and local_vars['A'] and isinstance(local_vars['A'][0], list):
                target_val = local_vars['A']
                data_type = '2d_matrix'
            elif ('dist' in local_vars or 'parent' in local_vars) and 'graph' in local_vars:
                # Graph algorithms with dist/parent tracking (Dijkstra, Bellman-Ford, etc.)
                raw_graph = local_vars.get('graph', {})
                target_val = {
                    "nodes": local_vars.get('dist', {}) or local_vars.get('parent', {}),
                    "edges": _normalize_graph_edges(raw_graph),
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                    "path": local_vars.get('path', []) if isinstance(local_vars.get('path'), list) else [],
                    "result": local_vars.get('result', []) if isinstance(local_vars.get('result'), list) else []
                }
                data_type = 'graph'
            elif 'residual' in local_vars:
                target_val = {
                    "edges": local_vars['residual'],
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                }
                data_type = 'graph'
            elif 'edges' in local_vars and isinstance(local_vars.get('edges'), (dict, list)):
                target_val = {
                    "edges": _normalize_graph_edges(local_vars['edges']) if isinstance(local_vars['edges'], dict) else local_vars['edges'],
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                }
                data_type = 'graph'
            elif 'graph' in local_vars and _is_graph_adjacency(local_vars['graph']):
                raw_graph = local_vars['graph']
                target_val = {
                    "edges": _normalize_graph_edges(raw_graph),
                    "mst": local_vars.get('mst', []),
                    "visited": list(local_vars.get('visited', [])) if isinstance(local_vars.get('visited'), (set, list)) else [],
                    "path": local_vars.get('path', []) if isinstance(local_vars.get('path'), list) else [],
                    "result": local_vars.get('result', []) if isinstance(local_vars.get('result'), list) else []
                }
                data_type = 'graph'
            else:
                # Check call stack points / graph before generic fallback
                cs_pts = _get_callstack_points()
                cs_graph = _get_callstack_graph()
                if cs_pts:
                    target_val = cs_pts
                    data_type = 'points'
                elif cs_graph:
                    target_val = cs_graph
                    data_type = 'graph'
                else:
                    # Fallback: find any list, tuple, or dict in local_vars (skipping parameters wrapper)
                    for k, v in local_vars.items():
                        if k in ('params', 'self'):
                            continue
                        if isinstance(v, list) and v:
                            if len(v) == 2 and isinstance(v[0], (int, float)) and isinstance(v[1], (int, float)):
                                # Single coordinate pair like [x, y] - check if points exist in callstack/input_data
                                cs_pts2 = _get_callstack_points()
                                if cs_pts2:
                                    target_val = cs_pts2
                                    data_type = 'points'
                                    break
                            target_val = v
                            if isinstance(v[0], list):
                                data_type = '2d_matrix'
                            else:
                                data_type = '1d_array'
                            break
                        elif isinstance(v, dict) and v and ('nodes' in v or 'edges' in v or 'graph' in v or 'residual' in v):
                            target_val = v
                            data_type = 'graph'
                            break

            if target_val is None and 'params' in local_vars and isinstance(local_vars['params'], dict):
                pdict = local_vars['params']
                if 'graph' in pdict and _is_graph_adjacency(pdict['graph']):
                    target_val = {
                        "nodes": pdict.get('dist', {}) or pdict.get('parent', {}),
                        "edges": _normalize_graph_edges(pdict['graph']),
                        "visited": [],
                        "path": [],
                        "result": []
                    }
                    data_type = 'graph'
                elif 'points' in pdict or 'pts' in pdict:
                    raw_pts = pdict.get('points') or pdict.get('pts')
                    if _is_coord_list(raw_pts):
                        target_val = {
                            "points": raw_pts,
                            "hull": self._last_hull_raw or [],
                            "left": local_vars.get('left'),
                            "right": local_vars.get('right'),
                            "A": local_vars.get('A'),
                            "B": local_vars.get('B'),
                            "C": local_vars.get('C') or local_vars.get('farthest'),
                            "upper": local_vars.get('upper') or [],
                            "lower": local_vars.get('lower') or []
                        }
                        data_type = 'points'

            if (target_val is None or (isinstance(target_val, dict) and data_type not in ('points', 'graph'))) and isinstance(self.input_data, dict) and ('points' in self.input_data or 'pts' in self.input_data):
                raw_pts = self.input_data.get('points') or self.input_data.get('pts')
                if _is_coord_list(raw_pts):
                    target_val = {
                        "points": raw_pts,
                        "hull": self._last_hull_raw or [],
                        "left": local_vars.get('left'),
                        "right": local_vars.get('right'),
                        "A": local_vars.get('A'),
                        "B": local_vars.get('B'),
                        "C": local_vars.get('C') or local_vars.get('farthest'),
                        "upper": local_vars.get('upper') or [],
                        "lower": local_vars.get('lower') or []
                    }
                    data_type = 'points'

            if target_val is None:
                # Secondary fallback: use entire clean_locals dict
                target_val = self._extract_locals(local_vars)
                data_type = 'object'
            elif isinstance(target_val, dict) and data_type not in ('graph', 'points', 'matrix_multiplication', 'karatsuba_multiplication'):
                data_type = 'object'
            elif isinstance(target_val, dict) and data_type == 'graph' and not ('nodes' in target_val or 'edges' in target_val or 'graph' in target_val or 'residual' in target_val):
                data_type = 'object'
            
            import math
            def sanitize_inf(val):
                if isinstance(val, float) and math.isinf(val):
                    return 999999 if val > 0 else -999999
                if isinstance(val, list):
                    return [sanitize_inf(x) for x in val]
                if isinstance(val, dict):
                    return {k: sanitize_inf(x) for k, x in val.items()}
                return val

            target_copy = copy.deepcopy(sanitize_inf(target_val))
            swap_happened = False
            
            # Simple heuristic for swaps/comparisons (can be improved per algorithm)
            if str(target_copy) != str(self.prev_arr):
                self.swaps += 1
                swap_happened = True
                
            if "<" in line_code or ">" in line_code or "==" in line_code or "!=" in line_code:
                self.comparisons += 1

            if self.record_steps:
                pointers = {}
                for p in ['i', 'j', 'w', 'k', 'c', 'left', 'right', 'low', 'high', 'pi', 'mid', 'u', 'v', 'row', 'col', 'largest', 'l', 'r', 'm', 'n']:
                    if p in local_vars and isinstance(local_vars[p], int):
                        pointers[p] = local_vars[p]
                        if p == 'l' and 'low' not in pointers:
                            pointers['low'] = local_vars['l']
                        elif p == 'r' and 'high' not in pointers:
                            pointers['high'] = local_vars['r']
                        elif p == 'm' and 'mid' not in pointers:
                            pointers['mid'] = local_vars['m']
                        elif p in ['u', 'v', 'row', 'col', 'largest', 'n']:
                            pass
                        elif 'left' not in pointers:
                            pointers['left'] = local_vars[p]
                        elif 'right' not in pointers:
                            pointers['right'] = local_vars[p]
                    elif p in local_vars and isinstance(local_vars[p], tuple):
                         pointers[p] = local_vars[p] # e.g. for DP grid coordinates

                # Ensure l, r, m aliases for D&C
                if 'l' in local_vars and isinstance(local_vars['l'], int):
                    pointers['l'] = local_vars['l']
                    pointers['low'] = local_vars['l']
                if 'r' in local_vars and isinstance(local_vars['r'], int):
                    pointers['r'] = local_vars['r']
                    pointers['high'] = local_vars['r']
                if 'm' in local_vars and isinstance(local_vars['m'], int):
                    pointers['m'] = local_vars['m']
                    pointers['mid'] = local_vars['m']

                # Track string-type graph pointers (node names for graph traversals)
                if data_type == 'graph':
                    for p in ['node', 'neighbor', 'current', 'start', 'u', 'v', 'nbr']:
                        if p in local_vars and isinstance(local_vars[p], str):
                            pointers[p] = local_vars[p]

                # Build rich human-readable description for LogTracer
                desc = ""
                fn_name = self.call_stack[-1]['func_name'] if self.call_stack else ''
                if data_type == 'heap_tree' and isinstance(target_copy, list):
                    i_val = local_vars.get('i')
                    n_val = local_vars.get('n', len(target_copy))
                    largest_val = local_vars.get('largest')
                    if swap_happened:
                        # i/largest aren't always both bound yet when the swap
                        # line fires (e.g. before the first heapify call sets
                        # them) — find the actual swapped positions from the
                        # array diff instead of trusting possibly-missing
                        # local variable names, so we never print "arr[None]".
                        changed = (
                            [idx for idx in range(min(len(target_copy), len(self.prev_arr)))
                             if target_copy[idx] != self.prev_arr[idx]]
                            if isinstance(self.prev_arr, list) and len(target_copy) == len(self.prev_arr)
                            else []
                        )
                        if len(changed) == 2:
                            p1, p2 = changed
                            desc = f"Swapped heap element arr[{p1}] ({target_copy[p1]}) with arr[{p2}] ({target_copy[p2]}). Updated heap: {target_copy}"
                        elif i_val is not None and largest_val is not None:
                            desc = f"Swapped heap element arr[{i_val}] with arr[{largest_val}]. Updated heap: {target_copy}"
                        else:
                            desc = f"Updated heap: {target_copy}"
                    elif 'l' in local_vars and 'r' in local_vars:
                        desc = f"Heapify node [{i_val}] (val={target_copy[i_val] if i_val is not None and 0<=i_val<len(target_copy) else ''}) | Children: left [{local_vars['l']}], right [{local_vars['r']}] | Heap size {n_val}"
                    elif i_val is not None and 0 <= i_val < len(target_copy):
                        desc = f"Extracted max root element arr[0] to position [{i_val}]. Active heap size: {i_val}"
                    else:
                        desc = f"L{line_no}: {line_code}"
                elif ('mid' in pointers or 'm' in pointers) and data_type == '1d_array' and isinstance(target_copy, list):
                    m_idx = pointers.get('mid', pointers.get('m'))
                    target_val = local_vars.get('target', '')
                    m_val = target_copy[m_idx] if 0 <= m_idx < len(target_copy) else ""
                    low_val = pointers.get('low', pointers.get('l', pointers.get('left', '')))
                    high_val = pointers.get('high', pointers.get('r', pointers.get('right', '')))
                    if 'merge' in fn_name.lower():
                        desc = f"Conquer & Merge: merging sorted sub-arrays [{low_val}..{m_idx}] and [{m_idx+1}..{high_val}] into [{low_val}..{high_val}]"
                    elif target_val != '':
                        desc = f"Checking mid index {m_idx} (arr[{m_idx}] = {m_val}) vs target {target_val} | Range [{low_val}..{high_val}]"
                    else:
                        desc = f"Divide & Conquer: split sub-array [{low_val}..{high_val}] at mid index {m_idx} (arr[{m_idx}] = {m_val})"

                elif 'u' in local_vars and 'v' in local_vars:
                    u_val, v_val = local_vars['u'], local_vars['v']
                    w_val = f" (weight {local_vars['w']})" if 'w' in local_vars else ""
                    desc = f"Visiting edge {u_val} -> {v_val}{w_val}"
                elif data_type in ('1d_array', 'disjoint_set', 'fenwick_tree') and isinstance(target_copy, list) and isinstance(self.prev_arr, list) and len(target_copy) == len(self.prev_arr):
                    # Describe what actually changed by diffing the array
                    # itself, rather than guessing which local variable names
                    # hold the relevant indices. The old approach matched on
                    # names like i/j/left/right, but (a) a generic "alias
                    # whichever int-valued loop var exists" heuristic upstream
                    # often mislabels unrelated variables as left/right, and
                    # (b) some algorithms swap against a computed index like
                    # j+1 that never exists as its own named variable at all.
                    # Diffing sidesteps both problems and is correct by
                    # construction for any algorithm.
                    changed = [idx for idx in range(len(target_copy)) if target_copy[idx] != self.prev_arr[idx]]
                    if len(changed) == 2:
                        p1, p2 = changed
                        if target_copy[p1] == self.prev_arr[p2] and target_copy[p2] == self.prev_arr[p1]:
                            desc = f"Swapped arr[{p1}] ({target_copy[p1]}) and arr[{p2}] ({target_copy[p2]})"
                        else:
                            desc = f"Updated arr[{p1}]={target_copy[p1]} and arr[{p2}]={target_copy[p2]}"
                    elif len(changed) == 1:
                        p = changed[0]
                        desc = f"Shifted arr[{p}] = {target_copy[p]} (was {self.prev_arr[p]})"
                    elif len(changed) > 2:
                        desc = f"Updated {len(changed)} positions in the array"
                    elif 'i' in local_vars and 'j' in local_vars and isinstance(local_vars['i'], int) and isinstance(local_vars['j'], int) and 0 <= local_vars['i'] < len(target_copy) and 0 <= local_vars['j'] < len(target_copy):
                        desc = f"Comparing arr[{local_vars['i']}]={target_copy[local_vars['i']]} with arr[{local_vars['j']}]={target_copy[local_vars['j']]}"
                    elif 'left' in pointers and 'right' in pointers and isinstance(pointers['left'], int) and isinstance(pointers['right'], int) and 0 <= pointers['left'] < len(target_copy) and 0 <= pointers['right'] < len(target_copy):
                        desc = f"Comparing arr[{pointers['left']}]={target_copy[pointers['left']]} with arr[{pointers['right']}]={target_copy[pointers['right']]}"
                    else:
                        desc = f"L{line_no}: {line_code}"
                elif 'row' in local_vars and 'col' in local_vars:
                    desc = f"Processing cell ({local_vars['row']}, {local_vars['col']})"
                elif data_type == 'points' and isinstance(target_copy, dict):
                    pts_cnt = len(target_copy.get('points', []))
                    hull_pts = target_copy.get('hull', [])
                    c_pt = target_copy.get('C') or local_vars.get('p') or local_vars.get('p0')
                    if c_pt:
                        desc = f"Processing point {c_pt} | Hull vertices: {len(hull_pts)} / {pts_cnt}"
                    elif hull_pts:
                        desc = f"Updated Convex Hull ({len(hull_pts)} vertices): {hull_pts}"
                    else:
                        desc = f"Analyzing 2D point cloud ({pts_cnt} points) | L{line_no}: {line_code}"
                elif self.call_stack and line_code != "Executing":
                    fn = self.call_stack[-1]
                    desc = f"L{line_no} [{fn['func_name']}]: {line_code}"
                elif swap_happened:
                    desc = f"Updated state: {target_copy}"
                else:
                    desc = f"L{line_no}: {line_code}"

                self.steps.append({
                    "step_index": self.step_index,
                    "array_state": target_copy,
                    "data_type": data_type,
                    "pointers": pointers,
                    "comparisons": self.comparisons,
                    "swaps": self.swaps,
                    "description": desc,
                    "line_no": line_no,
                    "call_stack": copy.deepcopy(self.call_stack)
                })
                self.step_index += 1
            
            self.prev_arr = target_copy

        return self.trace_calls_and_lines

    def run(self):
        compiled_code = compile(self.code_str, '<string>', 'exec')
        env = {}
        exec(compiled_code, env)
        execute_func = env.get('execute')
        if not execute_func:
            raise ValueError("No 'execute(arr)' function found.")

        sys.settrace(self.trace_calls_and_lines)
        try:
            execute_func(self.input_data)
        finally:
            sys.settrace(None)

        return self.steps
