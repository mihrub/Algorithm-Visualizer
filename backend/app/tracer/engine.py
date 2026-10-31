import sys
import copy
import math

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
        self._last_hull_raw = None
        self._last_pts_raw = None
        self._last_result_raw = None
        self.record_steps = record_steps
        self.max_steps = max_steps
        self.truncated = False
        self._line_events = 0
        self.pending_step = None

    def _extract_locals(self, local_vars):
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

    def _extract_target(self, local_vars):
        def _is_coord_list(v):
            return (isinstance(v, list) and len(v) > 0 and
                    isinstance(v[0], (list, tuple)) and len(v[0]) == 2 and
                    all(isinstance(x, (int, float)) for x in v[0]))

        raw_hull = local_vars.get('hull')
        if isinstance(raw_hull, (list, set)):
            self._last_hull_raw = list(raw_hull) if isinstance(raw_hull, set) else raw_hull
        raw_pts = local_vars.get('pts') if local_vars.get('pts') is not None else local_vars.get('points')
        if _is_coord_list(raw_pts):
            self._last_pts_raw = raw_pts
        raw_result = local_vars.get('max_ind_set') if local_vars.get('max_ind_set') is not None else local_vars.get('max_clique')
        if isinstance(raw_result, (list, set)):
            self._last_result_raw = list(raw_result) if isinstance(raw_result, set) else raw_result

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

        def _is_graph_adjacency(v):
            if not isinstance(v, dict) or len(v) == 0:
                return False
            for key, val in v.items():
                if isinstance(val, dict):
                    return True
                if isinstance(val, (list, set, tuple)):
                    return True
                break
            return False

        def _looks_like_matrix(v):
            return isinstance(v, list) and len(v) > 0 and isinstance(v[0], list)

        def _get_callstack_points():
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

        target_val = None
        data_type = '1d_array'

        # 1. Matrix Multiplication (Strassen) & Karatsuba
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
                "A": local_vars.get('A') if local_vars.get('A') is not None else local_vars.get('p1'),
                "B": local_vars.get('B') if local_vars.get('B') is not None else local_vars.get('p2'),
                "C": local_vars.get('C') or local_vars.get('curr') or local_vars.get('farthest') or local_vars.get('p3'),
                "upper": local_vars.get('upper') or local_vars.get('set1') or [],
                "lower": local_vars.get('lower') or local_vars.get('set2') or []
            }
            data_type = 'points'

        # 3. DP Tables & Matrices
        elif 'dp' in local_vars or 'table' in local_vars or 'board' in local_vars or 'grid' in local_vars or 'matrix' in local_vars or 'dist_matrix' in local_vars:
            target_val = local_vars.get('dp') if 'dp' in local_vars else local_vars.get('table')
            if target_val is None:
                target_val = local_vars.get('board') or local_vars.get('grid') or local_vars.get('matrix') or local_vars.get('dist_matrix')
            if isinstance(target_val, list) and target_val and isinstance(target_val[0], list):
                data_type = '2d_matrix'
            else:
                data_type = '1d_array'

        # 4. Graphs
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
            visited_val = local_vars.get('visited') or local_vars.get('subset') or local_vars.get('r')
            result_val = local_vars.get('result') or local_vars.get('max_ind_set') or local_vars.get('max_clique') or self._last_result_raw
            target_val = {
                "edges": _normalize_graph_edges(raw_graph),
                "mst": local_vars.get('mst', []),
                "visited": list(visited_val) if isinstance(visited_val, (set, list)) else [],
                "path": local_vars.get('path', []) if isinstance(local_vars.get('path'), list) else [],
                "result": list(result_val) if isinstance(result_val, (set, list)) else []
            }
            data_type = 'graph'

        # 5. Specialized Tree & Linear Data Structures
        elif 'arr' in local_vars and ('heapify' in self.code_str or any(frame.get('func_name') == 'heapify' for frame in self.call_stack)):
            target_val = local_vars['arr']
            data_type = 'heap_tree'

        elif 'trie' in local_vars and isinstance(local_vars['trie'], dict):
            target_val = local_vars['trie']
            data_type = 'object'

        elif 'arr' in local_vars and 'rank' in local_vars and isinstance(local_vars.get('rank'), list):
            target_val = local_vars['arr']
            data_type = 'disjoint_set'

        elif 'tree' in local_vars and isinstance(local_vars['tree'], list):
            target_val = local_vars['tree']
            data_type = 'segment_tree'
        elif 'bit' in local_vars and isinstance(local_vars['bit'], list):
            target_val = local_vars['bit']
            data_type = 'fenwick_tree'

        elif 'buckets' in local_vars and isinstance(local_vars['buckets'], list) and all(isinstance(b, list) for b in local_vars['buckets']):
            target_val = [x for b in local_vars['buckets'] for x in b]
            data_type = '1d_array'

        elif 'output' in local_vars and isinstance(local_vars['output'], list):
            target_val = local_vars['output']
            data_type = '1d_array'
        elif 'count' in local_vars and isinstance(local_vars['count'], list):
            target_val = local_vars['count']
            data_type = '1d_array'

        elif 'arr' in local_vars:
            target_val = local_vars['arr']
            data_type = '1d_array'
        elif 'cover' in local_vars:
            target_val = list(local_vars['cover'])
            data_type = '1d_array'
        elif 'A' in local_vars and isinstance(local_vars['A'], list) and local_vars['A'] and isinstance(local_vars['A'][0], list):
            target_val = local_vars['A']
            data_type = '2d_matrix'
        else:
            cs_pts = _get_callstack_points()
            cs_graph = _get_callstack_graph()
            if cs_pts:
                target_val = cs_pts
                data_type = 'points'
            elif cs_graph:
                target_val = cs_graph
                data_type = 'graph'
            else:
                for k, v in local_vars.items():
                    if k in ('params', 'self'):
                        continue
                    if isinstance(v, list) and v:
                        target_val = v
                        data_type = '2d_matrix' if isinstance(v[0], list) else '1d_array'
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

        if target_val is None:
            target_val = self._extract_locals(local_vars)
            data_type = 'object'
        elif isinstance(target_val, dict) and data_type not in ('graph', 'points', 'matrix_multiplication', 'karatsuba_multiplication'):
            data_type = 'object'

        return target_val, data_type

    def _finalize_pending(self, frame):
        if not self.pending_step:
            return

        local_vars = frame.f_locals if frame else self.pending_step.get('locals_before', {})
        target_val, data_type = self._extract_target(local_vars)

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
        desc = self.pending_step.get('desc')
        line_no = self.pending_step['line_no']
        line_code = self.pending_step['line_code']

        # Detect modifications that happened when the pending line executed
        if str(target_copy) != str(self.prev_arr):
            self.swaps += 1
            swap_happened = True
            if data_type in ('1d_array', 'heap_tree', 'disjoint_set', 'fenwick_tree') and isinstance(target_copy, list) and isinstance(self.prev_arr, list) and len(target_copy) == len(self.prev_arr):
                changed = [idx for idx in range(len(target_copy)) if target_copy[idx] != self.prev_arr[idx]]
                if len(changed) == 2:
                    p1, p2 = changed
                    if target_copy[p1] == self.prev_arr[p2] and target_copy[p2] == self.prev_arr[p1]:
                        desc = f"Swapped arr[{p1}] ({target_copy[p1]}) and arr[{p2}] ({target_copy[p2]})"
                    else:
                        desc = f"Updated arr[{p1}]={target_copy[p1]} and arr[{p2}]={target_copy[p2]}"
                elif len(changed) == 1:
                    desc = f"Shifted arr[{changed[0]}] = {target_copy[changed[0]]} (was {self.prev_arr[changed[0]]})"
                else:
                    desc = f"Updated array at {len(changed)} positions: {target_copy}"
            elif data_type == '2d_matrix' and isinstance(target_copy, list):
                desc = f"Updated matrix grid cell at L{line_no}: {line_code}"
            elif data_type == 'points' and isinstance(target_copy, dict):
                hull_pts = target_copy.get('hull', [])
                desc = f"Updated Convex Hull ({len(hull_pts)} vertices): {hull_pts}"
            elif data_type == 'graph' and isinstance(target_copy, dict):
                v_nodes = target_copy.get('visited', [])
                desc = f"Graph update | Visited: {v_nodes}"
            elif swap_happened:
                desc = f"Updated state: {line_code}"

        if not desc:
            if self.call_stack and line_code != "Executing":
                fn = self.call_stack[-1]
                desc = f"L{line_no} [{fn['func_name']}]: {line_code}"
            else:
                desc = f"L{line_no}: {line_code}"

        if self.record_steps:
            self.steps.append({
                "step_index": self.step_index,
                "array_state": target_copy,
                "data_type": data_type,
                "pointers": self.pending_step['pointers'],
                "comparisons": self.comparisons,
                "swaps": self.swaps,
                "description": desc,
                "line_no": line_no,
                "call_stack": copy.deepcopy(self.call_stack)
            })
            self.step_index += 1

        self.prev_arr = copy.deepcopy(target_copy)
        self.pending_step = None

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
            self._finalize_pending(frame)
            if self.call_stack:
                self.call_stack.pop()
            if not self.call_stack:
                sys.settrace(None)
                return None
            return self.trace_calls_and_lines

        if event == 'line':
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

            # Finalize previous line step with post-execution state!
            self._finalize_pending(frame)

            local_vars = frame.f_locals
            line_no = frame.f_lineno
            lines = self.code_str.split('\n')
            if 0 < line_no <= len(lines):
                line_code = lines[line_no - 1].strip()
            else:
                line_code = "Executing"

            if "<" in line_code or ">" in line_code or "==" in line_code or "!=" in line_code:
                self.comparisons += 1

            pointers = {}
            for p in ['i', 'j', 'w', 'k', 'c', 'left', 'right', 'low', 'high', 'pi', 'mid', 'u', 'v', 'row', 'col', 'largest', 'l', 'r', 'm', 'n']:
                if p in local_vars and isinstance(local_vars[p], int):
                    pointers[p] = local_vars[p]
                elif p in local_vars and isinstance(local_vars[p], tuple):
                    pointers[p] = local_vars[p]

            # Ensure l, r, m aliases for D&C
            if 'l' in local_vars and isinstance(local_vars['l'], int):
                pointers['low'] = local_vars['l']
            if 'r' in local_vars and isinstance(local_vars['r'], int):
                pointers['high'] = local_vars['r']
            if 'm' in local_vars and isinstance(local_vars['m'], int):
                pointers['mid'] = local_vars['m']

            # Track string-type graph pointers
            for p in ['node', 'neighbor', 'current', 'start', 'u', 'v', 'nbr']:
                if p in local_vars and isinstance(local_vars[p], str):
                    pointers[p] = local_vars[p]

            # High-accuracy comparison description and pointers
            desc = None
            fn_name = self.call_stack[-1]['func_name'] if self.call_stack else ''
            
            if ('mid' in pointers or 'm' in pointers) and isinstance(self.prev_arr, list):
                m_idx = pointers.get('mid', pointers.get('m'))
                target_val = local_vars.get('target', '')
                m_val = self.prev_arr[m_idx] if 0 <= m_idx < len(self.prev_arr) else ""
                low_val = pointers.get('low', pointers.get('l', pointers.get('left', '')))
                high_val = pointers.get('high', pointers.get('r', pointers.get('right', '')))
                if 'merge' in fn_name.lower():
                    desc = f"Conquer & Merge: merging sorted sub-arrays [{low_val}..{m_idx}] and [{m_idx+1}..{high_val}] into [{low_val}..{high_val}]"
                elif target_val != '':
                    desc = f"Checking mid index {m_idx} (arr[{m_idx}] = {m_val}) vs target {target_val} | Range [{low_val}..{high_val}]"
                else:
                    desc = f"Divide & Conquer: split sub-array [{low_val}..{high_val}] at mid index {m_idx} (arr[{m_idx}] = {m_val})"
            elif "<" in line_code or ">" in line_code or "==" in line_code or "!=" in line_code:
                # Bubble sort comparison: arr[j] vs arr[j+1]
                if 'j' in pointers and 'j+1' in line_code and isinstance(self.prev_arr, list):
                    j_idx = pointers['j']
                    if 0 <= j_idx < len(self.prev_arr) - 1:
                        pointers['left'] = j_idx
                        pointers['right'] = j_idx + 1
                        desc = f"Comparing adjacent arr[{j_idx}]={self.prev_arr[j_idx]} with arr[{j_idx+1}]={self.prev_arr[j_idx+1]}"
                # Selection sort comparison: arr[j] vs arr[min_idx]
                elif 'j' in pointers and 'min_idx' in local_vars and isinstance(local_vars['min_idx'], int) and isinstance(self.prev_arr, list):
                    m_idx = local_vars['min_idx']
                    j_idx = pointers['j']
                    if 0 <= m_idx < len(self.prev_arr) and 0 <= j_idx < len(self.prev_arr):
                        pointers['min_idx'] = m_idx
                        pointers['left'] = m_idx
                        pointers['right'] = j_idx
                        desc = f"Comparing arr[{j_idx}]={self.prev_arr[j_idx]} with current minimum arr[{m_idx}]={self.prev_arr[m_idx]}"
                # Quick sort comparison: arr[j] vs pivot
                elif 'j' in pointers and 'pivot' in local_vars and isinstance(self.prev_arr, list):
                    j_idx = pointers['j']
                    if 0 <= j_idx < len(self.prev_arr):
                        desc = f"Comparing arr[{j_idx}]={self.prev_arr[j_idx]} with pivot {local_vars['pivot']}"
                # Search comparison: mid/i vs target
                elif 'target' in local_vars and isinstance(self.prev_arr, list):
                    target_val = local_vars['target']
                    idx = pointers.get('mid', pointers.get('i'))
                    if idx is not None and 0 <= idx < len(self.prev_arr):
                        desc = f"Checking arr[{idx}]={self.prev_arr[idx]} vs target {target_val}"
            elif 'u' in local_vars and 'v' in local_vars:
                u_val, v_val = local_vars['u'], local_vars['v']
                w_val = f" (weight {local_vars['w']})" if 'w' in local_vars else ""
                desc = f"Visiting edge {u_val} -> {v_val}{w_val}"
            elif 'row' in local_vars and 'col' in local_vars:
                desc = f"Processing cell ({local_vars['row']}, {local_vars['col']})"

            self.pending_step = {
                'line_no': line_no,
                'line_code': line_code,
                'pointers': pointers,
                'desc': desc,
                'locals_before': self._extract_locals(local_vars)
            }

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
            self._finalize_pending(None)
            sys.settrace(None)

        return self.steps
