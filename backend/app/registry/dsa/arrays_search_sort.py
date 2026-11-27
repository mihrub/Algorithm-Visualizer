"""Arrays (Lab Work/ array programs), the searching variants (Searching/ and
Lab Work/) and the sorting variants (Lab Work/)."""
import random

from . import entry

ARRAYS = 'Arrays'
SEARCH = 'Searching'
SORT = 'Sorting'
LINEAR = 'Linear-Time Sorting'
_OUT = [{'expr': 'out', 'label': 'printed'}]


def _rand(n, lo=1, hi=99):
    rnd = random.Random(n)
    return [rnd.randint(lo, hi) for _ in range(n)]


def _arr_view(*pointers, expr='arr', extras=_OUT):
    return {'type': '1d_array', 'expr': expr, 'pointers': [p if isinstance(p, list) else [p, p] for p in pointers], 'extras': extras}


# ─── Arrays ─────────────────────────────────────────────────────────────────

ARRAY_TRAVERSAL = entry(
    id='array-traversal', name='Array Traversal', category=ARRAYS, source='Lab Work/Array_Traversal.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [10, 20, 30, 40, 50]}, bench=lambda n: {'arr': _rand(n)},
    view=_arr_view('i'),
    desc=['Visit every element once, from index 0 to n - 1, and print it.', 'O(n) time, no extra space.'],
    pseudo='''
        for i from 0 to n - 1
            print arr[i]
    ''',
    python='''
        out = []


        def array_traversal(arr, n):
            for i in range(n):                        # @c 6 @p 1
                out.append(arr[i])                    # @c 7 @p 2 @say Print arr[{i}] = {arr[i]}


        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            array_traversal(arr, n)                   # @c 27
            return out                                # @c 29
    ''',
)

ARRAY_REVERSE = entry(
    id='array-reverse-traversal', name='Array Reverse Traversal', category=ARRAYS, source='Lab Work/Array_Reverse_Traversal.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [10, 20, 30, 40, 50]}, bench=lambda n: {'arr': _rand(n)},
    view=_arr_view('i'),
    desc=['Visit every element from the last index down to 0 and print it.', 'O(n) time, no extra space.'],
    pseudo='''
        for i from n - 1 down to 0
            print arr[i]
    ''',
    python='''
        out = []


        def array_reverse_traversal(arr, n):
            for i in range(n - 1, -1, -1):            # @c 6 @p 1
                out.append(arr[i])                    # @c 7 @p 2 @say Print arr[{i}] = {arr[i]}


        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            array_reverse_traversal(arr, n)           # @c 27
            return out                                # @c 29
    ''',
)

ARRAY_INSERTION = entry(
    id='array-insertion', name='Array Insertion (Shift Right)', category=ARRAYS, source='Lab Work/Array_Insertion.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [10, 20, 30, 40, 50], 'pos': 3, 'val': 99},
    bench=lambda n: {'arr': _rand(n), 'pos': 1, 'val': 0},
    view=_arr_view('i', extras=[{'expr': 'val', 'label': 'value', 'kind': 'value'}]),
    desc=['The array has room for one more element. pos counts from 1.',
          'Shift every element from the end down to position pos one place right, starting at the end so nothing is overwritten.',
          'Write the value into the gap at index pos - 1.',
          'Inserting at the front shifts all n elements: O(n).'],
    pseudo='''
        for i from n down to pos
            arr[i] <- arr[i - 1]
        arr[pos - 1] <- val
    ''',
    python='''
        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            pos, val = params['pos'], params['val']
            arr.append(0)                             # @c 9 @say The array has one free slot at the end
            i = n                                     # @c 23 @p 1
            while i >= pos:                           # @c 23 @p 1
                arr[i] = arr[i - 1]                   # @c 24 @p 2 @say Shift {arr[i]} from index {i - 1} to {i}
                i -= 1                                # @c 23 @p 1
            arr[pos - 1] = val                        # @c 27 @p 3 @say Write {val} at index {pos - 1}
            return arr                                # @c 34
    ''',
)

ARRAY_INSERTION_NEW = entry(
    id='array-insertion-new-array', name='Array Insertion into a New Array', category=ARRAYS, source='Lab Work/Array_Insertion_crt_array.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'arr': [10, 20, 30, 40, 50], 'pos': 2, 'val': 99},
    bench=lambda n: {'arr': _rand(n), 'pos': n // 2, 'val': 0},
    view={'type': 'containers', 'items': [{'expr': 'arr', 'kind': 'list', 'label': 'arr', 'at': 'j'},
                                          {'expr': 'crr', 'kind': 'list', 'label': 'crr (new)', 'at': 'i'}]},
    desc=['pos counts from 0 here. Make a new array crr one longer than arr.',
          'Copy arr[0..pos-1] across, put the value at crr[pos], then copy the rest of arr one place further right.',
          'O(n) time and O(n) extra space; arr is left unchanged except arr[pos] (when pos < n).'],
    pseudo='''
        for i from 0 to pos - 1: crr[i] <- arr[i]
        crr[pos] <- val
        i <- pos + 1; j <- pos
        while j < n: crr[i] <- arr[j]; i, j <- i + 1, j + 1
    ''',
    python='''
        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            pos, val = params['pos'], params['val']
            crr = [None] * (n + 1)                    # @c 18 @say A new array of {n + 1} slots
            for i in range(pos):                      # @c 20 @p 1
                crr[i] = arr[i]                       # @c 21 @p 1 @say Copy arr[{i}] = {arr[i]}
            crr[pos] = val                            # @c 23 @p 2 @say Put {val} at crr[{pos}]
            i = pos + 1                               # @c 25 @p 3
            j = pos                                   # @c 26 @p 3
            while j < n:                              # @c 28 @p 4
                crr[i] = arr[j]; i += 1; j += 1       # @c 29 @p 4 @say Copy arr[{j - 1}] to crr[{i - 1}]
            if pos < n:                               # @c 32
                arr[pos] = val                        # @c 32
            return crr                                # @c 38
    ''',
)

ARRAY_DELETION = entry(
    id='array-deletion', name='Array Deletion (Shift Left)', category=ARRAYS, source='Lab Work/Array_Deletion.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [10, 20, 30, 40, 50], 'pos': 2},
    bench=lambda n: {'arr': _rand(n), 'pos': 1},
    view=_arr_view('i', extras=[]),
    desc=['pos counts from 1. Every element after it moves one place left, over the deleted one.',
          'The array then has n - 1 elements (the last slot is just ignored).',
          'Deleting the first element shifts everything: O(n).'],
    pseudo='''
        for i from pos - 1 to n - 2
            arr[i] <- arr[i + 1]
        the array now has n - 1 elements
    ''',
    python='''
        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            pos = params['pos']
            for i in range(pos - 1, n - 1):           # @c 20 @p 1
                arr[i] = arr[i + 1]                   # @c 21 @p 2 @say Move {arr[i]} left to index {i}
            result = arr[:n - 1]                      # @c 26 @p 3 @say The array is now {result}
            return result                             # @c 30
    ''',
)

ARRAY_DELETION_VALUE = entry(
    id='array-deletion-by-value', name='Array Deletion by Value', category=ARRAYS, source='Lab Work/Array_Deletion_Val.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [10, 20, 30, 20, 50], 'val': 20},
    bench=lambda n: {'arr': list(range(n)), 'val': 0},
    view=_arr_view('i', ['pos', 'delete_idx'], extras=[{'expr': 'val', 'label': 'value', 'kind': 'value'}]),
    desc=['Scan the whole array for the value; delete_idx keeps the last index where it was seen.',
          'Shift everything after that index one place left.',
          'So the last occurrence is the one deleted. If the value is not there, delete_idx stays -1 and nothing moves.'],
    pseudo='''
        delete_idx <- -1
        for i from 0 to n - 1
            if arr[i] = val: delete_idx <- i
        if delete_idx != -1: for i from delete_idx to n - 2
            arr[i] <- arr[i + 1]
    ''',
    python='''
        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            val = params['val']
            delete_idx = -1                           # @c 20
            for i in range(n):                        # @c 22 @p 1
                if val == arr[i]:                     # @c 23 @p 2 @if val == arr[i] => Found {val} at index {i} | arr[{i}] = {arr[i]}
                    delete_idx = i                    # @c 24 @p 2
            if delete_idx != -1:                      # @c 27 @p 3 @if delete_idx != -1 => Delete index {delete_idx} | {val} is not in the array: nothing to delete
                for i in range(delete_idx, n - 1):    # @c 27 @p 3
                    arr[i] = arr[i + 1]               # @c 28 @p 4 @say Move {arr[i]} left to index {i}
            result = arr[:n - 1] if delete_idx != -1 else arr[:n]   # @c 33 @say The array is now {result}
            return result                             # @c 36
    ''',
)

ARRAY_DELETION_NEW = entry(
    id='array-deletion-new-array', name='Array Deletion into a New Array', category=ARRAYS, source='Lab Work/Array_deletion_crt_array.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'arr': [10, 20, 30, 40, 50], 'pos': 1},
    bench=lambda n: {'arr': _rand(n), 'pos': 0},
    view={'type': 'containers', 'items': [{'expr': 'arr', 'kind': 'list', 'label': 'arr', 'at': 'i'},
                                          {'expr': 'crr', 'kind': 'list', 'label': 'crr (new)', 'at': 'j'}]},
    desc=['pos counts from 0. Copy every element except the one at pos into a new array of n - 1 slots.',
          'i walks arr, j walks crr and only moves when something is copied. O(n) time and space.'],
    pseudo='''
        j <- 0
        for i from 0 to n - 1
            if i = pos: skip it
            crr[j] <- arr[i]; j <- j + 1
    ''',
    python='''
        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            pos = params['pos']
            crr = [None] * (n - 1)                    # @c 17
            j = 0                                     # @c 19 @p 1
            for i in range(n):                        # @c 19 @p 2
                if pos == i:                          # @c 20 @p 3 @if pos == i => Skip arr[{i}] = {arr[i]} | Keep arr[{i}] = {arr[i]}
                    continue                          # @c 21 @p 3
                crr[j] = arr[i]; j += 1               # @c 23 @p 4
            return crr                                # @c 30
    ''',
)

MERGE_TWO_ARRAYS = entry(
    id='merge-two-arrays', name='Merge Two Arrays (Sort, Then Merge)', category=ARRAYS, source='Lab Work/Merge_Two_Array.cpp',
    complexity=('O(n² + m²)', 'O(n² + m²)', 'O(n² + m²)', 'O(n + m)'),
    default_input={'a': [7, 3, 9, 1], 'b': [8, 2, 6]},
    bench=lambda n: {'a': _rand(n), 'b': _rand(n + 1)},
    view={'type': 'containers', 'items': [{'expr': '^arr', 'kind': 'list', 'label': 'arr', 'at': '^i'},
                                          {'expr': '^crr', 'kind': 'list', 'label': 'crr', 'at': '^j'},
                                          {'expr': '^trr', 'kind': 'list', 'label': 'merged', 'at': '^k'}]},
    desc=['Sort both arrays with bubble sort.',
          'Merge them: compare the fronts, copy the smaller into the result and move past it.',
          'When one array runs out, copy the rest of the other.',
          'The merge is O(n + m); the bubble sorts make the whole program O(n² + m²).'],
    pseudo='''
        bubble_sort(arr); bubble_sort(crr)
        i, j, k <- 0
        while i < n and j < m
            if arr[i] >= crr[j]: trr[k++] <- crr[j++]
            else: trr[k++] <- arr[i++]
        copy what is left of arr, then of crr
    ''',
    python='''
        def bubble_sort(arr, n):
            for i in range(n - 1):                    # @c 6 @p 1
                for j in range(n - i - 1):            # @c 7 @p 1
                    if arr[j] > arr[j + 1]:           # @c 8 @p 1
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]   # @c 9 @p 1


        def execute(params):
            arr, n = list(params['a']), len(params['a'])
            crr, m = list(params['b']), len(params['b'])
            bubble_sort(arr, n)                       # @c 38 @p 1 @say arr sorted: {arr}
            bubble_sort(crr, m)                       # @c 39 @p 1 @say crr sorted: {crr}
            trr = [None] * (m + n)                    # @c 41 @p 2
            k = i = j = 0                             # @c 42 @p 2
            while i < n and j < m:                    # @c 44 @p 3
                if arr[i] >= crr[j]:                  # @c 46 @p 4 @if arr[i] >= crr[j] => {crr[j]} <= {arr[i]}: take {crr[j]} | {arr[i]} < {crr[j]}: take {arr[i]}
                    trr[k] = crr[j]; k += 1; j += 1   # @c 47 @p 4
                elif arr[i] <= crr[j]:                # @c 49 @p 5
                    trr[k] = arr[i]; k += 1; i += 1   # @c 50 @p 5
            while i < n:                              # @c 54 @p 6
                trr[k] = arr[i]; k += 1; i += 1       # @c 55 @p 6
            while j < m:                              # @c 58 @p 6
                trr[k] = crr[j]; k += 1; j += 1       # @c 59 @p 6
            return trr                                # @c 68
    ''',
)

# ─── Searching ──────────────────────────────────────────────────────────────

BINARY_SEARCH_RECURSIVE = entry(
    id='binary-search-recursive', name='Binary Search (Recursive)', category=SEARCH, source='Searching/binary_search_recursive.cpp',
    complexity=('O(1)', 'O(log n)', 'O(log n)', 'O(log n)'),
    default_input={'v': [1, 2, 5, 14, 20, 70], 'key': 2},
    bench=lambda n: {'v': list(range(0, 2 * n, 2)), 'key': 2 * n - 2},
    view=_arr_view('low', 'high', 'mid', expr='v', extras=[{'expr': 'x', 'label': 'key', 'kind': 'value'}]),
    desc=['The array is sorted. Look at the middle of the range low..high.',
          'Equal: found. Middle too big: search the left half. Too small: search the right half.',
          'An empty range (high < low) means the key is not there: -1.',
          'Each call halves the range: O(log n) calls.'],
    pseudo='''
        binarySearch(v, low, high, x)
            if high >= low
                mid <- low + (high - low) / 2
                if v[mid] = x: return mid
                if v[mid] > x: return binarySearch(v, low, mid - 1, x)
                return binarySearch(v, mid + 1, high, x)
            return -1
    ''',
    python='''
        def binary_search(v, low, high, x):
            if high >= low:                           # @c 9 @p 2 @if high >= low => Range [{low}..{high}] | The range is empty: {x} is not here
                mid = low + (high - low) // 2         # @c 10 @p 3 @say mid = {mid}, v[mid] = {v[mid]}
                if v[mid] == x:                       # @c 11 @p 4 @if v[mid] == x => Found {x} at index {mid} | {v[mid]} is not {x}
                    return mid                        # @c 12 @p 4
                if v[mid] > x:                        # @c 14 @p 5 @if v[mid] > x => {v[mid]} > {x}: search the left half | {v[mid]} < {x}: search the right half
                    return binary_search(v, low, mid - 1, x)   # @c 15 @p 5
                return binary_search(v, mid + 1, high, x)      # @c 17 @p 6
            return -1                                 # @c 19 @p 7


        def execute(params):
            v, key = list(params['v']), params['key']
            size = len(v)                             # @c 28
            result = binary_search(v, 0, size - 1, key)   # @c 30 @say binarySearch = {result}
            return result                             # @c 32
    ''',
)

BINARY_SEARCH_QUERIES = entry(
    id='binary-search-queries', name='Binary Search Queries', category=SEARCH, source='Searching/binary_search_extend.cpp',
    complexity=('O(n log n)', 'O(n log n + q log n)', 'O(n log n + q log n)', 'O(1)'),
    default_input={'arr': [6, 3, 2, 1, 8], 'queries': [1, 5, 2, 9]},
    bench=lambda n: {'arr': _rand(n), 'queries': _rand(n)},
    view=_arr_view(['low', 'i'], ['high', 'j'], 'mid', extras=[{'expr': 'key', 'label': 'query', 'kind': 'value'}, *_OUT]),
    desc=['Sort the array once, then answer each query with a binary search: YES if the number is present.',
          'Each query looks at the middle of i..j and keeps the half that can still hold the key.',
          'Sorting is O(n log n); each query is O(log n).'],
    pseudo='''
        sort(arr)
        for each query key
            i <- 0; j <- n - 1
            while i <= j
                mid <- (i + j) / 2
                if arr[mid] = key: found; stop
                else if arr[mid] < key: i <- mid + 1
                else: j <- mid - 1
            print YES if found else NO
    ''',
    python='''
        out = []


        def binary_search_query(arr, key):
            i = 0                                     # @c 34 @p 3
            j = len(arr) - 1                          # @c 35 @p 3
            flag = False                              # @c 36 @p 3
            while i <= j:                             # @c 38 @p 4
                mid = (i + j) // 2                    # @c 39 @p 5 @say mid = {mid}, arr[mid] = {arr[mid]}
                if arr[mid] == key:                   # @c 41 @p 6 @if arr[mid] == key => Found {key} | {arr[mid]} is not {key}
                    flag = True                       # @c 42 @p 6
                    break                             # @c 43 @p 6
                elif arr[mid] < key:                  # @c 45 @p 7 @if arr[mid] < key => {arr[mid]} < {key}: go right | {arr[mid]} > {key}: go left
                    i = mid + 1                       # @c 46 @p 7
                elif arr[mid] > key:                  # @c 48 @p 8
                    j = mid - 1                       # @c 49 @p 8
            out.append('YES' if flag else 'NO')       # @c 52 @p 9


        def execute(params):
            arr, queries = list(params['arr']), params['queries']
            arr.sort()                                # @c 66 @p 1 @say Sorted: {arr}
            for a in queries:                         # @c 71 @p 2 @say Query {a}
                binary_search_query(arr, a)           # @c 74 @p 2
            return out                                # @c 77
    ''',
)

TERNARY_SEARCH = entry(
    id='ternary-search', name='Ternary Search', category=SEARCH, source='Searching/ternary_search.cpp',
    complexity=('O(1)', 'O(log n)', 'O(log n)', 'O(1)'),
    default_input={'tests': [{'v': [10, 22, 33, 46, 64], 'x': 33}, {'v': [1, 3, 4, 5, 6], 'x': 0}]},
    bench=lambda n: {'tests': [{'v': list(range(n)), 'x': n - 1}]},
    view=_arr_view(['low', 'l'], ['high', 'r'], 'mid1', 'mid2', expr='v', extras=[{'expr': 'x', 'label': 'key', 'kind': 'value'}, *_OUT]),
    desc=['Split the sorted range l..r into thirds with mid1 and mid2.',
          'If either holds the key, found.',
          'Key below v[mid1]: keep the first third. Above v[mid2]: keep the last third. Otherwise keep the middle third.',
          'Each round keeps a third: O(log₃ n) rounds.'],
    pseudo='''
        l <- 0; r <- n - 1
        while l <= r
            mid1 <- l + (r - l) / 3
            mid2 <- r - (r - l) / 3
            if v[mid1] = x or v[mid2] = x: return true
            if x < v[mid1]: r <- mid1 - 1
            else if x > v[mid2]: l <- mid2 + 1
            else: l <- mid1 + 1; r <- mid2 - 1
        return false
    ''',
    python='''
        out = []


        def ternary_search(v, x):
            l = 0                                     # @c 9 @p 1
            r = len(v) - 1                            # @c 10 @p 1
            while l <= r:                             # @c 12 @p 2
                mid1 = l + (r - l) // 3               # @c 13 @p 3
                mid2 = r - (r - l) // 3               # @c 14 @p 4 @say mid1 = {mid1} ({v[mid1]}), mid2 = {mid2} ({v[mid2]})
                if v[mid1] == x or v[mid2] == x:      # @c 16 @p 5 @if v[mid1] == x or v[mid2] == x => Found {x} | Neither is {x}
                    return True                       # @c 17 @p 5
                if x < v[mid1]:                       # @c 20 @p 6 @if x < v[mid1] => {x} < {v[mid1]}: keep the first third | Not in the first third
                    r = mid1 - 1                      # @c 21 @p 6
                elif x > v[mid2]:                     # @c 23 @p 7 @if x > v[mid2] => {x} > {v[mid2]}: keep the last third | Keep the middle third
                    l = mid2 + 1                      # @c 24 @p 7
                else:
                    l = mid1 + 1                      # @c 27 @p 8
                    r = mid2 - 1                      # @c 28 @p 8
            return False                              # @c 32 @p 9


        def execute(params):
            tests = params['tests']
            for t in tests:                           # @c 42
                v, x = t['v'], t['x']                 # @c 40
                out.append('true' if ternary_search(v, x) else 'false')   # @c 42
            return out                                # @c 48
    ''',
)

LINEAR_FREQ = entry(
    id='linear-search-frequency', name='Linear Search: All Indices and Frequency', category=SEARCH, source='Lab Work/Linear_Search_freq.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [4, 7, 2, 7, 9, 7], 'key': 7},
    bench=lambda n: {'arr': _rand(n, 1, 5), 'key': 3},
    view=_arr_view('i', extras=[{'expr': 'key', 'label': 'key', 'kind': 'value'}, {'expr': 'count', 'label': 'count', 'kind': 'value'}, *_OUT]),
    desc=['Check every element against the key.', 'Print the index of each match and count them.',
          'At the end print the frequency, or "Key Not Found". Always O(n): it never stops early.'],
    pseudo='''
        count <- 0
        for i from 0 to n - 1
            if arr[i] = key: print i; count <- count + 1
        if count > 0: print count
        else: print "Key Not Found"
    ''',
    python='''
        out = []


        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            key = params['key']
            flag = 0; count = 0                       # @c 19 @p 1
            for i in range(n):                        # @c 21 @p 2
                if arr[i] == key:                     # @c 22 @p 3 @if arr[i] == key => arr[{i}] matches {key} | arr[{i}] = {arr[i]}
                    if count == 0:                    # @c 23 @p 3
                        out.append('Index :')         # @c 24 @p 3
                    flag = 1                          # @c 26 @p 3
                    out.append(i)                     # @c 27 @p 3
                    count += 1                        # @c 28 @p 3 @say {count} found so far
            if flag == 1:                             # @c 32 @p 4
                out.append('Frequency of the key : ' + str(count))   # @c 35 @p 4
            else:
                out.append('Key Not Found')           # @c 40 @p 5
            return out                                # @c 43
    ''',
)

LINEAR_REPLACE = entry(
    id='linear-search-replace', name='Linear Search and Replace', category=SEARCH, source='Lab Work/Linear_Search_replace.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'arr': [4, 7, 2, 7, 9], 'key': 7, 'val': 0},
    bench=lambda n: {'arr': _rand(n, 1, 5), 'key': 3, 'val': 0},
    view=_arr_view('i', extras=[{'expr': 'key', 'label': 'key', 'kind': 'value'}, *_OUT]),
    desc=['Check every element against the key and replace each match with the new value, printing its index.',
          'Print the changed array, or "Key Not Found".',
          '"Index :" is printed once, before the first match; every match is replaced. O(n).'],
    pseudo='''
        for i from 0 to n - 1
            if arr[i] = key: print i; arr[i] <- val; found <- true
        if found: print arr
        else: print "Key Not Found"
    ''',
    python='''
        out = []


        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            key, val = params['key'], params['val']
            count = 0; flag = 0                       # @c 21 @p 1
            for i in range(n):                        # @c 23 @p 1
                if arr[i] == key:                     # @c 24 @p 2 @if arr[i] == key => arr[{i}] matches {key}: replace it | arr[{i}] = {arr[i]}
                    if count == 0:                    # @c 26 @p 2
                        out.append('Index :')         # @c 27 @p 2
                    out.append(i)                     # @c 29 @p 2
                    arr[i] = val                      # @c 30 @p 2 @say arr[{i}] = {val}
                    flag = 1                          # @c 31 @p 2
                    count += 1                        # @c "count++;" @p 2
            if flag == 1:                             # @c 37 @p 3
                out.append(list(arr))                 # @c 40 @p 3
            else:
                out.append('Key Not Found')           # @c 45 @p 4
            return out                                # @c 47
    ''',
)

# ─── Sorting variants ───────────────────────────────────────────────────────

_QS_DEFAULT = [100, 20, 10, 40, 20, 50, 70, 30, 90, 80]

QUICK_FIRST = entry(
    id='quick-sort-first-pivot', name='Quick Sort (First Element as Pivot)', category=SORT,
    source='Lab Work/quick_sort_pivot_starting_index.cpp',
    complexity=('O(n log n)', 'O(n log n)', 'O(n²)', 'O(log n)'),
    default_input={'arr': _QS_DEFAULT}, bench=lambda n: {'arr': _rand(n)},
    view=_arr_view(['low', 'si'], ['high', 'ei'], ['pi', 'si + 0 * pivot'], 'i', 'j', extras=[]),
    desc=['Partition around the first element of the range, arr[si].',
          'i marks the end of the "≤ pivot" block. Every arr[j] ≤ pivot is swapped into it.',
          'Finally swap the pivot into place at i: everything left of it is ≤ it, everything right is larger.',
          'Sort both sides recursively. An already sorted array makes every split one-sided: O(n²).'],
    pseudo='''
        partition(arr, si, ei)
            pivot <- arr[si]; i <- si
            for j from si + 1 to ei
                if arr[j] <= pivot: i <- i + 1; swap(arr[i], arr[j])
            swap(arr[si], arr[i])
            return i
        quickSort(arr, si, ei)
            if si >= ei: return
            p <- partition(arr, si, ei)
            quickSort(arr, si, p - 1); quickSort(arr, p + 1, ei)
    ''',
    python='''
        def partition(arr, si, ei):
            pivot = arr[si]                           # @c 7 @p 2 @say The pivot is arr[{si}] = {pivot}
            i = si                                    # @c 8 @p 2
            for j in range(si + 1, ei + 1):           # @c 10 @p 3
                if arr[j] <= pivot:                   # @c 11 @p 4 @if arr[j] <= pivot => {arr[j]} <= {pivot}: move it left | {arr[j]} > {pivot}: leave it
                    i += 1                            # @c 12 @p 4
                    arr[i], arr[j] = arr[j], arr[i]   # @c 13 @p 4
            arr[si], arr[i] = arr[i], arr[si]         # @c 17 @p 5 @say The pivot {arr[i]} lands at index {i}
            return i                                  # @c 19 @p 6


        def quick_sort(arr, si, ei):
            if si >= ei:                              # @c 23 @p 8
                return                                # @c 24 @p 8
            pivot_index = partition(arr, si, ei)      # @c 26 @p 9 @say Pivot fixed at index {pivot_index}
            quick_sort(arr, si, pivot_index - 1)      # @c 27 @p 10
            quick_sort(arr, pivot_index + 1, ei)      # @c 28 @p 10


        def execute(params):
            arr = list(params['arr'])
            size = len(arr)                           # @c 34
            quick_sort(arr, 0, size - 1)              # @c 36
            return arr                                # @c 43
    ''',
)

QUICK_MIDDLE = entry(
    id='quick-sort-middle-pivot', name='Quick Sort (Middle Element as Pivot)', category=SORT,
    source='Lab Work/quick_sort_pivot_middle_index.cpp',
    complexity=('O(n log n)', 'O(n log n)', 'O(n²)', 'O(log n)'),
    default_input={'arr': _QS_DEFAULT}, bench=lambda n: {'arr': _rand(n)},
    view=_arr_view(['low', 'si'], ['high', 'ei'], ['pi', 'ei + 0 * pivot'], 'mid', 'i', 'j', extras=[]),
    desc=['Pick the middle element of the range as the pivot and swap it to the end.',
          'Then partition as usual (Lomuto): every arr[j] ≤ pivot joins the block ending at i.',
          'Swap the pivot from the end into place after that block.',
          'A middle pivot keeps already sorted input balanced, avoiding the O(n²) case of a first or last pivot there.'],
    pseudo='''
        partition(arr, si, ei)
            mid <- si + (ei - si) / 2
            swap(arr[mid], arr[ei])
            pivot <- arr[ei]; i <- si - 1
            for j from si to ei - 1
                if arr[j] <= pivot: i <- i + 1; swap(arr[i], arr[j])
            i <- i + 1; swap(arr[i], arr[ei])
            return i
        quickSort(arr, si, ei): as usual, recursing on both sides of the pivot
    ''',
    python='''
        def partition(arr, si, ei):
            mid = si + (ei - si) // 2                 # @c 7 @p 2 @say The middle index is {mid} ({arr[mid]})
            arr[mid], arr[ei] = arr[ei], arr[mid]     # @c 8 @p 3 @say Move the pivot {arr[ei]} to the end
            i = si - 1                                # @c 10 @p 4
            pivot = arr[ei]                           # @c 11 @p 4
            for j in range(si, ei):                   # @c 13 @p 5
                if arr[j] <= pivot:                   # @c 14 @p 6 @if arr[j] <= pivot => {arr[j]} <= {pivot}: move it left | {arr[j]} > {pivot}: leave it
                    i += 1                            # @c 15 @p 6
                    arr[i], arr[j] = arr[j], arr[i]   # @c 16 @p 6
            i += 1                                    # @c 20 @p 7
            arr[i], arr[ei] = arr[ei], arr[i]         # @c 21 @p 7 @say The pivot {arr[i]} lands at index {i}
            return i                                  # @c 23 @p 8


        def quick_sort(arr, si, ei):
            if si >= ei:                              # @c 27 @p 9
                return                                # @c 28 @p 9
            pivot_index = partition(arr, si, ei)      # @c 30 @p 9 @say Pivot fixed at index {pivot_index}
            quick_sort(arr, si, pivot_index - 1)      # @c 31 @p 9
            quick_sort(arr, pivot_index + 1, ei)      # @c 32 @p 9


        def execute(params):
            arr = list(params['arr'])
            size = len(arr)                           # @c 38
            quick_sort(arr, 0, size - 1)              # @c 40
            return arr                                # @c 47
    ''',
)

ADAPTIVE_SORT = entry(
    id='adaptive-sort', name='Adaptive Sort (Counting or Insertion)', category=SORT, source='Lab Work/adaptive_sort.cpp',
    complexity=('O(n)', 'O(n + r) or O(n²)', 'O(n²)', 'O(n + r)'),
    default_input={'vec': [4, 2, 7, 1, 3, 2, 5]},
    bench=lambda n: {'vec': _rand(n, 0, 2 * n)},
    view=_arr_view('i', 'j', expr=['ans', 'vec'], extras=[{'expr': 'r', 'label': 'range r', 'kind': 'value'}]),
    desc=['Measure the value range r = max - min + 1.',
          'If r ≤ 2n, counting sort is cheap: count each value, take running totals, and place each value from the right (stable). O(n + r).',
          'Otherwise the values are spread out, so use insertion sort instead: O(n²) worst case, O(n) when nearly sorted.'],
    pseudo='''
        r <- max - min + 1
        if r <= 2n
            count each value - min in freq (r slots); prefix-sum freq
            for i from n - 1 down to 0: ans[--freq[vec[i] - min]] <- vec[i]
        else
            for i from 1 to n - 1
                j <- i
                while j > 0 and vec[j] < vec[j - 1]: swap them; j <- j - 1
    ''',
    python='''
        def adaptive_sort(vec, n):
            if n == 0:                                # @c "if(n == 0){ cout" @p 1
                return vec                            # @c "if(n == 0){ cout" @p 1
            max_elem = max(vec)                       # @c 10 @p 1
            min_elem = min(vec)                       # @c 11 @p 1
            r = max_elem - min_elem + 1               # @c 13 @p 1 @say The values span r = {r}
            if r <= 2 * n:                            # @c 19 @p 2 @if r <= 2 * n => r = {r} <= 2n = {2 * n}: counting sort | r = {r} > 2n = {2 * n}: insertion sort
                freq = [0] * r                        # @c 21 @p 3
                for i in range(n):                    # @c 22 @p 3
                    freq[vec[i] - min_elem] += 1      # @c 23 @p 3
                for i in range(1, r):                 # @c 26 @p 3
                    freq[i] += freq[i - 1]            # @c 27 @p 3
                ans = [-1] * n                        # @c 30 @p 4
                for i in range(n - 1, -1, -1):        # @c 31 @p 4
                    freq[vec[i] - min_elem] -= 1      # @c 32 @p 4
                    ans[freq[vec[i] - min_elem]] = vec[i]   # @c 32 @p 4 @say Place {vec[i]} at index {freq[vec[i] - min_elem]}
                return ans                            # @c 38
            else:
                for i in range(1, n):                 # @c 51 @p 6
                    j = i                             # @c 52 @p 7
                    while j and vec[j] < vec[j - 1]:  # @c 54 @p 8
                        vec[j], vec[j - 1] = vec[j - 1], vec[j]   # @c 55 @p 8
                        j -= 1                        # @c 57 @p 8
                return vec                            # @c 62


        def execute(params):
            vec, n = list(params['vec']), len(params['vec'])
            result = adaptive_sort(vec, n)            # @c 86 @say Sorted: {result}
            return result                             # @c 88
    ''',
)

COUNTING_NEGATIVE = entry(
    id='counting-sort-negative', name='Counting Sort with Negative Numbers', category=LINEAR,
    source='Lab Work/count_sort_on_negative_numbers.cpp',
    complexity=('O(n + k)', 'O(n + k)', 'O(n + k)', 'O(n + k)'),
    default_input={'v': [5, -4, 1, -2, 2, 9, 6, -1, 0, -1, 2]},
    bench=lambda n: {'v': _rand(n, -n, n)},
    view={'type': 'containers', 'items': [{'expr': 'v', 'kind': 'list', 'label': 'v', 'at': 'i'},
                                          {'expr': 'freq', 'kind': 'list', 'label': 'freq'},
                                          {'expr': 'ans', 'kind': 'list', 'label': 'ans'}], 'extras': _OUT},
    desc=['Counting sort needs indices from 0, so first subtract the minimum from every value: the smallest becomes 0.',
          'Count each value, then turn the counts into running totals (where each value\'s block ends).',
          'Place values from the right into ans at --freq[value]: stable.',
          'Add the minimum back. O(n + k), where k is the value range.'],
    pseudo='''
        min <- smallest value; subtract min from every value
        freq[x] <- how many times x appears
        freq[x] <- freq[x] + freq[x - 1] for x from 1 up
        for i from n - 1 down to 0: ans[--freq[v[i]]] <- v[i]
        add min back to every ans[i]
    ''',
    python='''
        out = []


        def count_sort(v):
            min_ele = min(v)                          # @c 9 @p 1 @say The minimum is {min_ele}
            for i in range(len(v)):                   # @c 10 @p 1
                v[i] -= min_ele                       # @c 11 @p 1
            out.append(list(v))                       # @c 13 @p 1 @say Shifted: {v}
            max_ele = max(v)                          # @c 17 @p 2
            freq = [0] * (max_ele + 1)                # @c 18 @p 2
            for i in range(len(v)):                   # @c 19 @p 2
                freq[v[i]] += 1                       # @c 20 @p 2
            for i in range(1, len(freq)):             # @c 22 @p 3
                freq[i] += freq[i - 1]                # @c 23 @p 3
            ans = [0] * len(v)                        # @c 25 @p 4
            for i in range(len(v) - 1, -1, -1):       # @c 26 @p 4
                freq[v[i]] -= 1                       # @c 27 @p 4
                ans[freq[v[i]]] = v[i]                # @c 27 @p 4 @say Place {v[i]} at index {freq[v[i]]}
            for i in range(len(ans)):                 # @c 29 @p 5
                ans[i] += min_ele                     # @c 30 @p 5
            return ans                                # @c 32 @p 5


        def execute(params):
            v = list(params['v'])
            ans = count_sort(v)                       # @c 41 @say Sorted: {ans}
            out.append(ans)                           # @c 42
            return ans                                # @c 47
    ''',
)

ENTRIES = [ARRAY_TRAVERSAL, ARRAY_REVERSE, ARRAY_INSERTION, ARRAY_INSERTION_NEW, ARRAY_DELETION, ARRAY_DELETION_VALUE,
           ARRAY_DELETION_NEW, MERGE_TWO_ARRAYS, BINARY_SEARCH_RECURSIVE, BINARY_SEARCH_QUERIES, TERNARY_SEARCH,
           LINEAR_FREQ, LINEAR_REPLACE, QUICK_FIRST, QUICK_MIDDLE, ADAPTIVE_SORT, COUNTING_NEGATIVE]
