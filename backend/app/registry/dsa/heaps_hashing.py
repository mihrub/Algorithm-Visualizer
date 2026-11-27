"""Heaps and hashing: Heap/ and Hashing/."""
from . import entry

CAT = 'Heaps & Hashing'

_COUNTRIES = ['USA', 'UK', 'Australia', 'Canada', 'Egypt', 'China', 'England', 'France', 'Japan', 'Kenya',
              'Mexico', 'Nepal', 'Oman', 'Peru', 'Qatar', 'Spain', 'Togo', 'Chad', 'Iran', 'Laos']


def _hash_bench(n):
    keys = [f'{_COUNTRIES[i % len(_COUNTRIES)]}{i // len(_COUNTRIES) or ""}' for i in range(n)]
    return {'size': 5, 'inserts': [[k, 1000 + i] for i, k in enumerate(keys)],
            'remove': keys[n // 2], 'search': keys[0], 'exists': 'Bangladesh'}


HASH_TABLE = entry(
    id='hash-table-chaining',
    name='Hash Table (Separate Chaining)',
    category=CAT,
    source='Hashing/hash.cpp',
    complexity=('O(1)', 'O(1)', 'O(n)', 'O(n)'),
    default_input={
        'size': 5,
        'inserts': [['USA', 4000], ['UK', 2500], ['Australia', 3000], ['Canada', 3500], ['Egypt', 2000], ['China', 1000], ['England', 2222]],
        'remove': 'China', 'search': 'Canada', 'exists': 'Bangladesh',
    },
    bench=_hash_bench,
    bench_sizes=[5, 10, 20, 40],
    view={'type': 'hash_table', 'table': ['self.table', 'ht.table'], 'val': ['key', 'data'],
          'pointers': ['temp', 'prev', ['newNode', 'new_node']],
          'extras': [{'expr': 'key', 'label': 'key', 'kind': 'value'}, {'expr': 'index', 'label': 'index', 'kind': 'value'}]},
    desc=[
        'hash(key) adds up letter² mod table size for each letter, then takes the total mod the table size.',
        'insert puts the new node at the front of its bucket\'s chain.',
        'When there are more keys than buckets (load factor λ > 1), the table doubles and every key is inserted again.',
        'search and exists hash the key and walk that one chain.',
        'remove unlinks the matching node from its chain.',
    ],
    pseudo='''
        hash(key)
            index <- 0
            for each letter c in key
                index <- index + (code(c)^2 mod size)
            return index mod size
        insert(key, data)
            i <- hash(key)
            node <- new node(key, data); node.next <- table[i]; table[i] <- node
            count <- count + 1
            if count / size > 1
                rehash: double the size and insert every key again
        search(key)
            i <- hash(key); walk table[i] until the key is found
        remove(key)
            i <- hash(key); walk table[i], unlink the node with the key
    ''',
    python='''
        class Node:
            def __init__(self, key, data):
                self.data = data
                self.key = key
                self.next = None


        class HashTable:
            def __init__(self, total_size):
                self.total_size = total_size
                self.current_size = 0
                self.table = [None] * total_size

            def hash_function(self, key):
                index = 0                                       # @c 31 @p 2
                for i in range(len(key)):                       # @c 32 @p 3
                    letter = ord(key[i])                        # @c 33 @p 4
                    index = index + ((letter * letter) % self.total_size)   # @c 34 @p 4 @say '{key[i]}' ({letter}): {letter}² mod {self.total_size} = {(letter * letter) % self.total_size}, running total {index}
                return index % self.total_size                  # @c 36 @p 5 @say hash('{key}') = {index} mod {self.total_size} = {index % self.total_size}

            def rehash(self):
                old_table = self.table                          # @c 40 @p 11 @say λ > 1: grow the table
                old_size = self.total_size                      # @c 41 @p 11
                self.total_size = 2 * self.total_size           # @c 42 @p 11 @say New size {self.total_size}
                self.current_size = 0                           # @c 43 @p 11
                self.table = [None] * self.total_size           # @c 44 @p 11 @say An empty table of {self.total_size} buckets
                for i in range(old_size):                       # @c 50 @p 11
                    temp = old_table[i]                         # @c 51 @p 11
                    while temp is not None:                     # @c 52 @p 11
                        self.insert(temp.key, temp.data)        # @c 53 @p 11 @say Re-insert {temp.key}
                        temp = temp.next                        # @c 54 @p 11

            def insert(self, key, data):
                index = self.hash_function(key)                 # @c 73 @p 7
                new_node = Node(key, data)                      # @c 74 @p 8 @say A node for {key}: {data}
                new_node.next = self.table[index]               # @c 76 @p 8 @say It points to the old front of bucket {index}
                self.table[index] = new_node                    # @c 77 @p 8 @say {key} is now first in bucket {index}
                self.current_size += 1                          # @c 78 @p 9 @say {self.current_size} keys stored
                lamda = self.current_size / self.total_size     # @c 80 @p 10 @say Load factor λ = {self.current_size}/{self.total_size} = {lamda}
                if lamda > 1:                                   # @c 82 @p 10 @if lamda > 1 => λ > 1: rehash | λ ≤ 1: no rehash
                    self.rehash()                               # @c 83 @p 11

            def exists(self, key):
                index = self.hash_function(key)                 # @c 88 @p 13
                temp = self.table[index]                        # @c 89 @p 13 @say Walk bucket {index}
                while temp is not None:                         # @c 90 @p 13
                    if temp.key == key:                         # @c 91 @p 13 @if temp.key == key => Found {key} | {temp.key} is not {key}
                        return True                             # @c 92 @p 13
                    temp = temp.next                            # @c 94 @p 13
                return False                                    # @c 96 @p 13 @say {key} is not in the table

            def search(self, key):
                index = self.hash_function(key)                 # @c 100 @p 13
                temp = self.table[index]                        # @c 101 @p 13 @say Walk bucket {index}
                while temp is not None:                         # @c 102 @p 13
                    if temp.key == key:                         # @c 103 @p 13 @if temp.key == key => Found {key}: {temp.data} | {temp.key} is not {key}
                        return temp.data                        # @c 104 @p 13
                    temp = temp.next                            # @c 106 @p 13
                return -1                                       # @c 108 @p 13

            def remove(self, key):
                index = self.hash_function(key)                 # @c 112 @p 15
                temp = self.table[index]                        # @c 113 @p 15 @say Walk bucket {index}
                prev = temp                                     # @c 114 @p 15
                while temp is not None:                         # @c 115 @p 15
                    if temp.key == key:                         # @c 116 @p 15 @if temp.key == key => Found {key} | {temp.key} is not {key}
                        if prev is temp:                        # @c 117 @p 15 @if prev is temp => It is first in the bucket | It follows {prev.key}
                            self.table[index] = temp.next       # @c 118 @p 15 @say Bucket {index} now starts at {temp.next}
                        else:
                            prev.next = temp.next               # @c 121 @p 15 @say {prev.key} now skips over {key}
                        break                                   # @c 123 @p 15
                    prev = temp                                 # @c 125 @p 15
                    temp = temp.next                            # @c 126 @p 15


        def execute(params):
            ht = HashTable(params['size'])                      # @c 146
            for key, data in params['inserts']:                 # @c 148
                ht.insert(key, data)                            # @c 148
            ht.remove(params['remove'])                         # @c 160
            found = ht.search(params['search'])                 # @c 164
            exists = ht.exists(params['exists'])                # @c 166
            return ht                                           # @c 173
    ''',
)

def _sift_up_entry(*, id, name, source, kind, values, x, lines):
    """insert_in_max_heap.cpp / insert_in_min_heap.cpp: main() appends x and sifts it up."""
    cmp = '<' if kind == 'max' else '>'
    better = 'larger' if kind == 'max' else 'smaller'
    c = lines
    return entry(
        id=id, name=name, category=CAT, source=source,
        complexity=('O(1)', 'O(log n)', 'O(log n)', 'O(1)'),
        default_input={'values': values, 'x': x},
        bench=lambda n: {'values': sorted(range(n), reverse=kind == 'max'), 'x': (n + 1) if kind == 'max' else -1},
        view={'type': 'heap_tree', 'expr': 'v', 'pointers': [['cur', 'current_index'], ['parent', 'parent_index']]},
        desc=[
            f'The array is already a {kind}-heap: every parent is {"at least" if kind == "max" else "at most"} its children (children of i are 2i+1 and 2i+2).',
            'Append the new value at the end: the next free leaf.',
            f'While it is {better} than its parent, at (i - 1) / 2, swap them and move up.',
            'Stop at the root or when the parent wins. At most one swap per level: O(log n).',
        ],
        pseudo=f'''
            append x to v
            i <- last index
            while i != 0
                parent <- (i - 1) / 2
                if v[parent] {cmp} v[i]
                    swap(v[parent], v[i])
                else stop
                i <- parent
        ''',
        python=f'''
            def execute(params):
                values, x = params['values'], params['x']
                v = list(values)                      # @c {c['read']}
                v.append(x)                           # @c {c['push']} @p 1 @say Append {{x}} at index {{len(v) - 1}}
                current_index = len(v) - 1            # @c {c['cur']} @p 2
                while current_index != 0:             # @c {c['while']} @p 3
                    parent_index = (current_index - 1) // 2   # @c {c['parent']} @p 4 @say The parent of index {{current_index}} is index {{parent_index}}
                    if v[parent_index] {cmp} v[current_index]:   # @c {c['if']} @p 5 @if v[parent_index] {cmp} v[current_index] => {{v[current_index]}} is {better} than its parent {{v[parent_index]}}: swap | The parent {{v[parent_index]}} wins: stop
                        v[parent_index], v[current_index] = v[current_index], v[parent_index]   # @c {c['swap']} @p 6 @say Swapped: {{v[parent_index]}} moves up
                    else:
                        break                         # @c {c['break']} @p 7
                    current_index = parent_index      # @c {c['move']} @p 8
                return v                              # @c {c['ret']}
        ''',
    )


MAX_HEAP_INSERT = _sift_up_entry(
    id='max-heap-insert', name='Max-Heap Insertion', source='Heap/insert_in_max_heap.cpp', kind='max',
    values=[21, 19, 20, 13, 9, 7, 3, 5, 3, 7], x=15,
    lines={'read': 11, 'push': 19, 'cur': 21, 'while': 23, 'parent': 24, 'if': 25, 'swap': 26, 'break': 28, 'move': 29, 'ret': 37})

MIN_HEAP_INSERT = _sift_up_entry(
    id='min-heap-insert', name='Min-Heap Insertion', source='Heap/insert_in_min_heap.cpp', kind='min',
    values=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21], x=4,
    lines={'read': 12, 'push': 21, 'cur': 23, 'while': 25, 'parent': 26, 'if': 27, 'swap': 28, 'break': 30, 'move': 31, 'ret': 39})

_DELETE_VIEW = {'type': 'heap_tree', 'expr': 'v',
                'pointers': [['cur', 'current_index'], ['left', 'left_child_index'], ['right', 'right_child_index']]}

MAX_HEAP_DELETE = entry(
    id='max-heap-delete',
    name='Max-Heap Deletion (Remove the Root)',
    category=CAT,
    source='Heap/delete_in_max_heap.cpp',
    complexity=('O(log n)', 'O(log n)', 'O(log n)', 'O(1)'),
    default_input={'values': [10, 20, 30, 40, 50, 60, 70]},
    bench=lambda n: {'values': list(range(n))},
    view=_DELETE_VIEW,
    desc=[
        'The heap is built first by inserting each value (sift up); that part is not traced here.',
        'Delete the root (the maximum): move the last value into the root and drop the last slot.',
        'Sift it down: compare it with its children (a missing child counts as INT_MIN).',
        'If the larger child is bigger than it, swap with that child and continue from there; otherwise stop.',
        'One swap per level: O(log n).',
    ],
    pseudo='''
        if the heap has at most one value: empty it; stop
        v[0] <- v[last]; remove the last slot
        i <- 0
        while true
            l <- 2i + 1; r <- 2i + 2
            lv, rv <- v[l], v[r] (INT_MIN when missing)
            if lv >= rv and lv > v[i]
                swap(v[l], v[i]); i <- l
            else if rv > lv and rv > v[i]
                swap(v[r], v[i]); i <- r
            else stop
    ''',
    python='''
        INT_MIN = -2147483648


        def insert(v, val):
            v.append(val)                             # @c 9
            current_index = len(v) - 1                # @c 10
            while current_index != 0:                 # @c 12
                parent_index = (current_index - 1) // 2   # @c 13
                if v[current_index] > v[parent_index]:    # @c 14
                    v[current_index], v[parent_index] = v[parent_index], v[current_index]   # @c 15
                else:
                    break                             # @c 17
                current_index = parent_index          # @c 18


        def erase(v):
            if len(v) <= 1:                           # @c "if(v.size() <= 1){ v.clear(); return; }" @p 1 @if len(v) <= 1 => At most one value: the heap becomes empty | Delete the root, {v[0]}
                v.clear()                             # @c "if(v.size() <= 1){ v.clear(); return; }" @p 1
                return                                # @c "if(v.size() <= 1){ v.clear(); return; }" @p 1
            v[0] = v[-1]                              # @c 30 @p 2 @say Move the last value, {v[0]}, into the root
            v.pop()                                   # @c 31 @p 2
            current_index = 0                         # @c 32 @p 3
            while True:                               # @c 34 @p 4
                left_child_index = 2 * current_index + 1    # @c 36 @p 5
                right_child_index = 2 * current_index + 2   # @c 37 @p 5
                left_value = INT_MIN                  # @c 39 @p 6
                right_value = INT_MIN                 # @c 40 @p 6
                if left_child_index < len(v):         # @c 42 @p 6
                    left_value = v[left_child_index]  # @c 43 @p 6
                if right_child_index < len(v):        # @c 45 @p 6
                    right_value = v[right_child_index]    # @c 46 @p 6
                if left_value >= right_value and left_value > v[current_index]:   # @c 49 @p 7 @if left_value >= right_value and left_value > v[current_index] => The left child {left_value} is the larger and beats {v[current_index]}: swap | Not the left child
                    v[left_child_index], v[current_index] = v[current_index], v[left_child_index]   # @c 50 @p 8
                    current_index = left_child_index  # @c 51 @p 8
                elif right_value > left_value and right_value > v[current_index]:   # @c 53 @p 9 @if right_value > left_value and right_value > v[current_index] => The right child {right_value} is the larger and beats {v[current_index]}: swap | {v[current_index]} is at least as large as its children: stop
                    v[right_child_index], v[current_index] = v[current_index], v[right_child_index]   # @c 54 @p 10
                    current_index = right_child_index # @c 55 @p 10
                else:
                    break                             # @c 58 @p 11


        def _build(values):
            v = []
            for val in values:
                insert(v, val)
            return v


        def execute(params):
            v = _build(params['values'])
            erase(v)                                  # @c 78
            return v                                  # @c 82
    ''',
)

MIN_HEAP_DELETE = entry(
    id='min-heap-delete',
    name='Min-Heap Deletion (Remove the Root)',
    category=CAT,
    source='Heap/delete_in_min_heap.cpp',
    complexity=('O(log n)', 'O(log n)', 'O(log n)', 'O(1)'),
    default_input={'values': [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 4]},
    bench=lambda n: {'values': list(range(n))},
    view={**_DELETE_VIEW, 'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=[
        'The heap is built by inserting each value (sift up); the program then deletes the root twice.',
        'Delete: move the last value into the root and drop the last slot, then sift it down.',
        'Sift down: swap with the SMALLER child while it is smaller than the value, then continue from there.',
        'One swap per level: O(log n).',
    ],
    pseudo='''
        if the heap has at most one value: empty it; stop
        v[0] <- v[last]; remove the last slot
        i <- 0
        while true
            l <- 2i + 1; r <- 2i + 2
            lv, rv <- v[l], v[r] (INT_MAX when missing)
            if lv <= rv and lv < v[i]
                swap(v[l], v[i]); i <- l
            else if rv < lv and rv < v[i]
                swap(v[r], v[i]); i <- r
            else stop
    ''',
    python='''
        INT_MAX = 2147483647
        out = []


        def insert(v, val):
            v.append(val)                             # @c 9
            current_index = len(v) - 1                # @c 10
            while current_index != 0:                 # @c 12
                parent_index = (current_index - 1) // 2   # @c 13
                if v[current_index] < v[parent_index]:    # @c 14
                    v[current_index], v[parent_index] = v[parent_index], v[current_index]   # @c 15
                    current_index = parent_index      # @c 16
                else:
                    break                             # @c 19


        def erase(v):
            if len(v) <= 1:                           # @c "if(v.size() <= 1){ v.clear(); return; }" @p 1 @if len(v) <= 1 => At most one value: the heap becomes empty | Delete the root, {v[0]}
                v.clear()                             # @c "if(v.size() <= 1){ v.clear(); return; }" @p 1
                return                                # @c "if(v.size() <= 1){ v.clear(); return; }" @p 1
            v[0] = v[-1]                              # @c 24 @p 2 @say Move the last value, {v[0]}, into the root
            v.pop()                                   # @c 25 @p 2
            current_index = 0                         # @c 26 @p 3
            while True:                               # @c 27 @p 4
                left_child_index = 2 * current_index + 1    # @c 29 @p 5
                right_child_index = 2 * current_index + 2   # @c 30 @p 5
                left_value = INT_MAX                  # @c 31 @p 6
                right_value = INT_MAX                 # @c 32 @p 6
                if left_child_index < len(v):         # @c 34 @p 6
                    left_value = v[left_child_index]  # @c 35 @p 6
                if right_child_index < len(v):        # @c 37 @p 6
                    right_value = v[right_child_index]    # @c 38 @p 6
                if left_value <= right_value and left_value < v[current_index]:   # @c 41 @p 7 @if left_value <= right_value and left_value < v[current_index] => The left child {left_value} is the smaller and beats {v[current_index]}: swap | Not the left child
                    v[left_child_index], v[current_index] = v[current_index], v[left_child_index]   # @c 42 @p 8
                    current_index = left_child_index  # @c 43 @p 8
                elif right_value < left_value and right_value < v[current_index]:   # @c 45 @p 9 @if right_value < left_value and right_value < v[current_index] => The right child {right_value} is the smaller and beats {v[current_index]}: swap | {v[current_index]} is no larger than its children: stop
                    v[right_child_index], v[current_index] = v[current_index], v[right_child_index]   # @c 46 @p 10
                    current_index = right_child_index # @c 47 @p 10
                else:
                    break                             # @c 50 @p 11


        def _build(values):
            v = []
            for x in values:
                insert(v, x)
            return v


        def execute(params):
            v = _build(params['values'])
            out.append(list(v))                       # @c 75 @say The built heap
            erase(v)                                  # @c 76
            out.append(list(v))                       # @c 77 @say After the first delete
            erase(v)                                  # @c 78
            out.append(list(v))                       # @c 79 @say After the second delete
            return out                                # @c 81
    ''',
)

ENTRIES = [MAX_HEAP_INSERT, MIN_HEAP_INSERT, MAX_HEAP_DELETE, MIN_HEAP_DELETE, HASH_TABLE]
