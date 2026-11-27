"""Every data-structure entry on random and edge-case inputs (tests/dsa_fuzz.py):
the Python mirror must give the right answer where an independent oracle
exists, and the repository's C++ (with AlgoBench's fixes) must agree with it."""
import copy
import random
import re
import subprocess

import pytest

from app.registry.dsa import DSA_ALGORITHMS
from dsa_cases import CASES
from dsa_fuzz import FUZZ
from test_dsa import GXX, _binary

IDS = [e['id'] for e in DSA_ALGORITHMS]
BY_ID = {e['id']: e for e in DSA_ALGORITHMS}
N_PY, N_CPP = 30, 6


def _inputs(aid, n):
    rnd = random.Random(sum(map(ord, aid)))
    return [FUZZ[aid]['gen'](rnd) for _ in range(n)]


def _run(e, data):
    env = {}
    exec(e['code'], env)
    return env['execute'](copy.deepcopy(data))


def test_every_entry_is_fuzzed():
    assert not [i for i in IDS if i not in FUZZ]


@pytest.mark.parametrize('aid', IDS)
def test_python_on_random_inputs(aid):
    oracle = FUZZ[aid].get('oracle')
    for data in _inputs(aid, N_PY):
        res = _run(BY_ID[aid], data)
        if oracle:
            assert oracle(data, res), f'wrong answer for {data}: {res!r}'


def _can_compare(case):
    return 'cpp' in case and (callable(case.get('stdin')) or 'cpp_main' in case)


@pytest.mark.skipif(GXX is None, reason='g++ not installed')
@pytest.mark.parametrize('aid', [i for i in IDS if _can_compare(CASES[i])])
def test_cpp_on_random_inputs(aid):
    e, case = BY_ID[aid], CASES[aid]
    for data in _inputs(aid, N_CPP):
        src = e['cpp_code']
        if 'cpp_main' in case:
            lines = src.split('\n')
            at = max(i for i, l in enumerate(lines) if re.match(r'^\s*int\s+main\s*\(', l))
            src = '\n'.join(lines[:at]) + '\n' + case['cpp_main'](data) + '\n'
        stdin = case['stdin'](data) if callable(case.get('stdin')) else ''
        r = subprocess.run([_binary(src, case.get('opt', '-O1'))], input=stdin, capture_output=True, text=True, timeout=20)
        assert r.returncode == 0, f'C++ crashed on {data}: {r.stderr[-300:]}'
        res = _run(e, data)
        assert case['cpp'](r.stdout, res), f'C++ and Python disagree on {data}:\nC++: {r.stdout[-400:]}\nPython: {res!r}'
