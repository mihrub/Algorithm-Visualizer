import ast
import sys
import copy
import math

# Data types whose content changes count as writes to the visualized
# structure. 'object' (a bare locals snapshot) changes on every assignment,
# so counting it would turn the write counter into a line counter.
_COUNTED_TYPES = {
    '1d_array', '2d_matrix', 'heap_tree', 'disjoint_set', 'fenwick_tree',
    'segment_tree', 'graph', 'points', 'matrix_multiplication',
    'karatsuba_multiplication',
}

_TYPE_LABELS = {
    'segment_tree': 'segment tree',
    'fenwick_tree': 'Fenwick tree',
    'matrix_multiplication': 'matrix product',
    'karatsuba_multiplication': 'Karatsuba partial products',
    'linked_list': 'linked list',
    'binary_tree': 'tree',
    'containers': 'stack/queue contents',
    'hash_table': 'hash table',
    'grid': 'grid',
}

# View types an algorithm can declare explicitly (registry "view"). They are
# read from named expressions instead of guessed from variable names.
_VIEW_TYPES = {'linked_list', 'binary_tree', 'containers', 'hash_table', 'grid',
               '1d_array', '2d_matrix', 'heap_tree', 'graph', 'disjoint_set'}
_COUNTED_TYPES = _COUNTED_TYPES | {'linked_list', 'binary_tree', 'containers', 'hash_table', 'grid'}
_MAX_NODES = 80
# "x = f(...)", "node.left = insert(...)", "total += g(...)": a line whose
# assignment lands only after the call it makes returns.
import re as _re  # noqa: E402
_ASSIGNS_CALL = _re.compile(r'^[A-Za-z_][\w\.\[\]\'", ]*\s*([+\-*/%]|//)?=(?!=).*\(')


def _plain(v):
    """A JSON-safe copy of a traced value for display (inf -> 999999)."""
    if isinstance(v, float) and math.isinf(v):
        return 999999 if v > 0 else -999999
    if type(v) is int and abs(v) >= 2147483647:
        return 999999 if v > 0 else -999999  # INT_MAX / LLONG_MAX used as "infinity"
    if isinstance(v, (int, float, str, bool)) or v is None:
        return v
    if isinstance(v, (list, tuple)):
        return [_plain(x) for x in v]
    if isinstance(v, dict):
        return {str(k): _plain(x) for k, x in v.items()}
    if isinstance(v, (set, frozenset)):
        return sorted((_plain(x) for x in v), key=str)
    if hasattr(v, '__iter__') and not isinstance(v, (bytes, bytearray)):
        try:
            return [_plain(x) for x in list(v)]  # deque and friends
        except Exception:
            return str(v)
    return str(v)


def _sanitize_inf(val):
    """JSON has no infinity; the frontend shows 999999 as ∞."""
    if isinstance(val, float) and math.isinf(val):
        return 999999 if val > 0 else -999999
    if isinstance(val, list):
        return [_sanitize_inf(x) for x in val]
    if isinstance(val, dict):
        return {k: _sanitize_inf(x) for k, x in val.items()}
    return val


def _compute_prelude_lines(code_str):
    """Line numbers of execute()'s input-unpacking prelude.

    Every registry algorithm opens execute(params) with a few statements that
    only read `params` (isinstance checks, params.get(...) defaults). They are
    plumbing, not part of the algorithm, so steps on those lines are skipped:
    otherwise step 1 of every trace narrates `if isinstance(params, list):`
    and the line maps point that plumbing at real algorithm lines.
    """
    try:
        tree = ast.parse(code_str)
    except SyntaxError:
        return set()
    fn = next((n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'execute'), None)
    if fn is None:
        return set()
    lines = set()
    for stmt in fn.body:
        is_check = isinstance(stmt, ast.If) and not stmt.orelse and all(isinstance(b, ast.Raise) for b in stmt.body)
        if isinstance(stmt, (ast.Global, ast.Nonlocal)) or is_check:
            # (an input check: "if <bad input>: raise ValueError(...)")
            lines.update(range(stmt.lineno, (stmt.end_lineno or stmt.lineno) + 1))
            continue
        reads_params = any(isinstance(n, ast.Name) and n.id == 'params' for n in ast.walk(stmt))
        has_loop = any(isinstance(n, (ast.For, ast.While, ast.FunctionDef)) for n in ast.walk(stmt))
        if not reads_params or has_loop:
            break
        lines.update(range(stmt.lineno, (stmt.end_lineno or stmt.lineno) + 1))
    return lines


class Tracer:
    # Hard ceiling on recorded steps. Protects against pathological inputs
    # (e.g. a 9x9 backtracking search) generating an unusably large trace or
    # hanging the request. Once hit, we stop instrumenting (sys.settrace(None))
    # so the algorithm finishes running at native speed instead of stalling.
    MAX_STEPS = 5000

    def __init__(self, code_str: str, input_data: list, record_steps: bool = True, max_steps: int = MAX_STEPS,
                 view: dict = None, narration: dict = None):
        # An explicit view (registry "view") names what to draw; without one
        # the structure is guessed from variable names as before.
        self.view = view if isinstance(view, dict) and view.get('type') in _VIEW_TYPES else None
        # Per-line sentences ({python line: "Moved {curr} to ..."}), filled in
        # from the frame after the line ran.
        self.narration = {int(k): v for k, v in (narration or {}).items()}
        # Stable small ids for node objects; strong refs stop id() reuse.
        self._obj_ids = {}
        self._obj_keep = []
        # Frames of setup helpers (functions named _like_this) run untraced,
        # together with everything they call.
        self._quiet = []
        # Input and output plumbing (view["io"], worked out by the registry from
        # the C++: cin/cout lines in main and print helpers) runs without being
        # drawn, so the trace shows only the algorithm. When drawing resumes,
        # the state is the new baseline: what was read in is not a "write".
        io = (self.view or {}).get('io') or {}
        self._io_lines = set(io.get('lines', ()))
        self._io_deep = set(io.get('deep', ()))  # their calls run undrawn too (filling a structure from the input)
        self._io_funcs = set(io.get('funcs', ()))
        self._in_io = False
        self._step_extras = None
        # Caller lines waiting for their call to return (view traces only).
        self._open_calls = []
        self.code_str = code_str
        self.input_data = copy.deepcopy(input_data)
        self.steps = []
        self.step_index = 0
        self.comparisons = 0
        self.swaps = 0
        self.prev_arr = copy.deepcopy(input_data)
        # The view type of the last recorded step. A change of view (e.g. the
        # locals snapshot giving way to the array once `arr` exists) is not a
        # write, so writes are only counted between steps of the same type.
        self.prev_type = None
        self._prelude_lines = _compute_prelude_lines(code_str)
        self._in_prelude = False
        self.call_stack = []
        self._last_hull_raw = None
        self._last_pts_raw = None
        self._last_result_raw = None
        self.record_steps = record_steps
        self.max_steps = max_steps
        self.truncated = False
        self._line_events = 0
        self.pending_step = None

    # ─── Explicit views ──────────────────────────────────────────────────────

    @staticmethod
    def _user_frames(frame):
        """The algorithm's own frames, innermost first."""
        f = frame
        while f is not None:
            if f.f_code.co_filename == '<string>':
                yield f
            f = f.f_back

    def _resolve(self, expr, frame):
        """(found, value) of an expression in the innermost algorithm frame
        where it evaluates, so `curr` or `self.head` is found wherever it lives."""
        if not expr or frame is None:
            return False, None
        frames = list(self._user_frames(frame))
        if expr.startswith('^'):
            # "^root": the outermost frame's root (the whole tree, not the
            # subtree a recursive call is looking at).
            expr, frames = expr[1:], frames[::-1]
        for f in frames:
            try:
                return True, eval(expr, f.f_globals, f.f_locals)
            except Exception:
                continue
        return False, None

    def _first(self, exprs, frame):
        for e in ([exprs] if isinstance(exprs, str) else (exprs or [])):
            ok, val = self._resolve(e, frame)
            if ok:
                return True, val
        return False, None

    def _nid(self, obj):
        k = id(obj)
        if k not in self._obj_ids:
            self._obj_ids[k] = len(self._obj_ids) + 1
            self._obj_keep.append(obj)
        return self._obj_ids[k]

    @staticmethod
    def _pointer_specs(spec):
        """Pointer specs are "name" or [label, expr] or [label, [expr, ...]]."""
        for p in spec or []:
            if isinstance(p, (list, tuple)):
                yield p[0], p[1]
            else:
                yield p, p

    def _held_nodes(self, frame, is_node):
        """Every node some running call still holds in a local: recursive
        list and tree code keeps pieces in outer frames, and they must not
        vanish from the picture while they wait."""
        out = []
        for f in self._user_frames(frame):
            try:
                vals = list(f.f_locals.values())
            except Exception:
                continue
            out.extend(x for x in vals if is_node(x))
        return out

    def _node_pointers(self, v, frame, is_node):
        pointers, roots = {}, []
        for label, expr in self._pointer_specs(v.get('pointers')):
            ok, p = self._first(expr, frame)
            if not ok:
                continue
            if is_node(p):
                pointers[label] = self._nid(p)
                roots.append(p)
            elif p is None:
                pointers[label] = None
        return pointers, roots

    def _index_pointers(self, v, frame):
        pointers = {}
        for label, expr in self._pointer_specs(v.get('pointers')):
            ok, p = self._first(expr, frame)
            if ok and isinstance(p, int) and not isinstance(p, bool):
                pointers[label] = p
            elif ok and isinstance(p, (list, tuple)) and len(p) == 2 and all(isinstance(x, int) for x in p):
                pointers[label] = list(p)
        return pointers

    def _extras(self, v, frame):
        out = []
        for it in v.get('extras', []):
            if it.get('expr') == '@calls':
                out.append({'label': it.get('label', 'calls'), 'values': self._call_chain(frame), 'kind': 'list'})
                continue
            ok, val = self._first(it.get('expr'), frame)
            if ok:
                out.append({'label': it.get('label', it.get('expr')), 'values': self._seq(val, it), 'kind': it.get('kind', 'list')})
        return out

    def _seq(self, val, spec=None):
        """A container's items as plain values: lists, deques, strings, or a
        chain of nodes (a stack or queue built on a linked list)."""
        spec = spec or {}
        if val is None:
            return None
        if spec.get('kind') == 'value':
            return _plain(val)
        nf = spec.get('next', 'next')
        if hasattr(val, nf) and not isinstance(val, (list, tuple, str, dict)):
            out, n, seen = [], val, set()
            while n is not None and id(n) not in seen and len(out) < _MAX_NODES:
                seen.add(id(n))
                out.append(_plain(getattr(n, spec.get('val', 'val'), None)))
                n = getattr(n, nf, None)
            return out
        if isinstance(val, str):
            return val if spec.get('kind') == 'text' else list(val)
        if isinstance(val, (list, tuple)) or type(val).__name__ == 'deque':
            return [self._disp(x) for x in val]
        return _plain(val)

    def _disp(self, x):
        """An item of a container as shown: a node by its value, a pair
        (node, level) element-wise, None as NULL (BFS level markers)."""
        if x is None:
            return 'NULL'
        if isinstance(x, (list, tuple)):
            return [self._disp(e) for e in x]
        if not isinstance(x, (int, float, str, bool, dict)):
            for f in ('data', 'val', 'key'):
                if hasattr(x, f):
                    return _plain(getattr(x, f))
        return _plain(x)

    def _view_linked_list(self, v, frame):
        vf, nf, pf = v.get('val', 'val'), v.get('next', 'next'), v.get('prev', 'prev')
        doubly = bool(v.get('doubly'))
        is_node = lambda x: x is not None and not isinstance(x, (int, float, str, bool, list, tuple, dict)) and hasattr(x, nf)
        _, head = self._first(v.get('head', 'head'), frame)
        pointers, roots = self._node_pointers(v, frame, is_node)
        if is_node(head):
            roots.insert(0, head)
        roots += self._held_nodes(frame, is_node)
        # nodes is keyed by id, so a different traversal order (a pointer
        # moved) is not mistaken for a change to the list.
        nodes, nxt, prv, seen, queue = {}, {}, {}, set(), list(roots)
        while queue and len(nodes) < _MAX_NODES:
            n = queue.pop(0)
            i = self._nid(n)
            if i in seen:
                continue
            seen.add(i)
            nodes[str(i)] = _plain(getattr(n, vf, None))
            nx = getattr(n, nf, None)
            nxt[str(i)] = self._nid(nx) if is_node(nx) else None
            if is_node(nx):
                queue.insert(0, nx)  # depth-first along next keeps chain order
            if doubly:
                pv = getattr(n, pf, None)
                prv[str(i)] = self._nid(pv) if is_node(pv) else None
                if is_node(pv):
                    queue.append(pv)
        state = {'nodes': nodes, 'next': nxt, 'head': self._nid(head) if is_node(head) else None, 'pointers': pointers}
        if doubly:
            state['prev'] = prv
        if v.get('circular'):
            state['circular'] = True
        if v.get('layout'):
            state['layout'] = v['layout']
        return state

    def _view_tree(self, v, frame):
        vf, lf, rf, hf = v.get('val', 'val'), v.get('left', 'left'), v.get('right', 'right'), v.get('height')
        is_node = lambda x: x is not None and not isinstance(x, (int, float, str, bool, list, tuple, dict)) and hasattr(x, lf) and hasattr(x, rf)
        _, root = self._first(v.get('root', 'root'), frame)
        pointers, roots = self._node_pointers(v, frame, is_node)
        if is_node(root):
            roots.insert(0, root)
        roots += self._held_nodes(frame, is_node)
        nodes, stack = {}, list(reversed(roots))
        while stack and len(nodes) < _MAX_NODES:
            n = stack.pop()
            i = self._nid(n)
            if str(i) in nodes:
                continue
            l, r = getattr(n, lf, None), getattr(n, rf, None)
            d = {'val': _plain(getattr(n, vf, None)),
                 'left': self._nid(l) if is_node(l) else None,
                 'right': self._nid(r) if is_node(r) else None}
            if hf:
                d['h'] = _plain(getattr(n, hf, None))
            nodes[str(i)] = d
            for c in (r, l):
                if is_node(c):
                    stack.append(c)
        return {'nodes': nodes, 'root': self._nid(root) if is_node(root) else None, 'pointers': pointers}

    def _call_chain(self, frame):
        """The live recursion as 'f(a,b)' strings, outermost first (execute
        excluded): a stack drawn straight from the running frames."""
        out = []
        for f in reversed(list(self._user_frames(frame))):
            code = f.f_code
            if code.co_name in ('execute', '<module>') or code.co_name.startswith('_'):
                continue
            # Whole arrays, boards and maps are drawn on the stage already; in a call chip they
            # only push the numbers that change (indices, depth) out of sight.
            args = ','.join('[…]' if isinstance(x, list) else '{…}' if isinstance(x, (dict, set)) else self._words(x)
                            for x in (f.f_locals.get(a) for a in code.co_varnames[:code.co_argcount]))
            out.append(f'{code.co_name}({args})')
        return out

    def _view_containers(self, v, frame):
        items = []
        for it in v.get('items', []):
            if it.get('expr') == '@calls':
                items.append({'label': it.get('label', 'calls'), 'kind': it.get('kind', 'stack'), 'values': self._call_chain(frame)})
                continue
            ok, val = self._first(it.get('expr'), frame)
            values = self._seq(val, it) if ok else None
            if ok and it.get('size') and isinstance(values, list):
                okn, size = self._first(it['size'], frame)
                if okn and isinstance(size, int):
                    values = values[:max(0, size)]
            item = {'label': it.get('label', it.get('expr')), 'kind': it.get('kind', 'list'), 'values': values}
            if it.get('at'):
                oka, at = self._first(it['at'], frame)
                if oka and isinstance(at, int) and not isinstance(at, bool):
                    item['at'] = at
            items.append(item)
        return {'items': items}

    def _view_hash_table(self, v, frame):
        vf, nf = v.get('val', 'val'), v.get('next', 'next')
        fields = vf if isinstance(vf, (list, tuple)) else [vf]
        is_node = lambda x: x is not None and not isinstance(x, (int, float, str, bool, list, tuple, dict)) and hasattr(x, nf)
        _, table = self._first(v.get('table', 'table'), frame)
        pointers, _ = self._node_pointers(v, frame, is_node)
        buckets = []
        for b in (table or [])[:64]:
            chain = []
            if isinstance(b, (list, tuple)):
                chain = [{'id': None, 'val': _plain(x)} for x in b]
            else:
                n, seen = b, set()
                while is_node(n) and id(n) not in seen and len(chain) < 24:
                    seen.add(id(n))
                    val = [_plain(getattr(n, f, None)) for f in fields]
                    chain.append({'id': self._nid(n), 'val': val[0] if len(val) == 1 else val})
                    n = getattr(n, nf, None)
            buckets.append(chain)
        return {'buckets': buckets, 'pointers': pointers}

    def _view_graph(self, v, frame):
        _, adj = self._first(v.get('adj'), frame)
        edges = {}
        if isinstance(adj, dict):
            for u, nbrs in adj.items():
                row = edges.setdefault(str(u), {})
                for x in (nbrs.items() if isinstance(nbrs, dict) else nbrs):
                    to, w = (x[0], x[1]) if isinstance(x, (list, tuple)) else (x, 1)
                    row[str(to)] = _plain(w)
        elif isinstance(adj, (list, tuple)):
            matrix = v.get('matrix')
            for u, nbrs in enumerate(adj):
                if u < v.get('base', 0):
                    continue  # a 1-indexed adjacency list leaves slot 0 unused
                row = edges.setdefault(str(u), {})
                if matrix:
                    for to, w in enumerate(nbrs):
                        if w and not (isinstance(w, float) and math.isinf(w)) and w != v.get('no_edge', 0):
                            row[str(to)] = _plain(w)
                    continue
                for x in nbrs:
                    to, w = (x[0], x[1]) if isinstance(x, (list, tuple)) else (x, 1)
                    row[str(to)] = _plain(w)
        okl, elist = self._first(v.get('edge_list'), frame)
        if okl and isinstance(elist, (list, tuple)):
            ef = v.get('edge_fields', ['u', 'v', 'w'])
            for e in elist:
                if isinstance(e, (list, tuple)):
                    a, b, w = (list(e) + [1])[:3]
                else:
                    a, b = getattr(e, ef[0], None), getattr(e, ef[1], None)
                    w = getattr(e, ef[2], 1) if len(ef) > 2 else 1
                edges.setdefault(str(a), {})[str(b)] = _plain(w)
                edges.setdefault(str(b), {})
        okn, n = self._first(v.get('n'), frame)
        if okn and isinstance(n, int):
            for i in range(v.get('base', 0), n + v.get('base', 0)):
                edges.setdefault(str(i), {})

        def as_ids(expr):
            ok, val = self._first(expr, frame)
            if not ok or val is None:
                return []
            if isinstance(val, (list, tuple)) and val and all(isinstance(b, bool) for b in val):
                return [str(i) for i, b in enumerate(val) if b]
            if isinstance(val, dict):
                return [str(k) for k, b in val.items() if b]
            return [str(x) for x in val] if hasattr(val, '__iter__') and not isinstance(val, str) else []

        nodes = {}
        okd, dist = self._first(v.get('dist'), frame)
        if okd and isinstance(dist, (list, tuple)):
            nodes = {str(i): _plain(d) for i, d in enumerate(dist)}
        elif okd and isinstance(dist, dict):
            nodes = {str(k): _plain(d) for k, d in dist.items()}
        if nodes and v.get('n') and okn and isinstance(n, int):
            base = v.get('base', 0)
            nodes = {k: d for k, d in nodes.items() if base <= int(k) < n + base} if all(k.lstrip('-').isdigit() for k in nodes) else nodes
        state = {'edges': edges, 'visited': as_ids(v.get('visited')), 'path': as_ids(v.get('path')),
                 'result': as_ids(v.get('result')), 'directed': bool(v.get('directed'))}
        if nodes:
            state['nodes'] = nodes
        okc, colors = self._first(v.get('colors'), frame)
        if okc and isinstance(colors, (list, tuple)):
            # Graph colouring: node -> colour number (0 = uncoloured), as GraphView reads it.
            state['color'] = {str(i): _plain(c) for i, c in enumerate(colors)}
        return state

    def _view_grid(self, v, frame):
        _, grid = self._first(v.get('grid', 'grid'), frame)
        okn, rows = self._first(v.get('rows'), frame)
        okm, cols = self._first(v.get('cols'), frame)
        cells = []
        for r, row in enumerate(grid or []):
            if okn and isinstance(rows, int) and r >= rows:
                break
            line = list(row) if isinstance(row, str) else [_plain(x) for x in row]
            if okm and isinstance(cols, int):
                line = line[:cols]
            cells.append(line)

        def plane(expr, kind):
            ok, val = self._first(expr, frame)
            if not ok or not isinstance(val, (list, tuple)):
                return None
            out = []
            for r in range(len(cells)):
                src = val[r] if r < len(val) else []
                line = []
                for c in range(len(cells[r])):
                    x = src[c] if c < len(src) else None
                    if kind == 'bool':
                        line.append(bool(x))
                    else:
                        bad = x is None or (isinstance(x, float) and math.isinf(x)) or x == v.get('unset', -1)
                        line.append(None if bad else _plain(x))
                out.append(line)
            return out

        state = {'cells': cells, 'visited': plane(v.get('visited'), 'bool'), 'nums': plane(v.get('nums'), 'num'),
                 'walls': v.get('walls', ['#'])}
        okp, path = self._first(v.get('path'), frame)
        if okp and isinstance(path, (list, tuple)):
            state['path'] = [list(p) for p in path if isinstance(p, (list, tuple)) and len(p) == 2]
        return state

    def _view_target(self, frame, local_vars):
        """(state, type, pointers) for an explicit view. Pointers are index
        pointers for arrays; node views carry theirs inside the state."""
        v, t = self.view, self.view['type']
        self._step_extras = None
        pointers = {}
        if t == 'linked_list':
            state = self._view_linked_list(v, frame)
        elif t == 'binary_tree':
            state = self._view_tree(v, frame)
        elif t == 'containers':
            state = self._view_containers(v, frame)
            pointers = self._index_pointers(v, frame)
        elif t == 'hash_table':
            state = self._view_hash_table(v, frame)
        elif t == 'graph':
            state = self._view_graph(v, frame)
            pointers = self._index_pointers(v, frame)
        elif t == 'grid':
            state = self._view_grid(v, frame)
            pointers = self._index_pointers(v, frame)
        else:  # 1d_array / 2d_matrix / heap_tree
            ok, arr = self._first(v.get('expr', 'arr'), frame)
            state = _plain(arr) if ok else None
            if ok and v.get('size') and isinstance(state, list):
                oks, size = self._first(v['size'], frame)
                if oks and isinstance(size, int):
                    state = state[:max(0, size)]
            pointers = self._index_pointers(v, frame)
        if v.get('extras'):
            # Views that draw their own extras keep them in the state; arrays,
            # tables, heaps and graphs get them on the step (drawn by the player).
            extras = self._extras(v, frame)
            if isinstance(state, dict) and t in ('linked_list', 'binary_tree', 'containers', 'hash_table', 'grid'):
                state['extras'] = extras
            else:
                self._step_extras = extras
        if isinstance(state, dict) and v.get('live'):
            state['live'] = v['live']
        return state, t, pointers

    def _say(self, template, frame):
        """Fills {expr} placeholders from the frame: nodes read as their value,
        None as null, booleans as true/false (the C++ reading)."""
        out, i = [], 0
        while i < len(template):
            j = template.find('{', i)
            if j == -1:
                out.append(template[i:])
                break
            k = template.find('}', j)
            if k == -1:
                out.append(template[i:])
                break
            out.append(template[i:j])
            ok, val = self._resolve(template[j + 1:k], frame)
            out.append(self._words(val) if ok else '⟨?⟩')
            i = k + 1
        return ''.join(out)

    def _output_words(self, val):
        """The final step's sentence: what the program prints. Objects (a list
        or tree root) are left to the drawing."""
        if isinstance(val, (list, tuple)) and all(isinstance(x, (int, float, str, bool, list, tuple)) for x in val):
            if not val:
                return 'Output: nothing'
            if all(isinstance(x, str) for x in val):
                shown = ' · '.join(x if x else '(blank line)' for x in val[:6])
                return 'Output: ' + shown + (' · …' if len(val) > 6 else '')
            return 'Output: ' + self._words(val)
        if isinstance(val, (int, float, str, bool)):
            return f'Output: {self._words(val)}'
        return 'Finished: the final structure is drawn above.'

    def _words(self, val):
        if val is None:
            return 'null'
        if isinstance(val, bool):
            return 'true' if val else 'false'
        if isinstance(val, float):
            if math.isinf(val):
                return '∞' if val > 0 else '−∞'
            return str(int(val)) if val.is_integer() else f'{val:g}'
        if isinstance(val, (int, str)):
            return str(val)
        for f in ('val', 'data', 'key'):
            if hasattr(val, f) and not isinstance(val, (list, tuple, dict)):
                return self._words(getattr(val, f))
        if isinstance(val, (list, tuple)) or hasattr(val, '__iter__'):
            try:
                items = list(val)
            except Exception:
                return str(val)
            return '[' + ', '.join(self._words(x) for x in items[:12]) + (', …' if len(items) > 12 else '') + ']'
        return str(val)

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
            elif self.view:
                # Node pointers and containers matter in the data-structure
                # traces: show a node as "→ value", null as None, a deque as a list.
                if v is None:
                    clean_locals[k] = None
                elif isinstance(v, (list, tuple)) or type(v).__name__ == 'deque':
                    clean_locals[k] = _plain(list(v))
                elif any(hasattr(v, f) for f in ('next', 'left', 'right')) and not callable(v):
                    for f in ('val', 'data', 'key'):
                        if hasattr(v, f):
                            clean_locals[k] = f"→ {self._words(getattr(v, f))}"
                            break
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

        # Finalize with the frame that ran the pending line, not whichever
        # frame raised the next event: after a call line that is the callee,
        # whose locals and stack would be pinned on the caller's step.
        own_frame = self.pending_step.get('frame') or frame
        try:
            local_vars = own_frame.f_locals if own_frame is not None else self.pending_step.get('locals_before', {})
        except Exception:
            local_vars = self.pending_step.get('locals_before', {})
        depth = self.pending_step.get('depth', len(self.call_stack))
        stack_snapshot = self.call_stack[:depth] if depth else list(self.call_stack)
        if stack_snapshot and own_frame is not None:
            stack_snapshot = stack_snapshot[:-1] + [{**stack_snapshot[-1], "locals": self._extract_locals(local_vars)}]
        if self.view:
            self._finalize_view(own_frame, local_vars, stack_snapshot)
            return
        target_val, data_type = self._extract_target(local_vars)

        # Pointers are read after the line ran, matching array_state; keep the
        # comparison roles the line event derived (left/right/min_idx).
        pointers = self._extract_pointers(local_vars)
        for role in ('left', 'right', 'min_idx'):
            if role in self.pending_step['pointers']:
                pointers[role] = self.pending_step['pointers'][role]

        target_copy = copy.deepcopy(_sanitize_inf(target_val))
        swap_happened = False
        desc = self.pending_step.get('desc')
        line_no = self.pending_step['line_no']
        line_code = self.pending_step['line_code']

        # Detect writes that happened when the pending line executed. Only a
        # content change within the same view counts; a view switch is not.
        changed = str(target_copy) != str(self.prev_arr)
        same_view = data_type == self.prev_type
        if changed and same_view and data_type in _COUNTED_TYPES:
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
                desc = f"Updated the {_TYPE_LABELS.get(data_type, 'state')}"

        if not desc:
            if stack_snapshot and line_code != "Executing":
                fn = stack_snapshot[-1]
                desc = f"L{line_no} [{fn['func_name']}]: {line_code}"
            else:
                desc = f"L{line_no}: {line_code}"

        if self.record_steps:
            self.steps.append({
                "step_index": self.step_index,
                "array_state": target_copy,
                "data_type": data_type,
                "pointers": pointers,
                "comparisons": self.comparisons,
                "swaps": self.swaps,
                "description": desc,
                "line_no": line_no,
                "call_stack": copy.deepcopy(stack_snapshot)
            })
            self.step_index += 1

        self.prev_arr = copy.deepcopy(target_copy)
        self.prev_type = data_type
        self.pending_step = None

    def _finalize_view(self, own_frame, local_vars, stack_snapshot):
        """Records the pending step for an algorithm with an explicit view."""
        line_no = self.pending_step['line_no']
        line_code = self.pending_step['line_code']
        if own_frame is not None:
            target_val, data_type, pointers = self._view_target(own_frame, local_vars)
        else:
            target_val, data_type, pointers = copy.deepcopy(self.prev_arr), self.prev_type, {}
        target_copy = copy.deepcopy(target_val)
        content = ({k: x for k, x in target_copy.items() if k not in ('pointers', 'extras')}
                   if isinstance(target_copy, dict) else target_copy)
        prev_content = ({k: x for k, x in self.prev_arr.items() if k not in ('pointers', 'extras')}
                        if isinstance(self.prev_arr, dict) else self.prev_arr)
        wrote = data_type == self.prev_type and content != prev_content and data_type in _COUNTED_TYPES
        if wrote:
            self.swaps += 1

        desc = None
        template = self.narration.get(line_no)
        if template and own_frame is not None:
            try:
                if isinstance(template, dict):
                    # {"output": expr}: the program's final answer, read as it would print.
                    ok, val = self._resolve(template['output'], own_frame)
                    template = None
                    desc = self._output_words(val) if ok else None
                elif isinstance(template, (list, tuple)):
                    # [condition, sentence if true, sentence if false]
                    ok, cond = self._resolve(template[0], own_frame)
                    template = template[1] if ok and cond else template[2]
                if template:
                    desc = self._say(template, own_frame)
                elif not isinstance(self.narration.get(line_no), dict):
                    desc = None
            except Exception:
                desc = None
            # Recorded as the call goes out, an assignment has not happened
            # yet: its sentence (about the result) waits for the completion step.
            if desc and self.pending_step.get('at_call') and ('⟨?⟩' in desc or _ASSIGNS_CALL.match(line_code)):
                desc = None
        if not desc and wrote:
            desc = f"Updated the {_TYPE_LABELS.get(data_type, 'state')}"
        if not desc:
            fn = stack_snapshot[-1]['func_name'] if stack_snapshot else ''
            desc = f"L{line_no} [{fn}]: {line_code}" if fn else f"L{line_no}: {line_code}"

        if self.record_steps:
            step = {
                "step_index": self.step_index,
                "array_state": target_copy,
                "data_type": data_type,
                "pointers": pointers,
                "comparisons": self.comparisons,
                "swaps": self.swaps,
                "description": desc,
                "line_no": line_no,
                "call_stack": copy.deepcopy(stack_snapshot)
            }
            if own_frame is not None and getattr(self, '_step_extras', None) is not None:
                step["extras"] = copy.deepcopy(self._step_extras)
            self.steps.append(step)
            self.step_index += 1
        self.prev_arr = target_copy
        self.prev_type = data_type
        self.pending_step = None

    @staticmethod
    def _extract_pointers(local_vars):
        pointers = {}
        for p in ['i', 'j', 'w', 'k', 'c', 'left', 'right', 'low', 'high', 'pi', 'mid', 'u', 'v', 'row', 'col', 'largest', 'l', 'r', 'm', 'n']:
            if p in local_vars and isinstance(local_vars[p], (int, tuple)) and not isinstance(local_vars[p], bool):
                pointers[p] = local_vars[p]

        # l, r, m aliases for divide & conquer
        if isinstance(local_vars.get('l'), int):
            pointers['low'] = local_vars['l']
        if isinstance(local_vars.get('r'), int):
            pointers['high'] = local_vars['r']
        if isinstance(local_vars.get('m'), int):
            pointers['mid'] = local_vars['m']

        # String-keyed graph pointers
        for p in ['node', 'neighbor', 'current', 'start', 'u', 'v', 'nbr']:
            if isinstance(local_vars.get(p), str):
                pointers[p] = local_vars[p]
        return pointers

    def _rebase(self, frame):
        """Adopt the frame's current state as the baseline without recording
        a step, so the prelude's assignments are not counted as writes."""
        if self.view:
            state, t, _ = self._view_target(frame, frame.f_locals)
            self.prev_arr = copy.deepcopy(state)
            self.prev_type = t
            return
        target_val, data_type = self._extract_target(frame.f_locals)
        try:
            self.prev_arr = copy.deepcopy(_sanitize_inf(target_val))
        except Exception:
            self.prev_arr = None
        self.prev_type = data_type

    def trace_calls_and_lines(self, frame, event, arg):
        func_name = frame.f_code.co_name

        if self._quiet:
            if event == 'return' and frame is self._quiet[-1]:
                self._quiet.pop()
            return self.trace_calls_and_lines
        if event == 'call' and frame.f_code.co_filename == '<string>' and (
                (func_name.startswith('_') and not func_name.startswith('__')) or func_name in self._io_funcs
                or (self._io_deep and frame.f_back is not None and frame.f_back.f_code.co_filename == '<string>'
                    and frame.f_back.f_lineno in self._io_deep)):
            self._quiet.append(frame)
            return self.trace_calls_and_lines
        
        # Filter out builtins/internals
        if func_name.startswith('<') or func_name in ['__init__', 'run']:
            return self.trace_calls_and_lines

        if event == 'call':
            if self.view and self.pending_step and self.pending_step.get('frame') is frame.f_back:
                # The caller's line is calling out. If it assigns the result
                # (x = f(...), node.left = insert(...)), its effect only exists
                # after the call returns: remember to record it again then.
                p = self.pending_step
                if p.get('completion'):
                    self.pending_step = None  # still mid-line (a second call on it)
                    self._open_calls.append(p)
                else:
                    p['at_call'] = True
                    if _ASSIGNS_CALL.match(p['line_code']):
                        self._open_calls.append(p)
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
            if self.view and self._open_calls and self._open_calls[-1].get('frame') is frame.f_back:
                p = self._open_calls.pop()
                self.pending_step = {
                    'line_no': p['line_no'], 'line_code': p['line_code'], 'pointers': {}, 'desc': None,
                    'frame': p['frame'], 'depth': len(self.call_stack), 'locals_before': {},
                    'completion': True,
                }
            return self.trace_calls_and_lines

        if event == 'line':
            self._line_events += 1
            if self._line_events > self.max_steps:
                self.truncated = True
                # Finalize the last step while its frame still holds the full
                # state; run()'s fallback only has the flattened locals copy.
                self._finalize_pending(frame)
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

            # Skip execute()'s input-unpacking prelude entirely; once the
            # first real line arrives, rebase on the unpacked state.
            if func_name == 'execute' and line_no in self._prelude_lines:
                self._in_prelude = True
                return self.trace_calls_and_lines
            if self._in_prelude:
                self._in_prelude = False
                self._rebase(frame)
            if line_no in self._io_lines and frame.f_code.co_filename == '<string>':
                self._in_io = True
                return self.trace_calls_and_lines
            if self._in_io:
                self._in_io = False
                self._rebase(frame)
            lines = self.code_str.split('\n')
            if 0 < line_no <= len(lines):
                line_code = lines[line_no - 1].strip()
            else:
                line_code = "Executing"

            if "<" in line_code or ">" in line_code or "==" in line_code or "!=" in line_code:
                self.comparisons += 1
            elif self.view and (" is None" in line_code or " is not None" in line_code):
                # A null test (head == NULL in the C++) is a comparison too.
                self.comparisons += 1

            pointers = self._extract_pointers(local_vars)

            # High-accuracy comparison description and pointers
            desc = None
            fn_name = self.call_stack[-1]['func_name'] if self.call_stack else ''

            # Only a flat 1D array has a "mid element"; in a DP trace `m` is a
            # length (m = len(s1)) and prev_arr is a table, not a sub-array.
            is_flat_array = (
                self.prev_type == '1d_array' and isinstance(self.prev_arr, list)
                and bool(self.prev_arr) and not isinstance(self.prev_arr[0], list)
            )

            if ('mid' in pointers or 'm' in pointers) and is_flat_array:
                m_idx = pointers.get('mid', pointers.get('m'))
                target_val = local_vars.get('target', '')
                m_val = self.prev_arr[m_idx] if isinstance(m_idx, int) and 0 <= m_idx < len(self.prev_arr) else ""
                low_val = pointers.get('low', pointers.get('l', pointers.get('left', '')))
                high_val = pointers.get('high', pointers.get('r', pointers.get('right', '')))
                # merge(), not merge_sort(): the split phase must not be narrated as merging.
                if 'merge' in fn_name.lower() and 'sort' not in fn_name.lower():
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
                    if isinstance(idx, int) and 0 <= idx < len(self.prev_arr):
                        desc = f"Checking arr[{idx}]={self.prev_arr[idx]} vs target {target_val}"

            # Edge relaxations compare too (dist[u] + w < dist[v]); when no
            # sorting/search case claimed the line, describe the edge.
            if desc is None and 'u' in local_vars and 'v' in local_vars:
                u_val, v_val = local_vars['u'], local_vars['v']
                w_val = f" (weight {local_vars['w']})" if 'w' in local_vars else ""
                desc = f"Visiting edge {u_val} -> {v_val}{w_val}"
            elif desc is None and 'row' in local_vars and 'col' in local_vars:
                desc = f"Processing cell ({local_vars['row']}, {local_vars['col']})"

            self.pending_step = {
                'line_no': line_no,
                'line_code': line_code,
                'pointers': pointers,
                'desc': desc,
                'frame': frame,
                'depth': len(self.call_stack),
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
