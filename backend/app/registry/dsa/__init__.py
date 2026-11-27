"""Algorithms from mihrub/Data-Structures-and-Algorithms, traced.

Each entry's Python mirrors one C++ file from that repository, statement for
statement, so the C++ tab can follow the trace line by line. The C++ shown is
the repository file (copied verbatim into ``cpp/``, with the edits in
``cpp_fixes.py`` applied).

The Python source carries its links as trailing annotations, which are
stripped before the code is shown or run:

    curr.next = prev        # @c 99 @p 6 @say Point {curr} back to {prev}
    while curr is not None: # @c 97 @p 4 @if curr => curr is {curr} | the loop ends

``@c`` is the C++ line, ``@p`` the pseudocode line, ``@say`` the sentence the
stage shows after the line runs ({expr} is read from the running frames), and
``@if cond => sentence | sentence`` picks a sentence by a condition.
Every link is checked against the real files when the registry loads.

The trace shows only the algorithm: the lines of main() that read input
(cin) or print output (cout), loops that do nothing else, the setup before the
last input is read, and print helpers run without being drawn (see _io_plan).
``@io`` on a line (or a def) forces it out of the drawing; ``@core`` keeps it in.
"""
import ast
import re
import textwrap
from pathlib import Path

CPP_DIR = Path(__file__).parent / 'cpp'
REPO = 'mihrub/Data-Structures-and-Algorithms'

_ANN = re.compile(r'\s+#\s*(@(?:c|p|say|if|io|core)\b.*)$')
# @c 42, or @c "snippet" (the one line containing it), or @c "snippet"#2 (its 2nd line)
_NUM = re.compile(r'@(c|p)\s+(\d+|"[^"]+"(?:#\d+)?)')


class RegistryError(ValueError):
    pass


def cpp_source(path: str, note: str = None):
    """The repository file with AlgoBench's adjustments applied (see cpp_fixes.py)
    and a trailing source line. Returns the text and a function that moves an
    original line number to where that line now is (an adjustment may add lines)."""
    from .cpp_fixes import CPP_FIXES
    lines = (CPP_DIR / path).read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n').rstrip('\n').split('\n')
    added = {}  # original line -> (lines added, whether they go before it)
    for line_no, old, new, _note in sorted(CPP_FIXES.get(path, []), key=lambda f: -f[0]):
        cur = lines[line_no - 1]
        if cur.count(old) != 1:
            raise RegistryError(f'{path}: adjustment for line {line_no} expects {old!r} once in {cur!r}')
        parts = cur.replace(old, new).split('\n')
        before = len(parts) > 1 and parts[-1].strip() == cur.strip()  # added above the original line
        lines[line_no - 1:line_no] = parts
        added[line_no] = (len(parts) - 1, before)

    def base(n):  # where line n lands, counting only lines added above it
        return n + sum(k for at, (k, _) in added.items() if n > at)

    def shift(n):  # where the original line n is now
        k, before = added.get(n, (0, False))
        return base(n) + (k if before else 0)
    tail = note or f'// Source: {REPO}/{path}'
    return '\n'.join(lines) + f'\n\n{tail}\n', shift


def _parse(python: str):
    src = textwrap.dedent(python).strip('\n')
    lines, cmap, pmap, say, flags = [], {}, {}, {}, {}
    for no, line in enumerate(src.split('\n'), 1):
        m = _ANN.search(line)
        if m:
            ann = m.group(1)
            line = line[:m.start()]
            head = ann.split('@say')[0].split('@if')[0]
            for kind, ref in _NUM.findall(head):
                (cmap if kind == 'c' else pmap)[no] = int(ref) if ref.isdigit() else ref
            for flag in ('io', 'core'):
                if re.search(rf'@{flag}\b', head):
                    flags[no] = flag
            if '@say' in ann:
                say[no] = ann.split('@say', 1)[1].strip()
            elif '@if' in ann:
                rest = ann.split('@if', 1)[1]
                if '=>' not in rest or '|' not in rest:
                    raise RegistryError(f'line {no}: @if needs "cond => true | false"')
                cond, texts = rest.split('=>', 1)
                yes, no_text = texts.split('|', 1)
                say[no] = [cond.strip(), yes.strip(), no_text.strip()]
        lines.append(line.rstrip())
    return '\n'.join(lines) + '\n', cmap, pmap, say, flags


_CPP_IN = re.compile(r'\bcin\s*>>|\bgetline\s*\(|\bscanf\s*\(')
_CPP_OUT = re.compile(r'\bcout\s*<<|\bprintf\s*\(|\bputs\s*\(')
_PRINT_FN = re.compile(r'^(print|display|show)\w*$|^(forward|reverse)_traverse$', re.I)
_CPP_PRINT_CALL = re.compile(r'\s*([\w.]+(\.|->))?(print|display|show)\w*\s*\(.*\)\s*;', re.I)


def _io_plan(code, cmap, cpp_text, flags):
    """Which Python lines and functions only move data in or out, judged by the
    C++ line each one mirrors. Returns (lines, deep lines, functions, final return):
    a deep line's calls run undrawn too (it fills a structure from the input).

    - a line of execute() (the mirror of main) whose C++ reads input or prints;
    - a loop or if in execute() that does nothing else (no call into the algorithm);
    - everything in execute() up to the last input read, unless the algorithm
      already started (so the first frame shows the structure as read in);
    - a call that only prints, and the print helpers themselves (print*, display*,
      *_traverse), unless marked @core.
    execute()'s final return always stays: it becomes the "Output" step."""
    tree = ast.parse(code)
    cpp_lines = cpp_text.split('\n')
    funcs = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.FunctionDef):
            funcs.setdefault(n.name, n)
    execute = funcs.get('execute')
    if execute is None:
        return set(), set(), set(), []
    named = {k for k in funcs if k != 'execute' and not k.startswith('_')}
    io_funcs = {k for k in named if (_PRINT_FN.match(k) or flags.get(funcs[k].lineno) == 'io')
                and flags.get(funcs[k].lineno) != 'core'}
    core_funcs = named - io_funcs
    quiet = set()
    shallow = set()  # quiet lines whose calls into the algorithm must still be drawn

    def cpp_kind(line):
        c = cmap.get(line)
        if not isinstance(c, int) or not 1 <= c <= len(cpp_lines):
            return None
        text = cpp_lines[c - 1].split('//')[0]
        if _CPP_IN.search(text):
            return 'in'
        if _CPP_OUT.search(text):
            return 'out'
        return 'outcall' if _CPP_PRINT_CALL.match(text) else None

    def cpp_loop_reads(line):
        """Whether the C++ loop this Python loop mirrors reads input in its body
        (for x in values: ... mirrors for(...){ cin >> x; ... })."""
        c = cmap.get(line)
        if not isinstance(c, int) or not re.match(r'\s*(for|while)\s*\(', cpp_lines[c - 1]):
            return False
        depth, opened, body = 0, False, []
        for text in cpp_lines[c - 1:]:
            code_part = text.split('//')[0]
            body.append(code_part)
            depth += code_part.count('{') - code_part.count('}')
            opened = opened or '{' in code_part
            if opened and depth <= 0:
                break
            if not opened and len(body) == 2:
                break  # a single-statement body
        return any(_CPP_IN.search(t) for t in body[1:] + [body[0].split(')', 1)[-1]])

    def calls(node):
        out = set()
        for n in ast.walk(node):
            if isinstance(n, ast.Call):
                f = n.func
                out.add(f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None)
        return out

    def stmt_lines(node):
        return {n.lineno for n in ast.walk(node) if isinstance(n, ast.stmt)}

    def kind(s):
        """Marks s's quiet lines. Returns (k, pure): k is 'in' / 'out' (it moves
        data in or out), 'core' (it runs the algorithm) or 'plain'; pure means
        every statement in it is input/output, so it goes entirely."""
        mine = stmt_lines(s)
        if flags.get(s.lineno) == 'io':
            quiet.update(mine)
            return 'in', True
        forced = any(flags.get(n) == 'core' for n in mine)
        own = cpp_kind(s.lineno)
        if own == 'outcall':  # the C++ calls a print helper: output, unless this line runs the algorithm
            own = None if isinstance(s, (ast.For, ast.While, ast.If)) or calls(s) & core_funcs else 'out'
        if isinstance(s, (ast.For, ast.While, ast.If)):
            kids = [kind(c) for c in s.body + s.orelse]
            head = s.iter if isinstance(s, ast.For) else s.test
            if forced or any(k == 'core' for k, _ in kids) or calls(head) & core_funcs:
                return 'core', False
            if isinstance(s, (ast.For, ast.While)) and cpp_loop_reads(s.lineno):
                quiet.update(mine)  # it fills a structure from the input
                return 'in', True
            ks = {k for k, _ in kids} | ({own} if own else set())
            if ks & {'in', 'out'}:
                pure = all(p for _, p in kids)
                if pure:
                    quiet.update(mine)  # a loop that only reads or only prints
                return ('in' if 'in' in ks else 'out'), pure
            return 'plain', False
        names = calls(s)
        if forced:
            return 'core', False
        if own:
            quiet.add(s.lineno)
            if names & core_funcs:
                shallow.add(s.lineno)  # cout << f(x): f is still drawn
                return 'core', False
            return own, True
        if names & io_funcs and not names & core_funcs:
            quiet.add(s.lineno)
            return 'out', True
        if s.lineno not in cmap and not isinstance(s, ast.Return) and not names & core_funcs:
            quiet.add(s.lineno)  # setup with no C++ line of its own: nothing to point at
        return ('core', False) if names & core_funcs else ('plain', False)

    kinds = [(s, kind(s)[0]) for s in execute.body]
    last_in = None
    for i, (s, k) in enumerate(kinds):
        if k == 'core':
            break
        if k == 'in':
            last_in = i
    if last_in is not None:
        for s, _ in kinds[:last_in + 1]:
            quiet.update(stmt_lines(s))
    # Every return from main (an early one too) ends the program: it stays, as the "Output" step.
    finals = [n for n in ast.walk(execute) if isinstance(n, ast.Return)]
    for r in finals:
        quiet.discard(r.lineno)
    return quiet, quiet - shallow, io_funcs, finals


def _locate(ref, text, id, what):
    """A line number as given, or the line a quoted snippet names: exactly one
    line may contain it, unless #n picks the n-th."""
    if isinstance(ref, int):
        return ref
    m = re.fullmatch(r'"([^"]+)"(?:#(\d+))?', ref)
    snippet, nth = m.group(1), int(m.group(2) or 0)
    hits = [i for i, line in enumerate(text.split('\n'), 1) if snippet in line]
    if nth:
        if len(hits) < nth:
            raise RegistryError(f'{id}: {what} snippet {snippet!r} has {len(hits)} matches, wanted #{nth}')
        return hits[nth - 1]
    if len(hits) != 1:
        raise RegistryError(f'{id}: {what} snippet {snippet!r} matches {len(hits)} lines, expected exactly 1')
    return hits[0]


def entry(*, id, name, category, python, pseudo, desc, complexity, default_input, view,
          source=None, cpp=None, cpp_note=None, bench=None, bench_sizes=None, io=True):
    """One registry entry. ``source`` is the repository path of the C++ file;
    ``cpp`` overrides it with text written for AlgoBench (said in ``cpp_note``).
    ``io=False`` draws main()'s input and output too: for programs whose
    algorithm is the printing itself (a traversal that prints each element)."""
    code, cmap, pmap, say, flags = _parse(python)
    pseudo_text = textwrap.dedent(pseudo).strip('\n') + '\n'
    if cpp is not None:
        cpp_text = textwrap.dedent(cpp).strip('\n') + '\n\n' + (cpp_note or '// Written for AlgoBench') + '\n'
        shift = lambda n: n  # noqa: E731
    else:
        cpp_text, shift = cpp_source(source)

    # Numbers name lines of the repository file; an edit that adds lines moves the ones after it.
    cmap = {py: shift(c) if isinstance(c, int) else c for py, c in cmap.items()}
    cmap = {py: _locate(c, cpp_text, id, 'C++') for py, c in cmap.items()}
    pmap = {py: _locate(p, pseudo_text, id, 'pseudocode') for py, p in pmap.items()}
    n_py = code.count('\n')
    n_cpp = cpp_text.count('\n')
    n_ps = pseudo_text.count('\n')
    for py, c in cmap.items():
        if not 1 <= c <= n_cpp:
            raise RegistryError(f'{id}: python line {py} maps to C++ line {c}, but the C++ has {n_cpp} lines')
    for py, p in pmap.items():
        if not 1 <= p <= n_ps:
            raise RegistryError(f'{id}: python line {py} maps to pseudocode line {p}, but it has {n_ps} lines')
    for py in list(cmap) + list(pmap) + list(say):
        if not 1 <= py <= n_py:
            raise RegistryError(f'{id}: annotation on python line {py} is outside the code')
    quiet, deep, io_funcs, finals = _io_plan(code, cmap, cpp_text, flags)
    if io and (quiet or io_funcs):
        view = {**view, 'io': {'lines': sorted(quiet), 'deep': sorted(deep), 'funcs': sorted(io_funcs)}}
    for final in finals:
        if final.value is not None and final.lineno not in say:
            # The last step says what the program prints (its printing is not drawn).
            say[final.lineno] = {'output': ast.get_source_segment(code, final.value)}
    best, avg, worst, space = complexity
    e = {
        'id': id,
        'name': name,
        'category': category,
        'time_complexity': {'best': best, 'avg': avg, 'worst': worst},
        'space_complexity': space,
        'code': code,
        'cpp_code': cpp_text,
        'pseudocode': pseudo_text,
        'line_map': cmap,
        'pseudo_line_map': pmap,
        'narration': say,
        'algorithm_desc': [f'{i}. {s}' for i, s in enumerate(desc, 1)],
        'default_input': default_input,
        'view': view,
        'source': source or 'AlgoBench',
    }
    if bench is not None:
        e['bench'] = bench
        e['bench_sizes'] = bench_sizes or [8, 16, 32, 64]
    return e


# Category modules, in catalog order. Each exposes ENTRIES.
MODULES = ['arrays_search_sort', 'linked_lists', 'stacks', 'queues', 'trees', 'heaps_hashing', 'divide_conquer', 'dp', 'graphs', 'backtracking_greedy']


# A module that fails to load is skipped (so a running server stays up) and
# its error kept here; the test suite fails while this is not empty.
LOAD_ERRORS = {}


def _collect():
    import importlib
    import traceback
    out = []
    for name in MODULES:
        try:
            out.extend(importlib.import_module(f'{__name__}.{name}').ENTRIES)
        except Exception:
            LOAD_ERRORS[name] = traceback.format_exc()
    ids = [e['id'] for e in out]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise RegistryError(f'duplicate ids: {sorted(dup)}')
    return out


DSA_ALGORITHMS = _collect()
