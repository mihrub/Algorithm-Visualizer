"""Divide and Conquer/ (the pieces and variants of merge sort, inversions) and
Matrix Multiplication/ (iterative and divide-and-conquer)."""
import random

from . import entry

CAT = 'Divide & Conquer'
_QS = [100, 20, 10, 40, 20, 50, 70, 30, 90, 80]


def _rand(n):
    rnd = random.Random(n)
    return [rnd.randint(1, 99) for _ in range(n)]


def _distinct(n):
    return random.Random(n).sample(range(1, 10 * n), n)


MERGE_DIVIDE = entry(
    id='merge-sort-divide', name='Merge Sort: the Divide Step', category=CAT, source='Divide and Conquer/divide.cpp',
    complexity=('O(n log n)', 'O(n log n)', 'O(n log n)', 'O(log n)'),
    default_input={'arr': [5, 2, 9, 1, 5, 6]}, bench=lambda n: {'arr': _rand(n)},
    view={'type': '1d_array', 'expr': 'arr', 'pointers': [['low', 'left'], ['high', 'right'], 'mid'],
          'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=['Only the splitting half of merge sort: print the current range, then split it at the middle.',
          'Recurse on the left half, then the right half, until a range has one element.',
          'The printed lines show the recursion tree in pre-order: log n levels deep, n elements per level.'],
    pseudo='''
        divide(arr, left, right)
            print arr[left..right]
            if left >= right: return
            mid <- (left + right) / 2
            divide(arr, left, mid)
            divide(arr, mid + 1, right)
    ''',
    python='''
        out = []


        def divide(arr, left, right):
            out.append(arr[left:right + 1])           # @c "cout << arr[i]" @p 2 @say Print [{left}..{right}]: {arr[left:right + 1]}
            if left >= right:                         # @c "if(left>=right){" @p 3 @if left >= right => One element: stop | Split [{left}..{right}]
                return                                # @c "return;" @p 3
            mid = (left + right) // 2                 # @c "int mid = (left+right)/2;" @p 4 @say mid = {mid}
            divide(arr, left, mid)                    # @c "divide(arr,left,mid);" @p 5
            divide(arr, mid + 1, right)               # @c "divide(arr,mid+1,right);" @p 6


        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            divide(arr, 0, n - 1)                     # @c "divide(arr,0,n-1);"
            return out                                # @c "return 0;"
    ''',
)

MERGE_CONQUER = entry(
    id='merge-two-sorted-arrays', name='Merge Sort: the Conquer Step (Merge Two Sorted Arrays)', category=CAT,
    source='Divide and Conquer/conquer.cpp',
    complexity=('O(n + m)', 'O(n + m)', 'O(n + m)', 'O(n + m)'),
    default_input={'a': [1, 4, 7, 9], 'b': [2, 3, 8]},
    bench=lambda n: {'a': sorted(_rand(n)), 'b': sorted(_rand(n + 1))},
    view={'type': 'containers', 'items': [{'expr': 'a', 'kind': 'list', 'label': 'a', 'at': 'i'},
                                          {'expr': 'b', 'kind': 'list', 'label': 'b', 'at': 'j'},
                                          {'expr': 'c', 'kind': 'list', 'label': 'c (merged)', 'at': 'current'}]},
    desc=['Both arrays are already sorted. Compare their fronts and copy the smaller into c.',
          'Advance in the array that gave up the value; on a tie the value from a goes first.',
          'When one array is used up, copy the rest of the other.',
          'Every element is copied once: O(n + m). This is the step merge sort repeats at every level.'],
    pseudo='''
        i, j, current <- 0
        while i < n and j < m
            if a[i] > b[j]: c[current++] <- b[j++]
            else: c[current++] <- a[i++]
        copy the rest of a, then of b
    ''',
    python='''
        out = []


        def conquer(a, b, n, m):
            c = [None] * (n + m)                      # @c "int c[n+m];" @p 1
            i = 0; j = 0; current = 0                 # @c "int i = 0, j = 0, current = 0;" @p 1
            while i < n and j < m:                    # @c "while(i<n && j<m){" @p 2
                if a[i] > b[j]:                       # @c "if(a[i] > b[j]){" @p 3 @if a[i] > b[j] => {b[j]} < {a[i]}: take {b[j]} | {a[i]} <= {b[j]}: take {a[i]}
                    c[current] = b[j]; current += 1; j += 1   # @c "c[current++] = b[j++];"#1 @p 3
                else:
                    c[current] = a[i]; current += 1; i += 1   # @c "c[current++] = a[i++];"#1 @p 4
            while i < n:                              # @c "while(i<n){" @p 5
                c[current] = a[i]; current += 1; i += 1       # @c "c[current++] = a[i++];"#2 @p 5
            while j < m:                              # @c "while(j<m){" @p 5
                c[current] = b[j]; current += 1; j += 1       # @c "c[current++] = b[j++];"#2 @p 5
            out.extend(c)                             # @c "cout << c[k]" @say Merged: {c}


        def execute(params):
            a, n = list(params['a']), len(params['a'])
            b, m = list(params['b']), len(params['b'])
            conquer(a, b, n, m)                       # @c "conquer(a,b,n,m);"
            return out                                # @c "return 0;"
    ''',
)

COUNT_INVERSIONS = entry(
    id='count-inversions', name='Count Inversions (Merge Sort)', category=CAT, source='Divide and Conquer/count_inversions.cpp',
    complexity=('O(n log n)', 'O(n log n)', 'O(n log n)', 'O(n)'),
    default_input={'arr': [6, 3, 5, 2, 7]}, bench=lambda n: {'arr': _distinct(n)},
    view={'type': '1d_array', 'expr': 'arr', 'pointers': [['low', 'si'], ['high', 'ei'], 'mid'],
          'extras': [{'expr': 'temp', 'label': 'temp'}, {'expr': 'inversionCount', 'label': 'inversions here', 'kind': 'value'}]},
    desc=['An inversion is a pair i < j with arr[i] > arr[j]. Count them while merge sorting.',
          'When merge takes arr[j] from the right half before arr[i], arr[j] is smaller than every element left in the left half: mid - i + 1 inversions at once.',
          'Total = inversions inside the left half + inside the right half + across the halves. O(n log n) instead of checking all pairs.',
          'Equal values are not an inversion: on a tie the left one is taken first.'],
    pseudo='''
        mergesort(arr, si, ei)
            if si < ei
                mid <- (si + ei) / 2
                left <- mergesort(arr, si, mid)
                right <- mergesort(arr, mid + 1, ei)
                cross <- merge(arr, si, ei, mid)
                return left + right + cross
            return 0
        merge: when arr[j] (right) < arr[i] (left), add mid - i + 1 (a tie takes the left one)
    ''',
    python='''
        def merge(arr, si, ei, mid):
            temp = []                                 # @c 7 @p 9
            i = si                                    # @c 8 @p 9
            j = mid + 1                               # @c 9 @p 9
            inversionCount = 0                        # @c 10 @p 9
            while i <= mid and j <= ei:               # @c 12 @p 9
                if arr[i] <= arr[j]:                  # @c 14 @p 9 @if arr[i] <= arr[j] => {arr[i]} <= {arr[j]}: no inversion | {arr[j]} < {arr[i]}: inversions
                    temp.append(arr[i]); i += 1       # @c 15 @p 9
                elif arr[i] > arr[j]:                 # @c 18 @p 9
                    temp.append(arr[j]); j += 1       # @c 19 @p 9
                    inversionCount += (mid - i + 1)   # @c 20 @p 9 @say {temp[-1]} jumps {mid - i + 1} larger values on the left: {inversionCount} so far
            while i <= mid:                           # @c 24 @p 9
                temp.append(arr[i]); i += 1           # @c 25 @p 9
            while j <= ei:                            # @c 28 @p 9
                temp.append(arr[j]); j += 1           # @c 29 @p 9
            x = 0                                     # @c 32 @p 9
            for k in range(si, ei + 1):               # @c 32 @p 9
                arr[k] = temp[x]; x += 1              # @c 33 @p 9
            return inversionCount                     # @c 35 @p 9


        def mergesort(arr, si, ei):
            if si < ei:                               # @c 40 @p 2 @if si < ei => Range [{si}..{ei}] | One element: 0 inversions
                mid = si + (ei - si) // 2             # @c 41 @p 3
                leftInversion = mergesort(arr, si, mid)            # @c 42 @p 4 @say {leftInversion} inversions inside [{si}..{mid}]
                rightInversion = mergesort(arr, mid + 1, ei)       # @c 43 @p 5 @say {rightInversion} inversions inside [{mid + 1}..{ei}]
                inversionCount = merge(arr, si, ei, mid)           # @c 44 @p 6 @say {inversionCount} inversions across the halves
                return leftInversion + rightInversion + inversionCount   # @c 45 @p 7
            return 0                                  # @c 47 @p 8


        def execute(params):
            arr, n = list(params['arr']), len(params['arr'])
            inversionCount = mergesort(arr, 0, n - 1) # @c 62 @say {inversionCount} inversions in total
            return inversionCount                     # @c 65
    ''',
)

_PAIRWISE_MERGE_PY = '''
        def merge(arr, si, mid, ei):
            temp = []                                 # @c 6
            i = si                                    # @c 7
            j = mid + 1                               # @c 8
            while i <= mid and j <= ei:               # @c 9
                if arr[i] <= arr[j]:                  # @c 10
                    temp.append(arr[i]); i += 1       # @c 11
                else:
                    temp.append(arr[j]); j += 1       # @c 14
            while i <= mid:                           # @c 17
                temp.append(arr[i]); i += 1           # @c 18
            while j <= ei:                            # @c 20
                temp.append(arr[j]); j += 1           # @c 21
            x = 0                                     # @c 23
            for idx in range(si, ei + 1):             # @c 23
                arr[idx] = temp[x]; x += 1            # @c 24 @say [{si}..{ei}] is merged
'''


def _multi(*, id, name, source, ways, together, py, lines, pseudo, desc):
    mids = ['mid1', 'mid2', 'mid3'][:ways - 1]
    return entry(
        id=id, name=name, category=CAT, source=source,
        complexity=('O(n log n)', 'O(n log n)', 'O(n log n)', 'O(n)'),
        default_input={'arr': _QS}, bench=lambda n: {'arr': _rand(n)},
        view={'type': '1d_array', 'expr': 'arr', 'pointers': [['low', 'si'], ['high', 'ei'], *mids],
              'extras': [{'expr': 'temp', 'label': 'temp'}]},
        desc=desc, pseudo=pseudo,
        python=py + f'''

        def execute(params):
            arr = list(params['arr'])
            size = len(arr)                           # @c {lines['size']}
            {'merge_sort4' if ways == 4 else 'merge_sort3'}{'_together' if together else '_pairwise'}(arr, 0, size - 1)   # @c {lines['call']}
            return arr                                # @c {lines['ret']}
        ''',
    )


MERGE3_PAIRWISE = _multi(
    id='merge-sort-3way-pairwise', name='3-Way Merge Sort (Pairwise Merges)', source='Divide and Conquer/merge_sort_3way_pairwise.cpp',
    ways=3, together=False, lines={'size': 48, 'call': 55, 'ret': 63},
    desc=['Split the range into three thirds at mid1 and mid2 and sort each recursively.',
          'Merge the first two thirds with the ordinary two-way merge, then merge that with the last third.',
          'Fewer levels (log₃ n) but each level still moves every element: O(n log n).'],
    pseudo='''
        mergeSort3(arr, si, ei)
            if si >= ei: return
            mid1 <- si + len/3 - 1; mid2 <- si + 2len/3 - 1
            sort [si..mid1], [mid1+1..mid2], [mid2+1..ei]
            merge(arr, si, mid1, mid2)
            merge(arr, si, mid2, ei)
    ''',
    py=_PAIRWISE_MERGE_PY + '''

        def merge_sort3_pairwise(arr, si, ei):
            if si >= ei:                              # @c 29 @p 2
                return                                # @c 30 @p 2
            length = ei - si + 1                      # @c 33 @p 3
            mid1 = si + length // 3 - 1               # @c 34 @p 3
            mid2 = si + 2 * length // 3 - 1           # @c 35 @p 3 @say Thirds of [{si}..{ei}]: [{si}..{mid1}], [{mid1 + 1}..{mid2}], [{mid2 + 1}..{ei}]
            merge_sort3_pairwise(arr, si, mid1)       # @c 37 @p 4
            merge_sort3_pairwise(arr, mid1 + 1, mid2) # @c 38 @p 4
            merge_sort3_pairwise(arr, mid2 + 1, ei)   # @c 39 @p 4
            merge(arr, si, mid1, mid2)                # @c 41 @p 5
            merge(arr, si, mid2, ei)                  # @c 42 @p 6
''',
)

MERGE3_TOGETHER = _multi(
    id='merge-sort-3way-together', name='3-Way Merge Sort (One Three-Way Merge)', source='Divide and Conquer/merge_sort_3way_together.cpp',
    ways=3, together=True, lines={'size': 53, 'call': 60, 'ret': 68},
    desc=['Split into three thirds and sort each recursively.',
          'Merge all three at once: take the smallest of the three fronts each time (an exhausted third counts as INT_MAX).',
          'O(n log n), with two comparisons per element instead of one.'],
    pseudo='''
        mergeSort3(arr, si, ei)
            if si >= ei: return
            mid1 <- si + len/3 - 1; mid2 <- si + 2len/3 - 1
            sort the three thirds
            merge3: repeatedly take the smallest of arr[i], arr[j], arr[k]
    ''',
    py='''
        INT_MAX = 2147483647


        def merge3(arr, si, mid1, mid2, ei):
            temp = []                                 # @c 7 @p 5
            i = si                                    # @c 8 @p 5
            j = mid1 + 1                              # @c 9 @p 5
            k = mid2 + 1                              # @c 10 @p 5
            while i <= mid1 or j <= mid2 or k <= ei:  # @c 12 @p 5
                vi = arr[i] if i <= mid1 else INT_MAX # @c 14 @p 5
                vj = arr[j] if j <= mid2 else INT_MAX # @c 15 @p 5
                vk = arr[k] if k <= ei else INT_MAX   # @c 16 @p 5
                if vi <= vj and vi <= vk:             # @c 18 @p 5 @if vi <= vj and vi <= vk => Take {vi} from the first third | Not the first third
                    temp.append(arr[i]); i += 1       # @c 19 @p 5
                elif vj <= vi and vj <= vk:           # @c 21 @p 5 @if vj <= vi and vj <= vk => Take {vj} from the second third | Take {vk} from the last third
                    temp.append(arr[j]); j += 1       # @c 22 @p 5
                else:
                    temp.append(arr[k]); k += 1       # @c 25 @p 5
            x = 0                                     # @c 29 @p 5
            for idx in range(si, ei + 1):             # @c 29 @p 5
                arr[idx] = temp[x]; x += 1            # @c 30 @p 5 @say [{si}..{ei}] is merged


        def merge_sort3_together(arr, si, ei):
            if si >= ei:                              # @c 35 @p 2
                return                                # @c 36 @p 2
            length = ei - si + 1                      # @c 39 @p 3
            mid1 = si + length // 3 - 1               # @c 40 @p 3
            mid2 = si + 2 * length // 3 - 1           # @c 41 @p 3
            merge_sort3_together(arr, si, mid1)       # @c 43 @p 4
            merge_sort3_together(arr, mid1 + 1, mid2) # @c 44 @p 4
            merge_sort3_together(arr, mid2 + 1, ei)   # @c 45 @p 4
            merge3(arr, si, mid1, mid2, ei)           # @c 47 @p 5
''',
)

MERGE4_PAIRWISE = _multi(
    id='merge-sort-4way-pairwise', name='4-Way Merge Sort (Pairwise Merges)', source='Divide and Conquer/merge_sort_4way_pairwise.cpp',
    ways=4, together=False, lines={'size': 51, 'call': 58, 'ret': 66},
    desc=['Split the range into four quarters at mid1, mid2 and mid3 and sort each recursively.',
          'Merge them one after another with the two-way merge: first two, then the third, then the fourth.',
          'O(n log n).'],
    pseudo='''
        mergeSort4(arr, si, ei)
            if si >= ei: return
            mid1, mid2, mid3 <- the quarter boundaries
            sort the four quarters
            merge(si, mid1, mid2); merge(si, mid2, mid3); merge(si, mid3, ei)
    ''',
    py=_PAIRWISE_MERGE_PY + '''

        def merge_sort4_pairwise(arr, si, ei):
            if si >= ei:                              # @c 29 @p 2
                return                                # @c 30 @p 2
            length = ei - si + 1                      # @c 33 @p 3
            mid1 = si + length // 4 - 1               # @c 34 @p 3
            mid2 = si + 2 * length // 4 - 1           # @c 35 @p 3
            mid3 = si + 3 * length // 4 - 1           # @c 36 @p 3
            merge_sort4_pairwise(arr, si, mid1)       # @c 38 @p 4
            merge_sort4_pairwise(arr, mid1 + 1, mid2) # @c 39 @p 4
            merge_sort4_pairwise(arr, mid2 + 1, mid3) # @c 40 @p 4
            merge_sort4_pairwise(arr, mid3 + 1, ei)   # @c 41 @p 4
            merge(arr, si, mid1, mid2)                # @c 43 @p 5
            merge(arr, si, mid2, mid3)                # @c 44 @p 5
            merge(arr, si, mid3, ei)                  # @c 45 @p 5
''',
)

MERGE4_TOGETHER = _multi(
    id='merge-sort-4way-together', name='4-Way Merge Sort (One Four-Way Merge)', source='Divide and Conquer/merge_sort_4way_together.cpp',
    ways=4, together=True, lines={'size': 59, 'call': 66, 'ret': 74},
    desc=['Split into four quarters and sort each recursively.',
          'Merge all four at once: each time take the smallest of the four fronts (INT_MAX for an empty quarter).',
          'O(n log n), with three comparisons per element.'],
    pseudo='''
        mergeSort4(arr, si, ei)
            if si >= ei: return
            mid1, mid2, mid3 <- the quarter boundaries
            sort the four quarters
            merge4: repeatedly take the smallest of the four fronts
    ''',
    py='''
        INT_MAX = 2147483647


        def merge4(arr, si, mid1, mid2, mid3, ei):
            temp = []                                 # @c 7 @p 5
            i = si                                    # @c 8 @p 5
            j = mid1 + 1                              # @c 9 @p 5
            k = mid2 + 1                              # @c 10 @p 5
            l = mid3 + 1                              # @c 11 @p 5
            while i <= mid1 or j <= mid2 or k <= mid3 or l <= ei:   # @c 13 @p 5
                vi = arr[i] if i <= mid1 else INT_MAX # @c 14 @p 5
                vj = arr[j] if j <= mid2 else INT_MAX # @c 15 @p 5
                vk = arr[k] if k <= mid3 else INT_MAX # @c 16 @p 5
                vl = arr[l] if l <= ei else INT_MAX   # @c 17 @p 5
                if vi <= vj and vi <= vk and vi <= vl:    # @c 19 @p 5
                    temp.append(arr[i]); i += 1       # @c 20 @p 5 @say Take {temp[-1]} from the first quarter
                elif vj <= vi and vj <= vk and vj <= vl:  # @c 22 @p 5
                    temp.append(arr[j]); j += 1       # @c 23 @p 5 @say Take {temp[-1]} from the second quarter
                elif vk <= vi and vk <= vj and vk <= vl:  # @c 25 @p 5
                    temp.append(arr[k]); k += 1       # @c 26 @p 5 @say Take {temp[-1]} from the third quarter
                else:
                    temp.append(arr[l]); l += 1       # @c 29 @p 5 @say Take {temp[-1]} from the last quarter
            x = 0                                     # @c 33 @p 5
            for idx in range(si, ei + 1):             # @c 33 @p 5
                arr[idx] = temp[x]; x += 1            # @c 34 @p 5 @say [{si}..{ei}] is merged


        def merge_sort4_together(arr, si, ei):
            if si >= ei:                              # @c 39 @p 2
                return                                # @c 40 @p 2
            length = ei - si + 1                      # @c 43 @p 3
            mid1 = si + length // 4 - 1               # @c 44 @p 3
            mid2 = si + 2 * length // 4 - 1           # @c 45 @p 3
            mid3 = si + 3 * length // 4 - 1           # @c 46 @p 3
            merge_sort4_together(arr, si, mid1)       # @c 48 @p 4
            merge_sort4_together(arr, mid1 + 1, mid2) # @c 49 @p 4
            merge_sort4_together(arr, mid2 + 1, mid3) # @c 50 @p 4
            merge_sort4_together(arr, mid3 + 1, ei)   # @c 51 @p 4
            merge4(arr, si, mid1, mid2, mid3, ei)     # @c 53 @p 5
''',
)

MATRIX_ITERATIVE = entry(
    id='matrix-multiplication-iterative', name='Matrix Multiplication (Iterative)', category=CAT,
    source='Matrix Multiplication/matrix_multiplication_iterative.cpp',
    complexity=('O(n·m·p)', 'O(n·m·p)', 'O(n·m·p)', 'O(n·p)'),
    default_input={'a': [[1, 2, 3], [4, 5, 6]], 'b': [[7, 8], [9, 10], [11, 12]]},
    bench=lambda n: {'a': [[(i + j) % 5 for j in range(max(2, n // 8))] for i in range(max(2, n // 8))],
                     'b': [[(i * j) % 5 for j in range(max(2, n // 8))] for i in range(max(2, n // 8))]},
    view={'type': '2d_matrix', 'expr': 'c', 'pointers': [['row', 'i'], ['col', 'j']],
          'extras': [{'expr': 'k', 'label': 'k', 'kind': 'value'}, {'expr': 'a', 'label': 'a', 'kind': 'value'}, {'expr': 'b', 'label': 'b', 'kind': 'value'}]},
    desc=['C = A × B, with A n × m and B m × p: C is n × p.',
          'C[i][j] is the dot product of row i of A and column j of B: the sum of A[i][k] · B[k][j] for every k.',
          'Three nested loops: O(n·m·p), O(n³) for square matrices.'],
    pseudo='''
        c <- n × p zeros
        for i from 0 to n - 1
            for j from 0 to p - 1
                for k from 0 to m - 1
                    c[i][j] <- c[i][j] + a[i][k] · b[k][j]
    ''',
    python='''
        def matrix_multiplication_itr(a, b):
            n = len(a)                                # @c 6 @p 1
            m = len(a[0])                             # @c 7 @p 1
            p = len(b[0])                             # @c 8 @p 1
            c = [[0] * p for _ in range(n)]           # @c 9 @p 1
            for i in range(n):                        # @c 10 @p 2
                for j in range(p):                    # @c 11 @p 3
                    for k in range(m):                # @c 12 @p 4
                        c[i][j] += a[i][k] * b[k][j]  # @c 13 @p 5 @say c[{i}][{j}] += {a[i][k]} × {b[k][j]} = {c[i][j]}
            return c                                  # @c 17


        def execute(params):
            a, b = params['a'], params['b']
            c = matrix_multiplication_itr(a, b)       # @c 49 @say C = {c}
            return c                                  # @c 58
    ''',
)

MATRIX_DC = entry(
    id='matrix-multiplication-dc', name='Matrix Multiplication (Divide and Conquer)', category=CAT,
    source='Matrix Multiplication/matrix_multiplication_divide_and_conquer.cpp',
    complexity=('O(n³)', 'O(n³)', 'O(n³)', 'O(n² log n)'),
    default_input={'a': [[1, 2], [3, 4]], 'b': [[5, 6], [7, 8]]},
    bench=lambda n: {'a': [[(i + j) % 5 for j in range(2)] for i in range(2)], 'b': [[(i * j + 1) % 5 for j in range(2)] for i in range(2)]},
    bench_sizes=[2, 3, 4, 5],
    view={'type': 'containers', 'items': [{'expr': 'a', 'kind': 'value', 'label': 'A (this call)'},
                                          {'expr': 'b', 'kind': 'value', 'label': 'B (this call)'},
                                          {'expr': ['c', 'c22', 'c21', 'c12', 'c11'], 'kind': 'value', 'label': 'result so far'},
                                          {'expr': '@calls', 'kind': 'stack', 'label': 'calls in progress'}]},
    desc=['Split each n × n matrix into four n/2 × n/2 blocks.',
          'Each block of C is the sum of two block products: C11 = A11·B11 + A12·B21, and so on: 8 half-size multiplications.',
          'A 1 × 1 matrix is a single multiplication.',
          'T(n) = 8T(n/2) + O(n²) = O(n³): no faster than the loops (Strassen gets it to 7 products). The size must be a power of two.'],
    pseudo='''
        multiply(A, B)
            if n = 1: return [[a·b]]
            split A and B into four n/2 blocks
            C11 <- A11·B11 + A12·B21
            C12 <- A11·B12 + A12·B22
            C21 <- A21·B11 + A22·B21
            C22 <- A21·B12 + A22·B22
            join the four blocks into C
    ''',
    python='''
        def add_matrix(a, b):
            n = len(a)                                # @c 7
            c = [[0] * n for _ in range(n)]           # @c 8
            for i in range(n):                        # @c 9
                for j in range(n):                    # @c 10
                    c[i][j] = a[i][j] + b[i][j]       # @c 11
            return c                                  # @c 14


        def matrix_multiplication_dc(a, b):
            n = len(a)                                # @c 18 @p 1
            if n == 1:                                # @c 19 @p 2
                return [[a[0][0] * b[0][0]]]          # @c 20 @p 2 @say 1 × 1: {a[0][0]} × {b[0][0]} = {a[0][0] * b[0][0]}
            k = n // 2                                # @c 23 @p 3
            a11 = [[0] * k for _ in range(k)]; a12 = [[0] * k for _ in range(k)]   # @c 24 @p 3
            a21 = [[0] * k for _ in range(k)]; a22 = [[0] * k for _ in range(k)]   # @c 25 @p 3
            b11 = [[0] * k for _ in range(k)]; b12 = [[0] * k for _ in range(k)]   # @c 26 @p 3
            b21 = [[0] * k for _ in range(k)]; b22 = [[0] * k for _ in range(k)]   # @c 27 @p 3
            for i in range(k):                        # @c 29 @p 3
                for j in range(k):                    # @c 30 @p 3
                    a11[i][j] = a[i][j]               # @c 31 @p 3
                    a12[i][j] = a[i][j + k]           # @c 32 @p 3
                    a21[i][j] = a[i + k][j]           # @c 33 @p 3
                    a22[i][j] = a[i + k][j + k]       # @c 34 @p 3
                    b11[i][j] = b[i][j]               # @c 36 @p 3
                    b12[i][j] = b[i][j + k]           # @c 37 @p 3
                    b21[i][j] = b[i + k][j]           # @c 38 @p 3
                    b22[i][j] = b[i + k][j + k]       # @c 39 @p 3
            c11 = add_matrix(matrix_multiplication_dc(a11, b11), matrix_multiplication_dc(a12, b21))   # @c 43 @p 4 @say C11 = {c11}
            c12 = add_matrix(matrix_multiplication_dc(a11, b12), matrix_multiplication_dc(a12, b22))   # @c 44 @p 5 @say C12 = {c12}
            c21 = add_matrix(matrix_multiplication_dc(a21, b11), matrix_multiplication_dc(a22, b21))   # @c 45 @p 6 @say C21 = {c21}
            c22 = add_matrix(matrix_multiplication_dc(a21, b12), matrix_multiplication_dc(a22, b22))   # @c 46 @p 7 @say C22 = {c22}
            c = [[0] * n for _ in range(n)]           # @c 48 @p 8
            for i in range(k):                        # @c 49 @p 8
                for j in range(k):                    # @c 50 @p 8
                    c[i][j] = c11[i][j]               # @c 51 @p 8
                    c[i][j + k] = c12[i][j]           # @c 52 @p 8
                    c[i + k][j] = c21[i][j]           # @c 53 @p 8
                    c[i + k][j + k] = c22[i][j]       # @c 54 @p 8
            return c                                  # @c 58 @p 8


        def execute(params):
            n = len(params['a'])
            if n & (n - 1) or len(params['b']) != n:
                raise ValueError('Use two square matrices whose size is a power of two (1, 2, 4, 8…).')
            a, b = params['a'], params['b']
            c = matrix_multiplication_dc(a, b)        # @c 88 @say C = {c}
            return c                                  # @c 97
    ''',
)

ENTRIES = [MERGE_DIVIDE, MERGE_CONQUER, COUNT_INVERSIONS, MERGE3_PAIRWISE, MERGE3_TOGETHER, MERGE4_PAIRWISE,
           MERGE4_TOGETHER, MATRIX_ITERATIVE, MATRIX_DC]
