"""Per-entry checks for the data-structure set (app/registry/dsa).

Each case may have:
  input   the input to run (default: the entry's default_input)
  expect  fn(python_result) -> bool: the Python mirror computes the right thing
  stdin   str or fn(input) -> str: run the entry's C++ (the repository file)
          with this on stdin ...
  cpp     fn(stdout, python_result) -> bool: ... and its output must agree.
"""
import re


def lines(out):
    return [l.rstrip() for l in out.strip().splitlines()]


def ints(s):
    return [int(x) for x in re.findall(r'-?\d+', s)]


def ll_values(head):
    out, n, seen = [], head, set()
    while n is not None and id(n) not in seen:
        seen.add(id(n))
        out.append(n.data)
        n = n.next
    return out


def circular_values(head):
    out, n = [], head
    while n is not None:
        out.append(n.data)
        n = n.next
        if n is head:
            break
    return out


def inorder(n):
    return [] if n is None else inorder(n.left) + [n.data] + inorder(n.right)


def preorder(n):
    return [] if n is None else [n.data] + preorder(n.left) + preorder(n.right)


def level_order(root):
    out, q = [], [root] if root else []
    while q:
        n = q.pop(0)
        out.append(n.data)
        q += [c for c in (n.left, n.right) if c is not None]
    return out


def is_avl(n):
    def h(x):
        if x is None:
            return 0
        hl, hr = h(x.left), h(x.right)
        assert abs(hl - hr) <= 1, f'unbalanced at {x.data}'
        assert x.height == 1 + max(hl, hr), f'stale height at {x.data}'
        return 1 + max(hl, hr)
    h(n)
    vals = inorder(n)
    return vals == sorted(vals) and len(vals) == len(set(vals))


def hash_buckets(ht):
    out = []
    for head in ht.table:
        chain, n = [], head
        while n is not None:
            chain.append((n.data, n.key))
            n = n.next
        out.append(chain)
    return out


def cpp_hash_buckets(block):
    rows = re.findall(r'Index : (\d+)\n(.*)', block)
    return [[(int(d), k) for d, k in re.findall(r'\((-?\d+),(\w+)\)', row)] for _, row in rows]


def _grid_stdin(i):
    return f"{i['n']} {i['m']}\n" + '\n'.join(i['grid']) + f"\n{i['si']} {i['sj']}\n"


def _pushes(values, obj='ll'):
    return ''.join(f'{obj}.push_back({v});' for v in values)


def _cycle_main(extra):
    """A main() that builds the list, links its tail to node cycle_to, runs
    `extra`, and exits without destructors (the recursive ~Node would never
    finish on a cycle)."""
    def make(i):
        link = '' if i['cycle_to'] < 0 else (
            'Node* t = ll.head; for(int k = 0; k < ' + str(i['cycle_to']) + '; k++) t = t->next; ll.tail->next = t;')
        return 'int main(){ List ll;' + _pushes(i['values']) + link + extra + ' cout.flush(); _Exit(0); }'
    return make


def _vals(obj):
    return ll_values(obj.head)


def printed(out):
    """Every printed line, empty ones included (only the final newline is dropped)."""
    ls = out.split('\n')
    return ls[:-1] if ls and ls[-1] == '' else ls


def tail_ints(out):
    """The numbers on the last printed line (an empty list prints an empty line)."""
    ls = printed(out)
    return ints(ls[-1]) if ls else []


def _values_stdin(*extra):
    return lambda i: f"{len(i['values'])}\n{' '.join(map(str, i['values']))}\n" + ''.join(f'{e(i)}\n' for e in extra)


def brute_span(stock):
    out = []
    for i, p in enumerate(stock):
        k = i
        while k >= 0 and stock[k] <= p:
            k -= 1
        out.append(i - k)
    return out


def brute_next_greater(arr):
    return [next((y for y in arr[i + 1:] if y > x), -1) for i, x in enumerate(arr)]


def _n_and(values):
    return f"{len(values)}\n{' '.join(map(str, values))}\n"


STACK_CASES = {
    'stack-array': dict(
        expect=lambda r: r == [40, 30, '30 20 10', 1, 'Underflow'],
        stdin=lambda i: ' '.join(map(str, i['values'])) + ' -1\n',
        cpp=lambda out, r: [l.strip() for l in lines(out)] == [str(x) for x in r],
    ),
    'stack-linked-list': dict(
        expect=lambda r: r == [56, 34, 34],
        cpp=lambda out, r: ints(out) == r,
    ),
    'valid-parentheses': dict(
        expect=lambda r: r == ['YES', 'NO'],
        cpp=lambda out, r: lines(out) == r,
    ),
    'infix-to-postfix': dict(
        expect=lambda r: r == 'abcd-*e/+',
        stdin=lambda i: i['infix'] + '\n',
        cpp=lambda out, r: out.strip() == r,
    ),
    'infix-to-prefix': dict(
        expect=lambda r: r == ['Postfix : abc/-ak/l-*', 'Prefix : *-a/bc-/akl'],
        stdin=lambda i: i['infix'] + '\n',
        cpp=lambda out, r: r[0] in out and r[1] in out,
    ),
    'evaluate-postfix': dict(
        expect=lambda r: r == [-4],
        stdin=lambda i: i['postfix'] + '\n',
        cpp=lambda out, r: ints(out) == r,
    ),
    'next-greater-element': dict(
        expect=lambda r: r == brute_next_greater([6, 8, 0, 1, 3]),
        cpp=lambda out, r: ints(out) == r,
    ),
    'stock-span': dict(
        expect=lambda r: r == brute_span([100, 80, 60, 70, 60, 85, 100]),
        cpp=lambda out, r: ints(out) == r,
    ),
    'reverse-string-stack': dict(
        expect=lambda r: r == 'fedcba',
        cpp=lambda out, r: out.strip() == r,
    ),
    'insert-at-bottom': dict(
        expect=lambda r: r == [1, 2, 3, 4],
        cpp=lambda out, r: ints(out) == r,
    ),
    'reverse-stack': dict(
        expect=lambda r: r == [3, 2, 1],
        cpp=lambda out, r: ints(lines(out)[-1]) == r,
    ),
    'backspace-string-compare': dict(
        expect=lambda r: r == [1],
        stdin=lambda i: f"{i['s']}\n{i['t']}\n",
        cpp=lambda out, r: ints(out) == r,
    ),
    'tower-of-hanoi': dict(
        expect=lambda r: len(r) == 15 and r[0] == '1 Transfered to A to B' and r[7] == '4 Transfered to A to C',
        cpp=lambda out, r: lines(out) == r,
    ),
    'two-stack-check': dict(
        expect=lambda r: r == ['YES'],
        stdin=lambda i: _n_and(i['s']) + _n_and(i['ss']),
        cpp=lambda out, r: lines(out) == r,
    ),
    'stack-copy': dict(
        expect=lambda r: r == [10, 20, 30, 40, 50],
        stdin=lambda i: _n_and(i['values']),
        cpp=lambda out, r: ints(out) == r,
    ),
    'stack-queue-compare': dict(
        expect=lambda r: r == ['YES'],
        stdin=lambda i: _n_and(i['stack']) + _n_and(i['queue']),
        cpp=lambda out, r: lines(out) == r,
    ),
    'reverse-queue-with-stack': dict(
        expect=lambda r: r == [50, 40, 30, 20, 10],
        stdin=lambda i: _n_and(i['values']),
        cpp=lambda out, r: ints(out) == r,
    ),
}


def ackermann(m, n):
    while m:
        n = 1 if n == 0 else ackermann(m, n - 1)
        m -= 1
    return n + 1


QUEUE_CASES = {
    'queue-linked-list': dict(
        expect=lambda r: r == [1, 2, 3, 4],
        cpp=lambda out, r: ints(out) == r,
    ),
    'circular-queue': dict(
        expect=lambda r: r == ['Queue is Full', 1, 2, 2, 5],
        cpp=lambda out, r: lines(out) == [str(x) for x in r],
    ),
    'deque-operations': dict(
        expect=lambda r: r == ['2 1 3 4', 'Front : 2', 'Back : 4', 'Front : 1', 'Back : 3', '1 3'],
        cpp=lambda out, r: [l.strip() for l in lines(out)] == r,
    ),
    'queue-using-two-stacks': dict(
        expect=lambda r: r == ['Front : 1', 'Size : 6', 'Empty : 0', '2', 'Size : 5', '2', '2 3 4 5 6 12', 'Empty : 1'],
        cpp=lambda out, r: [l.strip() for l in lines(out)] == r,
    ),
    'stack-using-queue-pop': dict(
        expect=lambda r: r == [7, 6, 5, 4, 3, 2, 1],
        cpp=lambda out, r: ints(out) == r,
    ),
    'stack-using-two-queues': dict(
        expect=lambda r: r == ['Top : 10', 'Empty : 0', 'Size : 10', 'Top : 9', 'Size : 9', '9 8 7 6 5 4 3 2 1', 'Empty : 1'],
        cpp=lambda out, r: [l.strip() for l in lines(out)] == r,
    ),
    'queue-reversal': dict(
        expect=lambda r: r == [5, 4, 3, 2, 1],
        stdin=lambda i: _n_and(i['values']),
        cpp=lambda out, r: ints(out) == r,
    ),
    'interleave-queues': dict(
        expect=lambda r: r == [1, 4, 2, 5, 3, 6],
        stdin=lambda i: _n_and(i['values']),
        cpp=lambda out, r: ints(out) == r,
    ),
    'first-non-repeating-character': dict(
        expect=lambda r: ''.join(r) == 'a-1bb',
        stdin=lambda i: i['s'] + '\n',
        cpp=lambda out, r: out.strip() == ''.join(r),
    ),
    'ackermann-function': dict(
        expect=lambda r: r == ackermann(2, 2) == 7,
        stdin=lambda i: f"{i['m']} {i['n']}\n",
        cpp=lambda out, r: ints(out) == [r],
    ),
}


def after(out, label):
    """The text printed after `label` (to the end of the output)."""
    return out.split(label, 1)[1] if label in out else ''


def line_after(out, label):
    return after(out, label).split('\n', 1)[0]


def _tree_stdin(i, *extra):
    return ' '.join(map(str, i['tree'])) + '\n' + ''.join(f'{e}\n' for e in extra)


TREE_CASES = {
    'binary-tree-build': dict(
        expect=lambda r: preorder(r) == [10, 20, 40, 30, 50, 60],
        stdin=lambda i: ' '.join(map(str, i['values'])) + '\n',
        cpp_main=lambda i: ('#include <functional>\nint main(){ Node* root = input_tree();'
                            ' std::function<void(Node*)> pre = [&](Node* n){ if(!n) return; cout << n->data << " "; pre(n->left); pre(n->right); };'
                            ' pre(root); return 0; }'),
        cpp=lambda out, r: ints(out) == preorder(r),
    ),
    'level-order-traversal': dict(expect=lambda r: r == [10, 20, 30, 40, 50, 60], cpp=lambda out, r: ints(out) == r),
    'level-order-by-line': dict(expect=lambda r: r == ['10', '20 30', '40 50 60'], cpp=lambda out, r: [l.strip() for l in lines(out)] == r),
    'count-nodes': dict(expect=lambda r: r == 11, stdin=_tree_stdin, cpp=lambda out, r: ints(out) == [r]),
    'count-nodes-recursive': dict(expect=lambda r: r == 11, stdin=_tree_stdin, cpp=lambda out, r: ints(line_after(out, 'Total Nodes :')) == [r]),
    'tree-height': dict(expect=lambda r: r == 5, stdin=_tree_stdin, cpp=lambda out, r: ints(line_after(out, 'Max Height :')) == [r]),
    'count-leaf-nodes': dict(expect=lambda r: r == 4, stdin=_tree_stdin, cpp=lambda out, r: ints(line_after(out, 'Count Leaf Nodes :')) == [r]),
    'tree-sum': dict(
        expect=lambda r: r == 660,
        stdin=_tree_stdin,
        # sumofNodes prints each subtree's sum while the "Sum of Nodes : " line is being written.
        # The last number printed is the total sumofNodes() returns.
        cpp=lambda out, r: ints(after(out, 'Sum of Nodes :'))[-1:] == [r],
    ),
    'leaf-nodes': dict(expect=lambda r: r == [100, 50, 110, 70], stdin=_tree_stdin, cpp=lambda out, r: ints(out) == r),
    'nodes-at-level': dict(expect=lambda r: r == [40, 50, 60, 70], stdin=lambda i: _tree_stdin(i, i['x']), cpp=lambda out, r: out.split() == [str(x) for x in r]),
    'tree-outer-view': dict(expect=lambda r: r == [100, 80, 40, 20, 10, 30, 70], stdin=_tree_stdin, cpp=lambda out, r: ints(out) == r),
    'sum-without-leaves': dict(expect=lambda r: r == 330, stdin=_tree_stdin, cpp=lambda out, r: ints(out) == [r]),
    'tree-search': dict(expect=lambda r: r is True, stdin=lambda i: _tree_stdin(i, i['data']),
                        cpp=lambda out, r: line_after(out, 'Search Result :').strip() == ('Found' if r else 'Not Found')),
    'tree-max-min': dict(expect=lambda r: r == [110, 10], stdin=lambda i: _tree_stdin(i, 0),
                         cpp=lambda out, r: ints(line_after(out, 'Max Node :')) == [r[0]] and ints(line_after(out, 'Min Node :')) == [r[1]]),
    'tree-leaf-sum': dict(expect=lambda r: r == 330, stdin=lambda i: _tree_stdin(i, 0), cpp=lambda out, r: ints(line_after(out, 'Leaf Sum :')) == [r]),
    'bst-search': dict(expect=lambda r: r is True, stdin=lambda i: _tree_stdin(i, i['value']),
                       cpp=lambda out, r: lines(out)[-1].split(':')[-1].strip() == ('Found' if r else 'Not Found')),
    'sorted-array-to-bst': dict(
        expect=lambda r: inorder(r) == [1, 2, 3, 4, 5, 6, 7] and preorder(r) == [4, 2, 1, 3, 6, 5, 7],
        stdin=lambda i: _n_and(i['arr']),
        cpp=lambda out, r: ints(out) == level_order(r),
    ),
}


def is_heap(v, kind):
    ok = (lambda p, c: p >= c) if kind == 'max' else (lambda p, c: p <= c)
    return all(ok(v[(i - 1) // 2], v[i]) for i in range(1, len(v)))


HEAP_CASES = {
    'max-heap-insert': dict(
        expect=lambda r: is_heap(r, 'max') and sorted(r) == sorted([21, 19, 20, 13, 9, 7, 3, 5, 3, 7, 15]),
        stdin=lambda i: _n_and(i['values']) + f"{i['x']}\n",
        cpp=lambda out, r: ints(out) == r,
    ),
    'min-heap-insert': dict(
        expect=lambda r: is_heap(r, 'min') and sorted(r) == sorted([1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 4]),
        stdin=lambda i: _n_and(i['values']) + f"{i['x']}\n",
        cpp=lambda out, r: ints(out) == r,
    ),
    'max-heap-delete': dict(
        expect=lambda r: is_heap(r, 'max') and sorted(r) == [10, 20, 30, 40, 50, 60],
        stdin=lambda i: _n_and(i['values']),
        cpp=lambda out, r: ints(out.split('\n')[1]) == r,
    ),
    'min-heap-delete': dict(
        expect=lambda r: r[0] == [1, 3, 4, 7, 9, 5, 13, 15, 17, 19, 21, 11] and all(is_heap(h, 'min') for h in r)
        and sorted(r[1]) == sorted(r[0])[1:] and sorted(r[2]) == sorted(r[0])[2:],
        stdin=lambda i: _n_and(i['values']),
        # Three prints; an emptied heap prints an empty line.
        cpp=lambda out, r: [ints(l) for l in out.split('\n')[:3]] == r,
    ),
}


def _arr_stdin(key, *extra):
    def make(i):
        return _n_and(i[key]) + ''.join(f'{i[e]}\n' for e in extra)
    return make


ARRAY_SEARCH_SORT_CASES = {
    'array-traversal': dict(expect=lambda r: r == [10, 20, 30, 40, 50], stdin=_arr_stdin('arr'), cpp=lambda out, r: ints(lines(out)[-1]) == r),
    'array-reverse-traversal': dict(expect=lambda r: r == [50, 40, 30, 20, 10], stdin=_arr_stdin('arr'), cpp=lambda out, r: ints(lines(out)[-1]) == r),
    'array-insertion': dict(expect=lambda r: r == [10, 20, 99, 30, 40, 50], stdin=_arr_stdin('arr', 'pos', 'val'),
                            cpp=lambda out, r: ints(after(out, 'Printing the Array :')) == r),
    'array-insertion-new-array': dict(expect=lambda r: r == [10, 20, 99, 30, 40, 50], stdin=_arr_stdin('arr', 'pos', 'val'),
                                      cpp=lambda out, r: ints(out) == r),
    'array-deletion': dict(expect=lambda r: r == [10, 30, 40, 50], stdin=_arr_stdin('arr', 'pos'), cpp=lambda out, r: ints(lines(out)[-1]) == r),
    'array-deletion-by-value': dict(expect=lambda r: r == [10, 20, 30, 50], stdin=_arr_stdin('arr', 'val'), cpp=lambda out, r: ints(lines(out)[-1]) == r),
    'array-deletion-new-array': dict(expect=lambda r: r == [10, 30, 40, 50], stdin=_arr_stdin('arr', 'pos'), cpp=lambda out, r: ints(out) == r),
    'merge-two-arrays': dict(expect=lambda r: r == [1, 2, 3, 6, 7, 8, 9], stdin=lambda i: _n_and(i['a']) + _n_and(i['b']),
                             cpp=lambda out, r: ints(after(out, 'Array :')) == r),
    'binary-search-recursive': dict(expect=lambda r: r == 1, cpp=lambda out, r: ints(out) == [r]),
    'binary-search-queries': dict(
        expect=lambda r: r == ['YES', 'NO', 'YES', 'NO'],
        stdin=lambda i: _n_and(i['arr']) + _n_and(i['queries']),
        cpp=lambda out, r: lines(out) == r,
    ),
    'ternary-search': dict(expect=lambda r: r == ['true', 'false'], cpp=lambda out, r: lines(out) == r),
    'linear-search-frequency': dict(
        expect=lambda r: r == ['Index :', 1, 3, 5, 'Frequency of the key : 3'],
        stdin=_arr_stdin('arr', 'key'),
        # The prompts hold no digits, so every number printed is part of the answer.
        cpp=lambda out, r: ints(out) == ints(' '.join(map(str, r))),
    ),
    'linear-search-replace': dict(
        expect=lambda r: r == ['Index :', 1, 3, [4, 0, 2, 0, 9]],
        stdin=_arr_stdin('arr', 'key', 'val'),
        cpp=lambda out, r: out.count('Index :') == r.count('Index :') and (ints(lines(out)[-1]) == r[-1] if isinstance(r[-1], list) else 'Key Not Found' in out),
    ),
    'quick-sort-first-pivot': dict(expect=lambda r: r == sorted([100, 20, 10, 40, 20, 50, 70, 30, 90, 80]), cpp=lambda out, r: ints(out) == r),
    'quick-sort-middle-pivot': dict(expect=lambda r: r == sorted([100, 20, 10, 40, 20, 50, 70, 30, 90, 80]), cpp=lambda out, r: ints(out) == r),
    'adaptive-sort': dict(expect=lambda r: r == [1, 2, 2, 3, 4, 5, 7], stdin=_arr_stdin('vec'),
                          cpp=lambda out, r: any(ints(l) == r for l in lines(out))),
    'counting-sort-negative': dict(
        expect=lambda r: r == sorted([5, -4, 1, -2, 2, 9, 6, -1, 0, -1, 2]),
        cpp=lambda out, r: ints(lines(out)[0]) == [x + 4 for x in [5, -4, 1, -2, 2, 9, 6, -1, 0, -1, 2]] and ints(lines(out)[1]) == r,
    ),
}


def _matrix_rows(m):
    return '\n'.join(' '.join(map(str, row)) for row in m) + '\n'


_SORTED_QS = sorted([100, 20, 10, 40, 20, 50, 70, 30, 90, 80])

DC_CASES = {
    'merge-sort-divide': dict(
        expect=lambda r: r[0] == [5, 2, 9, 1, 5, 6] and len(r) == 11,
        stdin=_arr_stdin('arr'),
        cpp=lambda out, r: [ints(l) for l in lines(out)] == r,
    ),
    'merge-two-sorted-arrays': dict(
        expect=lambda r: r == [1, 2, 3, 4, 7, 8, 9],
        stdin=lambda i: _n_and(i['a']) + _n_and(i['b']),
        cpp=lambda out, r: ints(out) == r,
    ),
    'count-inversions': dict(
        expect=lambda r: r == 5,
        # main() hard-codes its array; drive mergesort() on this input instead.
        cpp_main=lambda i: 'int main(){ int arr[] = {' + ','.join(map(str, i['arr'])) + f"}}; cout << mergesort(arr,0,{len(i['arr'])}-1) << endl; return 0; }}",
        cpp=lambda out, r: ints(out) == [r],
    ),
    'merge-sort-3way-pairwise': dict(expect=lambda r: r == _SORTED_QS, cpp=lambda out, r: ints(line_after(out, 'Sorted Array:')) == r),
    'merge-sort-3way-together': dict(expect=lambda r: r == _SORTED_QS, cpp=lambda out, r: ints(line_after(out, 'Sorted Array:')) == r),
    'merge-sort-4way-pairwise': dict(expect=lambda r: r == _SORTED_QS, cpp=lambda out, r: ints(line_after(out, 'Sorted Array:')) == r),
    'merge-sort-4way-together': dict(expect=lambda r: r == _SORTED_QS, cpp=lambda out, r: ints(line_after(out, 'Sorted Array:')) == r),
    'matrix-multiplication-iterative': dict(
        expect=lambda r: r == [[58, 64], [139, 154]],
        stdin=lambda i: f"{len(i['a'])} {len(i['a'][0])}\n" + _matrix_rows(i['a']) + f"{len(i['b'])} {len(i['b'][0])}\n" + _matrix_rows(i['b']),
        cpp=lambda out, r: [ints(l) for l in lines(out)] == r,
    ),
    'matrix-multiplication-dc': dict(
        expect=lambda r: r == [[19, 22], [43, 50]],
        stdin=lambda i: f"{len(i['a'])}\n" + _matrix_rows(i['a']) + _matrix_rows(i['b']),
        cpp=lambda out, r: [ints(l) for l in lines(out)] == r,
    ),
}


def _items(i):
    return f"{len(i['items'])} {i['W']}\n" + ''.join(f'{a} {b}\n' for a, b in i['items'])


def _close(out, r):
    return abs(float(out.strip().split()[-1]) - r) < 1e-9


DP_CASES = {
    'fibonacci-bottom-up': dict(expect=lambda r: r == 55, stdin=lambda i: f"{i['n']}\n", cpp=lambda out, r: ints(out) == [r]),
    'fibonacci-top-down': dict(expect=lambda r: r == 21, stdin=lambda i: f"{i['n']}\n", cpp=lambda out, r: ints(out) == [r]),
    'climbing-stairs': dict(expect=lambda r: r == 8, stdin=lambda i: f"{i['n']}\n", cpp=lambda out, r: ints(out) == [r]),
    'frog-1': dict(expect=lambda r: r == 30, stdin=_arr_stdin('h'), cpp=lambda out, r: ints(out) == [r]),
    'frog-2': dict(expect=lambda r: r == 30, stdin=lambda i: f"{len(i['h'])} {i['k']}\n{' '.join(map(str, i['h']))}\n", cpp=lambda out, r: ints(out) == [r]),
    'vacation': dict(expect=lambda r: r == 210, stdin=lambda i: f"{len(i['hp'])}\n" + _matrix_rows(i['hp']), cpp=lambda out, r: ints(out) == [r]),
    'grid-paths': dict(expect=lambda r: r == 3, stdin=lambda i: f"{len(i['grid'])} {len(i['grid'][0])}\n" + '\n'.join(i['grid']) + '\n',
                       cpp=lambda out, r: ints(out) == [r]),
    'knapsack-recursive': dict(expect=lambda r: r == 17, stdin=_items, cpp=lambda out, r: ints(out) == [r]),
    'knapsack-memo': dict(expect=lambda r: r == 17, stdin=_items, cpp=lambda out, r: ints(out) == [r]),
    'knapsack-large-weights': dict(expect=lambda r: r == 90, stdin=_items, cpp=lambda out, r: ints(out) == [r]),
    'count-subset-sum': dict(expect=lambda r: r == 3, stdin=lambda i: _n_and(i['arr']) + f"{i['sum']}\n", cpp=lambda out, r: ints(out) == [r]),
    'equal-sum-partition': dict(expect=lambda r: r == ['YES'], stdin=_arr_stdin('arr'), cpp=lambda out, r: lines(out) == r),
    'subset-sum-memo': dict(expect=lambda r: r == ['YES'], stdin=lambda i: _n_and(i['arr']) + f"{i['sum']}\n", cpp=lambda out, r: lines(out) == r),
    'coins-probability': dict(expect=lambda r: abs(r - 0.612) < 1e-9, stdin=lambda i: f"{len(i['p'])}\n{' '.join(map(str, i['p']))}\n", cpp=_close),
    'sushi': dict(expect=lambda r: abs(r - 5.5) < 1e-9, stdin=_arr_stdin('a'), cpp=_close),
    'longest-path-dag': dict(expect=lambda r: r == 3, stdin=lambda i: f"{i['n']} {len(i['edges'])}\n" + ''.join(f'{x} {y}\n' for x, y in i['edges']),
                             cpp=lambda out, r: ints(out) == [r]),
    'shortest-common-supersequence': dict(
        expect=lambda r: r == 'AGXGTXAYB',
        stdin=lambda i: f"{i['X']}\n{i['Y']}\n",
        cpp=lambda out, r: lines(out)[-1].split('= ')[-1].strip() == r and ints(line_after(out, 'Length of Shortest Common Supersequence =')) == [len(r)],
    ),
    'reach-n': dict(
        expect=lambda r: r == ['YES', 'NO', 'YES', 'NO', 'YES'],
        stdin=lambda i: f"{len(i['queries'])}\n" + ''.join(f'{q}\n' for q in i['queries']),
        cpp=lambda out, r: lines(out) == r,
    ),
    'grid-coins': dict(expect=lambda r: r == [5, 6, 3, 2, 0], stdin=lambda i: f"{len(i['grid'])}\n" + '\n'.join(i['grid']) + '\n',
                       cpp=lambda out, r: [ints(l)[0] for l in lines(out)] == r),
    'all-lcs': dict(expect=lambda r: r == [4, 'BCBA', 'BCAB', 'BCBA', 'BDAB'], stdin=lambda i: f"{i['a']} {i['b']}\n",
                    cpp=lambda out, r: [l.rstrip() for l in printed(out)] == [str(x) for x in r]),
    'all-lis': dict(expect=lambda r: r == [4, 'ACGT'], stdin=lambda i: i['dna'] + '\n',
                    cpp=lambda out, r: ints(line_after(out, 'Subsequence =')) == [r[0]] and [l.strip() for l in lines(after(out, '):'))] == r[1:]),
}


def _edges(i, extra=''):
    return f"{i['node']} {len(i['edges'])}\n" + ''.join(' '.join(map(str, e)) + '\n' for e in i['edges']) + extra


def _grid_in(i, *extra):
    g = i['grid']
    return f"{len(g)} {len(g[0])}\n" + '\n'.join(g) + '\n' + ''.join(f'{e}\n' for e in extra)


GRAPH_CASES = {
    'adjacency-matrix': dict(expect=lambda r: r[3] == [1, 1, 0, 1, 1], stdin=_edges, cpp=lambda out, r: [ints(l) for l in lines(out)] == r),
    'adjacency-list': dict(expect=lambda r: r[0] == 'Index = 0 -> 1 2 3', stdin=_edges, cpp=lambda out, r: [l.strip() for l in lines(out)] == [x.strip() for x in r]),
    'edge-list': dict(expect=lambda r: r == ['0 1', '0 2', '3 0', '1 3', '3 4'], stdin=_edges, cpp=lambda out, r: lines(out) == r),
    'connected-components': dict(expect=lambda r: r == 3, stdin=_edges, cpp=lambda out, r: ints(out) == [r]),
    'node-connectivity': dict(expect=lambda r: r == ['Node is connected'], stdin=lambda i: _edges(i, f"{i['source']} {i['destination']}\n"),
                              cpp=lambda out, r: lines(out) == r),
    'single-source-bfs-distance': dict(
        expect=lambda r: r == ['Shortest Distance : 3'],
        stdin=lambda i: _edges(i, f"{i['source']} {i['destination']}\n"),
        cpp=lambda out, r: lines(out) == r,
    ),
    'bfs-shortest-path-print': dict(
        expect=lambda r: r[-1] == '2 0 3 4',
        stdin=lambda i: _edges(i, f"{i['source']} {i['destination']}\n"),
        cpp=lambda out, r: [l.strip() for l in lines(out)] == r,
    ),
    'cycle-directed-dfs': dict(expect=lambda r: r == 'Cycle Detected', stdin=_edges, cpp=lambda out, r: out.strip() == r),
    'cycle-undirected-bfs': dict(expect=lambda r: r == 'Cycle Detected', stdin=_edges, cpp=lambda out, r: out.strip() == r),
    'cycle-undirected-dfs': dict(expect=lambda r: r[-1] == 'Cycle Detected', stdin=_edges, cpp=lambda out, r: lines(out) == r),
    # Either the negative-cycle message or the distance table / list.
    'negative-cycle-floyd': dict(expect=lambda r: r == 'Negative Weighted Cycle Detected', stdin=_edges,
                                 cpp=lambda out, r: out.strip() == r if isinstance(r, str) else [l.split() for l in lines(out)] == [[str(x) for x in row] for row in r]),
    'bellman-ford-negative-cycle': dict(expect=lambda r: r == 'Cycle Detected For negative weighted graph', stdin=_edges,
                                        cpp=lambda out, r: out.strip() == r if isinstance(r, str) else lines(out) == r),
    'dijkstra-priority-queue': dict(expect=lambda r: r == [0, 3, 1, 4, 7], stdin=_edges, cpp=lambda out, r: ints(out) == r),
    'cycle-detection-dsu': dict(expect=lambda r: r == 'Cycle Detected', stdin=_edges, cpp=lambda out, r: out.strip() == r),
    'grid-shortest-distance': dict(expect=lambda r: r == 7, stdin=lambda i: _grid_in(i, f"{i['si']} {i['sj']}", f"{i['di']} {i['dj']}"),
                                   cpp=lambda out, r: ints(after(out, ':')) == [r]),
    'grid-dfs': dict(expect=lambda r: len(r) == 12 and r[0] == (1, 1), stdin=_grid_stdin, cpp=lambda out, r: [tuple(ints(l)) for l in lines(out)] == r),
    'knight-moves': dict(expect=lambda r: r == [4],
                         stdin=lambda i: f"{len(i['tests'])}\n" + ''.join(f"{t['n']} {t['m']}\n{t['si']} {t['sj']} {t['di']} {t['dj']}\n" for t in i['tests']),
                         cpp=lambda out, r: ints(out) == r),
    'maze-path': dict(expect=lambda r: r == ['...D.#', '.##X.#', '.XXX#.', '.R#...', '.#.##.'], stdin=_grid_in, cpp=lambda out, r: lines(out) == r),
    'can-go': dict(expect=lambda r: r == 'YES', stdin=_grid_in, cpp=lambda out, r: out.strip() == r),
    'same-component': dict(expect=lambda r: r == 'NO', stdin=lambda i: _grid_in(i, f"{i['si']} {i['sj']}", f"{i['di']} {i['dj']}"),
                           cpp=lambda out, r: out.strip() == r),
    'count-rooms': dict(expect=lambda r: r == [2, 2, 8], stdin=_grid_in, cpp=lambda out, r: ints(out) == r),
    'count-apartments': dict(expect=lambda r: r == 3, stdin=_grid_in, cpp=lambda out, r: ints(out) == [r]),
    'min-component-area': dict(expect=lambda r: r == 3, stdin=_grid_in, cpp=lambda out, r: ints(out) == [r]),
}


def _proper(edges, colors):
    return all(colors[u] != colors[v] and colors[u] > 0 for u, v in edges)


BACK_GREEDY_CASES = {
    'backtracking-on-array': dict(expect=lambda r: r == ['1 2 3 4', '-1 0 1 2'], stdin=lambda i: f"{i['n']}\n",
                                  cpp=lambda out, r: [l.strip() for l in printed(out)] == r),
    'knights-tour': dict(expect=lambda r: r == 'Knight Tour Not Possible', cpp=lambda out, r: out.strip() == r),
    'graph-coloring-optimization': dict(
        expect=lambda r: r[0] == 3 and _proper([[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]], r[1]),
        stdin=lambda i: f"{i['V']} {len(i['edges'])}\n" + ''.join(f'{u} {v}\n' for u, v in i['edges']),
        cpp=lambda out, r: ints(line_after(out, 'Chromatic number =')) == [r[0]]
        and [ints(l)[-1] for l in lines(out) if l.startswith('Vertex')] == r[1],
    ),
    'optimal-merge-pattern': dict(expect=lambda r: r == 205, stdin=_arr_stdin('files'), cpp=lambda out, r: ints(out) == [r]),
}


CASES = {
    **BACK_GREEDY_CASES,
    **GRAPH_CASES,
    **DP_CASES,
    **DC_CASES,
    **ARRAY_SEARCH_SORT_CASES,
    **STACK_CASES,
    **QUEUE_CASES,
    **TREE_CASES,
    **HEAP_CASES,
    'll-insert-head-tail': dict(
        expect=lambda r: _vals(r) == [1, 2, 3, 4, 5] and r.tail.data == 5,
        cpp=lambda out, r: ints(lines(out)[-1]) == _vals(r),
    ),
    'll-insert-position': dict(
        expect=lambda r: _vals(r) == [1, 2, 9, 3, 4],
        stdin=_values_stdin(lambda i: f"{i['value']} {i['pos']}"),
        cpp=lambda out, r: tail_ints(out) == _vals(r),
    ),
    'll-delete-head-tail': dict(
        expect=lambda r: _vals(r) == [2, 3],
        stdin=_values_stdin(lambda i: f"{len(i['ops'])}", lambda i: ' '.join('0' if op == 'pop_front' else '1' for op in i['ops'])),
        cpp=lambda out, r: tail_ints(out) == _vals(r),
    ),
    'll-free-list': dict(
        expect=lambda r: r == ['~List', '~Node 0', '~Node 1', '~Node 2', '~Node 3'],
        cpp=lambda out, r: [l.strip() for l in lines(out)[1:]] == r and ints(lines(out)[0]) == [0, 1, 2, 3],
    ),
    'll-search': dict(
        expect=lambda r: r == [1, 3],
        stdin=_values_stdin(lambda i: i['key']),
        cpp=lambda out, r: ints(out) == r,
    ),
    'll-search-recursive': dict(
        expect=lambda r: r == 2,
        # Compared at -O2: the answer must not depend on the optimiser.
        opt='-O2',
        cpp=lambda out, r: lines(out)[1] == str(r),
    ),
    'll-count': dict(
        expect=lambda r: r == [6],
        cpp=lambda out, r: lines(out)[0] == str(r[0]),
    ),
    'll-sort': dict(
        expect=lambda r: _vals(r) == [1, 2, 3, 4, 7, 35, 50],
        cpp=lambda out, r: ints(lines(out)[3]) == _vals(r),
    ),
    'll-merge-sort': dict(
        expect=lambda r: _vals(r) == [2, 3, 5, 9, 10],
        cpp=lambda out, r: ints(lines(out)[-1]) == _vals(r),
    ),
    'll-remove-duplicates': dict(
        expect=lambda r: ll_values(r) == [1, 3, 2, 4],
        stdin=lambda i: ' '.join(map(str, i['values'])) + ' -1\n',
        cpp=lambda out, r: ints(out) == ll_values(r),
    ),
    'll-remove-nth': dict(
        expect=lambda r: _vals(r) == [1, 2, 3, 5, 6],
        stdin=_values_stdin(lambda i: i['n']),
        cpp=lambda out, r: tail_ints(out) == _vals(r) and 'Going to delete' in out,
    ),
    'll-zigzag': dict(
        expect=lambda r: _vals(r) == [1, 7, 2, 6, 3, 5, 4],
        cpp=lambda out, r: ints(lines(out)[-1]) == _vals(r),
    ),
    'll-detect-cycle': dict(
        expect=lambda r: r is True,
        cpp_main=_cycle_main(' isCycle(ll.head);'),
        cpp=lambda out, r: out.strip() == ('Cycle exists' if r else "Cycle doesn't exist"),
    ),
    'll-remove-cycle': dict(
        expect=lambda r: _vals(r) == [1, 2, 3, 4, 5, 6] and r.tail.next is None,
        cpp_main=_cycle_main(' remove_cycle(ll.head); ll.print();'),
        cpp=lambda out, r: tail_ints(out) == _vals(r),
    ),
    'll-queries': dict(
        expect=lambda r: r[:5] == ['10', '10', '10 20', '10 20 30', '40 10 20 30'],
        stdin=lambda i: f"{len(i['queries'])}\n" + '\n'.join(f'{x} {y}' for x, y in i['queries']) + '\n',
        cpp=lambda out, r: [l.strip() for l in printed(out)] == r,
    ),
    'doubly-linked-list': dict(
        expect=lambda r: _vals(r) == [20, 7] and r.tail.data == 7 and r.head.previous is None,
        cpp_main=lambda i: 'int main(){ DoublyList dbl;' + ''.join(
            {'push_back': 'dbl.push_back({1});', 'push_front': 'dbl.push_front({1});', 'insert': 'dbl.insert({1},{2});',
             'erase': 'dbl.erase({1});', 'pop_front': 'dbl.pop_front();', 'pop_back': 'dbl.pop_back();',
             'reverse': 'dbl.reverse();', 'print': 'dbl.forward_traverse();'}[op[0]].format(*op) for op in i['ops']) + ' return 0; }',
        cpp=lambda out, r: tail_ints(out) == _vals(r),
    ),
    'circular-linked-list': dict(
        expect=lambda r: circular_values(r.head) == [2, 3, 4] and r.tail.next is r.head,
        stdin=lambda i: ' '.join(map(str, i['values'])) + ' -1\n',
        # Lines: front, back, print, print after pop_back, Cycle(), print after pop_front, ...
        cpp=lambda out, r: ints(out.split('\n')[5]) == circular_values(r.head),
    ),
    'browser-history': dict(
        expect=lambda r: r == ['phitron', 'google', 'facebook', 'Not Available', 'Not Available', 'google', 'twitter',
                               'Not Available', 'Not Available', 'youtube', 'Not Available', 'phitron'],
        stdin=lambda i: ' '.join(i['pages']) + ' end\n' + f"{len(i['commands'])}\n" + '\n'.join(i['commands']) + '\n',
        cpp=lambda out, r: lines(out) == r,
    ),
    'll-reverse': dict(
        expect=lambda r: ll_values(r.head) == [6, 5, 4, 3, 2, 1] and r.tail.data == 1,
        stdin='',
        cpp=lambda out, r: lines(out)[3].split() == [str(x) for x in ll_values(r.head)]
        and lines(out)[4] == f'Head : {r.head.data}' and lines(out)[5] == f'Tail : {r.tail.data}',
    ),
    'infix-to-postfix': dict(
        expect=lambda r: r == 'abcd-*e/+',
        stdin=lambda i: i['infix'] + '\n',
        cpp=lambda out, r: out.strip() == r,
    ),
    'bst-insert': dict(
        expect=lambda r: inorder(r) == [7, 9, 12, 13, 15, 18, 20, 21, 26] and preorder(r) == [18, 7, 12, 9, 15, 13, 21, 20, 26],
        stdin=lambda i: ' '.join(map(str, i['tree'])) + f"\n{i['value']}\n",
        cpp=lambda out, r: ints(lines(out)[-1].split('Value :')[-1]) == level_order(r),
    ),
    'avl-insert': dict(
        expect=lambda r: is_avl(r) and preorder(r) == [30, 20, 10, 25, 40, 50],
        stdin=lambda i: f"{len(i['values'])}\n{' '.join(map(str, i['values']))}\n0\n",
        cpp=lambda out, r: ints(printed(out)[0]) == preorder(r),
    ),
    'avl-delete': dict(
        expect=lambda r: is_avl(r) and preorder(r) == [1, 0, -1, 9, 5, 2, 6, 11],
        stdin=lambda i: f"{len(i['values'])}\n{' '.join(map(str, i['values']))}\n{len(i['delete'])}\n{' '.join(map(str, i['delete']))}\n",
        cpp=lambda out, r: ints(printed(out)[1]) == preorder(r),
    ),
    'hash-table-chaining': dict(
        expect=lambda r: r.search('Canada') == 3500 and not r.exists('Bangladesh') and not r.exists('China'),
        stdin='',
        cpp=lambda out, r: cpp_hash_buckets(out.split('-----------')[1]) == hash_buckets(r)
        and 'Canada : 3500' in out and 'Bangladesh Not Found' in out,
    ),
    'grid-bfs': dict(
        expect=lambda r: len(r) == 12 and r[0] == (1, 1) and len(set(r)) == 12,
        stdin=_grid_stdin,
        cpp=lambda out, r: [tuple(ints(l)) for l in lines(out)] == r,
    ),
}
