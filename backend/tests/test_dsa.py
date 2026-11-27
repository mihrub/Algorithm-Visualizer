"""The data-structure set (app/registry/dsa): every entry loads, traces, maps
to real lines, computes the right answer, and agrees with the repository's
own C++ when compiled and run on the same input."""
import copy
import hashlib
import os
import re
import shutil
import subprocess
import tempfile

import pytest

from app.registry.algorithms import ALGORITHMS
from app.registry.dsa import DSA_ALGORITHMS, LOAD_ERRORS
from app.tracer.engine import Tracer
from dsa_cases import CASES

IDS = [e['id'] for e in DSA_ALGORITHMS]
BY_ID = {e['id']: e for e in DSA_ALGORITHMS}
GXX = shutil.which('g++')


def run_python(e, data):
    env = {}
    exec(e['code'], env)
    return env['execute'](copy.deepcopy(data))


def test_every_module_loads():
    assert not LOAD_ERRORS, '\n\n'.join(f'{k}:\n{v}' for k, v in LOAD_ERRORS.items())


def test_ids_unique_across_catalog():
    ids = [a['id'] for a in ALGORITHMS]
    assert len(ids) == len(set(ids))


def test_every_entry_has_a_check():
    missing = [i for i in IDS if i not in CASES]
    assert not missing, f'entries without a check in dsa_cases.py: {missing}'


@pytest.mark.parametrize('aid', IDS)
def test_traces_default_input(aid):
    e = BY_ID[aid]
    t = Tracer(e['code'], copy.deepcopy(e['default_input']), view=e['view'], narration=e['narration'])
    steps = t.run()
    assert steps, 'no steps recorded'
    assert not t.truncated, 'default input hits the step ceiling'
    types = {s['data_type'] for s in steps}
    assert types == {e['view']['type']}, types
    n_py = e['code'].count('\n')
    for s in steps:
        assert 1 <= s['line_no'] <= n_py
    # Narration never leaks a placeholder it could not fill.
    bad = [s['description'] for s in steps if '⟨?⟩' in s['description']]
    assert not bad, bad[:3]


@pytest.mark.parametrize('aid', IDS)
def test_python_result(aid):
    case = CASES.get(aid, {})
    if 'expect' not in case:
        pytest.skip('no expected result')
    e = BY_ID[aid]
    res = run_python(e, case.get('input', e['default_input']))
    assert case['expect'](res)


def _binary(src, opt='-O1'):
    key = hashlib.sha1((src + opt).encode()).hexdigest()[:16]
    d = os.path.join(tempfile.gettempdir(), 'algobench-cpp')
    os.makedirs(d, exist_ok=True)
    exe = os.path.join(d, key + ('.exe' if os.name == 'nt' else ''))
    if not os.path.exists(exe):
        cpp = os.path.join(d, key + '.cpp')
        with open(cpp, 'w', encoding='utf-8') as f:
            f.write(src)
        r = subprocess.run([GXX, '-std=c++17', opt, '-w', cpp, '-o', exe], capture_output=True, text=True, timeout=120)
        assert r.returncode == 0, r.stderr[-2000:]
    return exe


@pytest.mark.skipif(GXX is None, reason='g++ not installed')
@pytest.mark.parametrize('aid', IDS)
def test_cpp_agrees(aid):
    case = CASES.get(aid, {})
    if 'cpp' not in case:
        pytest.skip('no C++ comparison for this entry')
    e = BY_ID[aid]
    data = case.get('input', e['default_input'])
    stdin = case.get('stdin', '')
    stdin = stdin(data) if callable(stdin) else stdin
    src = e['cpp_code']
    if 'cpp_main' in case:
        # Test-only: the file's main() is empty or hard-coded, so drive its
        # own functions on this input instead. The C++ shown is unchanged.
        lines = src.split('\n')
        at = max(i for i, l in enumerate(lines) if re.match(r'^\s*int\s+main\s*\(', l))
        src = '\n'.join(lines[:at]) + '\n' + case['cpp_main'](data) + '\n'
    r = subprocess.run([_binary(src, case.get('opt', '-O1'))], input=stdin, capture_output=True, text=True, timeout=20)
    assert r.returncode == 0, r.stderr
    res = run_python(e, data)
    assert case['cpp'](r.stdout, res), f'C++ printed:\n{r.stdout}'


@pytest.mark.parametrize('aid', [i for i in IDS if 'bench' in BY_ID[i]])
def test_benchmark_input_runs(aid):
    e = BY_ID[aid]
    n = e['bench_sizes'][0]
    t = Tracer(e['code'], e['bench'](n), record_steps=False, max_steps=40000, view=e['view'])
    t.run()
    assert t.comparisons + t.swaps + t._line_events > 0
