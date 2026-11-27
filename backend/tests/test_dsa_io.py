"""The trace shows the algorithm, not its input and output plumbing
(app/registry/dsa/__init__.py: _io_plan; app/tracer/engine.py: view["io"])."""
import ast
import copy
import re

import pytest

from app.registry.dsa import DSA_ALGORITHMS, entry
from app.tracer.engine import Tracer

IDS = [e['id'] for e in DSA_ALGORITHMS]
BY_ID = {e['id']: e for e in DSA_ALGORITHMS}
CIN = re.compile(r'\bcin\s*>>|\bgetline\s*\(|\bscanf\s*\(')


def _trace(e, data=None):
    return Tracer(e['code'], copy.deepcopy(e['default_input'] if data is None else data), view=e['view'], narration=e['narration']).run()


def _execute_lines(e):
    fn = next(n for n in ast.walk(ast.parse(e['code'])) if isinstance(n, ast.FunctionDef) and n.name == 'execute')
    return set(range(fn.lineno, fn.end_lineno + 1))


@pytest.mark.parametrize('aid', IDS)
def test_main_never_draws_its_input(aid):
    """(A program whose algorithm IS the reading, like building a tree from
    level-order input, draws it inside its own function, not in main.)"""
    e = BY_ID[aid]
    cpp = e['cpp_code'].split('\n')
    main = _execute_lines(e)
    for s in _trace(e):
        c = e['line_map'].get(s['line_no'])
        if c and s['line_no'] in main:
            assert not CIN.search(cpp[c - 1].split('//')[0]), f'step {s["step_index"]} draws an input line: {cpp[c - 1].strip()}'


@pytest.mark.parametrize('aid', IDS)
def test_last_step_says_what_came_out(aid):
    last = _trace(BY_ID[aid])[-1]['description']
    assert last.startswith(('Output:', 'Finished')) or not last.startswith('L'), last


# A small program: read n numbers, print them, sum them in total(), print the sum.
CPP = '''
#include<iostream>
using namespace std;
int total(int arr[], int n){
    int s = 0;
    for(int i = 0; i<n; i++){
        s += arr[i];
    }
    return s;
}
void print(int arr[], int n){
    for(int i = 0; i<n; i++) cout << arr[i] << " ";
}
int main(){
    int n;
    cin >> n;
    int arr[n];
    for(int i = 0; i<n; i++){
        cin >> arr[i];
    }
    print(arr, n);
    int s = total(arr, n);
    cout << s << endl;
    return 0;
}
'''

PY = '''
    out = []


    def total(arr, n):
        s = 0                         # @c 4
        for i in range(n):            # @c 5
            s += arr[i]               # @c 6
        return s                      # @c 8


    def print_arr(arr, n):
        out.append(' '.join(map(str, arr)))   # @c 11


    def execute(params):
        values = params['values']
        n = len(values)               # @c 15
        arr = []                      # @c 16
        for x in values:              # @c 17
            arr.append(x)             # @c 18
        print_arr(arr, n)             # @c 20
        s = total(arr, n)             # @c 21
        out.append(s)                 # @c 22
        return out                    # @c 23
'''


def _demo(**kw):
    return entry(id='demo', name='Demo', category='Test', python=PY, pseudo='sum', desc=['d'], complexity=('1', '1', '1', '1'),
                 default_input={'values': [3, 1, 2]}, view={'type': '1d_array', 'expr': 'arr'}, cpp=CPP, **kw)


def _drawn(e):
    return {e['line_map'].get(s['line_no']) for s in _trace(e)}


def test_plan_keeps_only_the_algorithm():
    e = _demo()
    drawn = _drawn(e)
    assert {4, 5, 6, 8, 21} <= drawn                # total() and the call to it
    assert not drawn & {15, 16, 17, 18, 20, 22}     # reading, the read loop, both prints
    assert 23 in drawn                              # the final return: the "Output" step
    assert e['view']['io']['funcs'] == ['print_arr']


def test_plan_can_be_switched_off():
    assert {15, 17, 22} <= _drawn(_demo(io=False))


def test_final_step_states_the_output():
    assert _trace(_demo())[-1]['description'] == 'Output: [3 1 2, 6]'  # print_arr's line, then the total
