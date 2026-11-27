"""Linked lists: Linked List/ and the linked-list programs in Lab Work/."""
from . import entry

CAT = 'Linked Lists'


def _values(n):
    return {'values': list(range(1, n + 1))}


# Shared view: the list hangs off List.head; method frames see it as self.head,
# execute() as ll.head.
def _ll_view(*pointers, val='data', layout=None, **extra):
    v = {
        'type': 'linked_list',
        'head': ['self.head', 'll.head', 'head'],
        'val': val,
        'pointers': [['head', ['self.head', 'll.head', 'head']], ['tail', ['self.tail', 'll.tail', 'tail']], *pointers],
    }
    if layout:
        v['layout'] = layout
    v.update(extra)
    return v


LL_REVERSE = entry(
    id='ll-reverse',
    name='Reverse a Linked List',
    category=CAT,
    source='Linked List/reverse_singly_ll.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5, 6]},
    bench=_values,
    view=_ll_view('previous', 'current', ['next', 'nxt'], ['newNode', 'new_node']),
    desc=[
        'Build the list by appending each value at the tail.',
        'Start with previous = null and current = head; the old head will become the tail.',
        'Save current.next, then point current back at previous.',
        'Move previous and current one node forward and repeat until current is null.',
        'previous is now the first node: make it the head.',
    ],
    pseudo='''
        previous <- null
        current <- head
        tail <- head
        while current != null
            next <- current.next
            current.next <- previous
            previous <- current
            current <- next
        head <- previous
    ''',
    python='''
        class Node:
            def __init__(self, val):
                self.data = val
                self.next = None


        class List:
            def __init__(self):
                self.head = None
                self.tail = None

            def push_back(self, val):
                new_node = Node(val)                  # @c 42 @say Create a node holding {val}
                if self.head is None:                 # @c 43 @if self.head is None => The list is empty | The list already has a tail ({self.tail})
                    self.head = self.tail = new_node  # @c 44 @say {new_node} is both head and tail
                else:
                    self.tail.next = new_node         # @c 47 @say Link the tail to {new_node}
                    self.tail = new_node              # @c 48 @say {new_node} is the new tail

            def reverse(self):
                previous = None                       # @c 94 @p 1 @say previous starts at null
                current = self.head                   # @c 95 @p 2 @say current starts at the head, {current}
                self.tail = self.head                 # @c 96 @p 3 @say The head, {current}, will end up as the tail
                while current is not None:            # @c 97 @p 4 @if current is not None => current is {current}, so keep going | current is null, so every link is reversed
                    nxt = current.next                # @c 98 @p 5 @say Save the next node, {nxt}, before breaking the link
                    current.next = previous           # @c 99 @p 6 @say Point {current} back to {previous}
                    previous = current                # @c 100 @p 7 @say previous moves up to {previous}
                    current = nxt                     # @c 101 @p 8 @say current moves on to {current}
                self.head = previous                  # @c 103 @p 9 @say {previous} is the new head


        def execute(params):
            values = params['values']
            ll = List()                               # @c 109
            for v in values:                          # @c 111 @io
                ll.push_back(v)                       # @c 111
            ll.reverse()                              # @c 122
            return ll                                 # @c 127
    ''',
)

# ─── Shared Python pieces (all at the same 8-space indent for dedent) ────────

_NODE = '''
        class Node:
            def __init__(self, val):
                self.data = val
                self.next = None
'''

_LIST = '''

        class List:
            def __init__(self):
                self.head = None
                self.tail = None
'''

# Setup helper: builds the starting list untraced (it is not the algorithm).
_BUILD = '''

        def _build(values):
            ll = List()
            for v in values:
                node = Node(v)
                if ll.head is None:
                    ll.head = ll.tail = node
                else:
                    ll.tail.next = node
                    ll.tail = node
            return ll
'''

_OUT = [{'expr': 'out', 'label': 'output'}]


def _ops_bench(kinds):
    def bench(n):
        return {'values': list(range(1, n + 1)), 'ops': [kinds[i % len(kinds)] for i in range(max(1, n // 4))]}
    return bench


LL_INSERT_HEAD_TAIL = entry(
    id='ll-insert-head-tail',
    name='Linked List: Insert at Head and Tail',
    category=CAT,
    source='Linked List/list.cpp',
    complexity=('O(1)', 'O(1)', 'O(1)', 'O(1)'),
    default_input={'front': [3, 2, 1], 'back': [4, 5]},
    bench=lambda n: {'front': list(range(n // 2, 0, -1)), 'back': list(range(n // 2 + 1, n + 1))},
    view=_ll_view(['newNode', 'new_node']),
    desc=[
        'push_front: make a node, point it at the current head, and make it the head.',
        'push_back: make a node, link the current tail to it, and make it the tail.',
        'Both take constant time because head and tail are kept.',
        'An empty list is the special case: the new node is both head and tail.',
    ],
    pseudo='''
        push_front(val)
            node <- new node(val)
            if head = null
                head <- tail <- node
            else
                node.next <- head
                head <- node
        push_back(val)
            node <- new node(val)
            if head = null
                head <- tail <- node
            else
                tail.next <- node
                tail <- node
    ''',
    python=_NODE + _LIST + '''

            def push_front(self, val):
                new_node = Node(val)                  # @c 29 @p 2 @say Create a node holding {val}
                if self.head is None:                 # @c 31 @p 3 @if self.head is None => The list is empty | The list starts at {self.head}
                    self.head = self.tail = new_node  # @c 32 @p 4 @say {new_node} is both head and tail
                else:
                    new_node.next = self.head         # @c 35 @p 6 @say {new_node} points to the old head, {self.head}
                    self.head = new_node              # @c 36 @p 7 @say {new_node} is the new head

            def push_back(self, val):
                new_node = Node(val)                  # @c 41 @p 9 @say Create a node holding {val}
                if self.head is None:                 # @c 43 @p 10 @if self.head is None => The list is empty | The tail is {self.tail}
                    self.head = self.tail = new_node  # @c 44 @p 11 @say {new_node} is both head and tail
                else:
                    self.tail.next = new_node         # @c 47 @p 13 @say The tail, {self.tail}, now points to {new_node}
                    self.tail = new_node              # @c 48 @p 14 @say {new_node} is the new tail


        def execute(params):
            front, back = params['front'], params['back']
            ll = List()                               # @c 65
            for v in front:                           # @c 67
                ll.push_front(v)                      # @c 67
            for v in back:                            # @c 73
                ll.push_back(v)                       # @c 73
            return ll                                 # @c 78
    ''',
)

LL_INSERT_POSITION = entry(
    id='ll-insert-position',
    name='Linked List: Insert at a Position',
    category=CAT,
    source='Linked List/Insert_Middle.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4], 'value': 9, 'pos': 2},
    bench=lambda n: {'values': list(range(1, n + 1)), 'value': 0, 'pos': n - 1},
    view=_ll_view('temp', ['newNode', 'new_node'], extras=_OUT),
    desc=[
        'Create the new node.',
        'Walk temp forward pos - 1 times from the head, so it stops on the node before position pos.',
        'Point the new node at temp\'s next node, then point temp at the new node.',
        'The order matters: linking temp first would lose the rest of the list.',
        'pos 0 makes the new node the head; a position past the end is reported as an invalid index.',
    ],
    pseudo='''
        node <- new node(val)
        temp <- head
        if pos = 0: node.next <- head; head <- node; return
        repeat pos - 1 times
            if temp = null: print "Invalid Index"; return
            temp <- temp.next
        if temp = null: print "Invalid Index"; return
        node.next <- temp.next
        temp.next <- node; if temp was the tail, node is the tail
    ''',
    python=_NODE + _LIST + '''

            def insert(self, val, pos):
                new_node = Node(val)                  # @c 27 @p 1 @say Create a node holding {val}
                temp = self.head                      # @c 28 @p 2 @say temp starts at the head, {temp}
                if pos == 0:                          # @c "if(pos == 0){" @p 3 @if pos == 0 => Position 0: {new_node} becomes the head | Walk to position {pos}
                    new_node.next = self.head         # @c "if(pos == 0){" @p 3
                    self.head = new_node              # @c "if(pos == 0){" @p 3 @say {new_node} is the head
                    if self.tail is None:             # @c "if(pos == 0){" @p 3
                        self.tail = new_node          # @c "if(pos == 0){" @p 3
                    return                            # @c "if(pos == 0){" @p 3
                for i in range(pos - 1):              # @c 30 @p 4 @say Step {i + 1} of {pos - 1}
                    if temp is None:                  # @c 31 @p 5 @if temp is None => temp ran off the end | temp is at {temp}
                        out.append('Invaild Index')   # @c 32 @p 5
                        return                        # @c 33 @p 5
                    temp = temp.next                  # @c 35 @p 6 @say temp moves to {temp}
                if temp is None:                      # @c "if(temp == NULL){ cout" @p 7 @if temp is None => Position {pos} is past the end | temp stops at {temp}
                    out.append('Invaild Index')       # @c "if(temp == NULL){ cout" @p 7
                    return                            # @c "if(temp == NULL){ cout" @p 7
                new_node.next = temp.next             # @c 38 @p 8 @say {new_node} points to {temp.next}, the node after {temp}
                temp.next = new_node                  # @c 39 @p 9 @say {temp} now points to {new_node}: it is linked in
                if temp is self.tail:                 # @c "if(temp == tail) tail = newNode;" @p 9
                    self.tail = new_node              # @c "if(temp == tail) tail = newNode;" @p 9 @say {new_node} is the new tail
    ''' + _BUILD + '''

        out = []


        def execute(params):
            ll = _build(params['values'])
            value, pos = params['value'], params['pos']
            ll.insert(value, pos)                     # @c "ll.insert(val,pos);"
            return ll                                 # @c "return 0;"
    ''',
)

LL_DELETE_HEAD_TAIL = entry(
    id='ll-delete-head-tail',
    name='Linked List: Delete Head and Tail',
    category=CAT,
    source='Linked List/pop_ll.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5], 'ops': ['pop_front', 'pop_back', 'pop_back']},
    bench=_ops_bench(['pop_back', 'pop_front']),
    view=_ll_view('temp'),
    desc=[
        'pop_front: remember the head, move head to the next node, unlink and delete the old head. Constant time.',
        'pop_back: a one-node list is emptied directly.',
        'Otherwise walk temp until temp.next is the last node (temp.next.next is NULL).',
        'Cut temp\'s link, delete the old tail and make temp the tail. The walk makes it O(n).',
    ],
    pseudo='''
        pop_front()
            temp <- head
            head <- head.next
            temp.next <- null
            delete temp
        pop_back()
            temp <- head
            if temp.next = null
                delete temp; head <- null; return
            while temp.next.next != null
                temp <- temp.next
            temp.next <- null
            delete tail; tail <- temp
    ''',
    python=_NODE + _LIST + '''

            def pop_front(self):
                temp = self.head                      # @c 66 @p 2 @say temp holds the head, {temp}
                self.head = self.head.next            # @c 67 @p 3 @say The head moves on to {self.head}
                temp.next = None                      # @c 68 @p 4 @say Unlink {temp}
                del temp                              # @c 69 @p 5 @say Delete it

            def pop_back(self):
                temp = self.head                      # @c 73 @p 7 @say temp starts at the head, {temp}
                if temp.next is None:                 # @c 75 @p 8 @if temp.next is None => Only one node: empty the list | More than one node
                    del temp                          # @c 76 @p 9
                    temp = None                       # @c 77 @p 9
                    self.head = None                  # @c 78 @p 9 @say The list is empty
                    self.tail = None                  # @c "tail = NULL;"#2 @p 9
                    return                            # @c 79 @p 9
                while temp.next.next is not None:     # @c 82 @p 10 @if temp.next.next is not None => {temp.next} is not the last node: keep walking | {temp} is second to last
                    temp = temp.next                  # @c 83 @p 11 @say temp moves to {temp}
                temp.next = None                      # @c 86 @p 12 @say {temp} no longer points to the old tail
                self.tail = temp                      # @c 88 @p 13 @say The old tail is deleted; {temp} is the tail
    ''' + _BUILD + '''

        def execute(params):
            ll = _build(params['values'])
            for op in params['ops']:                  # @c "while(q--){"
                if op == 'pop_front':                 # @c "if(op == 0) ll.pop_front();"
                    ll.pop_front()                    # @c "if(op == 0) ll.pop_front();"
                else:
                    ll.pop_back()                     # @c "else ll.pop_back();"
            return ll                                 # @c "return 0;"
    ''',
)

LL_FREE = entry(
    id='ll-free-list',
    name='Linked List: Free the Whole List (Destructors)',
    category=CAT,
    source='Linked List/delete_ll.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [0, 1, 2, 3]},
    bench=_values,
    view=_ll_view(['this', 'self'], extras=_OUT),
    desc=[
        'When the List goes out of scope its destructor deletes the head node.',
        'Each node\'s destructor prints itself, then deletes the node after it: the deletes chain down the list.',
        'The prints run head to tail, but the memory comes back tail first, as each call returns.',
        'The recursion is as deep as the list, so it uses O(n) stack.',
    ],
    pseudo='''
        ~List()
            print "~List"
            if head != null
                delete head
                head <- null
        ~Node()
            print "~Node", data
            if next != null
                delete next
                next <- null
    ''',
    python='''
        out = []


        class Node:
            def __init__(self, val):
                self.data = val
                self.next = None

            def destroy(self):
                out.append('~Node ' + str(self.data))     # @c 19 @p 7 @say ~Node {self.data}
                if self.next is not None:                 # @c 20 @p 8 @if self.next is not None => {self} still points to {self.next}: delete that first | {self} is the last node
                    self.next.destroy()                   # @c 21 @p 9
                    self.next = None                      # @c 22 @p 10 @say The node after {self} is freed


        class List:
            def __init__(self):
                self.head = None
                self.tail = None

            def destroy(self):
                out.append('~List')                       # @c 39 @p 2 @say ~List
                if self.head is not None:                 # @c 40 @p 3
                    self.head.destroy()                   # @c 41 @p 4 @say delete head ({self.head})
                    self.head = None                      # @c 42 @p 5 @say head = NULL: every node is freed
    ''' + _BUILD + '''

        def execute(params):
            ll = _build(params['values'])
            ll.destroy()                                  # @c 92 @say ll goes out of scope at the end of main
            return out                                    # @c 92
    ''',
)

LL_SEARCH = entry(
    id='ll-search',
    name='Linked List: Search (All Positions)',
    category=CAT,
    source='Linked List/search_ll.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [4, 7, 2, 7, 9], 'key': 7},
    bench=lambda n: {'values': list(range(1, n + 1)), 'key': n},
    view=_ll_view('temp', extras=[{'expr': 'key', 'label': 'key', 'kind': 'value'}, *_OUT]),
    desc=[
        'Walk the list from the head, counting positions from 0.',
        'Print every position whose value equals the key.',
        'If nothing matched, print -1.',
        'Every node is visited once, so it is O(n).',
    ],
    pseudo='''
        search(key)
            temp <- head
            position <- 0
            check <- false
            while temp != null
                if temp.data = key
                    print position
                    check <- true
                position <- position + 1
                temp <- temp.next
            if check = false
                print -1
    ''',
    python=_NODE + _LIST + '''

            def search(self, key):
                temp = self.head                      # @c 96 @p 2 @say Start at the head, {temp}
                position = 0                          # @c 97 @p 3
                check = False                         # @c 98 @p 4
                while temp is not None:               # @c 100 @p 5 @if temp is not None => Position {position}: {temp} | Reached the end
                    if temp.data == key:              # @c 101 @p 6 @if temp.data == key => {temp} matches {key} | {temp} is not {key}
                        out.append(position)          # @c 102 @p 7 @say Print position {position}
                        check = True                  # @c 103 @p 8
                    position += 1                     # @c 105 @p 9
                    temp = temp.next                  # @c 106 @p 10 @say temp moves to {temp}
                if check == False:                    # @c 109 @p 11 @if check == False => {key} never appeared | Done
                    out.append(-1)                    # @c 110 @p 12 @say Print -1
    ''' + _BUILD + '''

        out = []


        def execute(params):
            ll = _build(params['values'])
            key = params['key']
            ll.search(key)                            # @c 117
            return out                                # @c 119
    ''',
)

LL_SEARCH_RECURSIVE = entry(
    id='ll-search-recursive',
    name='Linked List: Recursive Search',
    category=CAT,
    source='Linked List/recursive_ll.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5], 'key': 3},
    bench=lambda n: {'values': list(range(1, n + 1)), 'key': n},
    view=_ll_view('temp', extras=[{'expr': 'key', 'label': 'key', 'kind': 'value'}, {'expr': 'index', 'label': 'index', 'kind': 'value'}]),
    desc=[
        'helper(node, key, index) looks at one node.',
        'A NULL node means the key is not in the list: return -1.',
        'A node holding the key returns its index.',
        'Otherwise ask the rest of the list: helper(next, key, index + 1). The answer is passed back up unchanged.',
    ],
    pseudo='''
        helper(temp, key, index)
            if temp = null
                return -1
            if temp.data = key
                return index
            return helper(temp.next, key, index + 1)
        search(key)
            return helper(head, key, 0)
    ''',
    python=_NODE + _LIST + '''

            def helper(self, temp, key, index):
                if temp is None:                      # @c 94 @p 2 @if temp is None => Ran off the end: not found | Index {index}: {temp}
                    return -1                         # @c 95 @p 3 @say Return -1
                if temp.data == key:                  # @c 97 @p 4 @if temp.data == key => Found {key} at index {index} | {temp} is not {key}
                    return index                      # @c 98 @p 5 @say Return {index}
                return self.helper(temp.next, key, index + 1)   # @c 100 @p 6 @say Ask the rest of the list, from {temp.next}

            def search(self, key):
                return self.helper(self.head, key, 0)   # @c 104 @p 8
    ''' + _BUILD + '''

        def execute(params):
            ll = _build(params['values'])
            key = params['key']
            found = ll.search(key)                    # @c 120 @say search({key}) = {found}
            return found                              # @c 122
    ''',
)

LL_COUNT = entry(
    id='ll-count',
    name='Linked List: Count the Nodes',
    category=CAT,
    source='Lab Work/ll_total_elements.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5, 6]},
    bench=_values,
    view=_ll_view('temp', extras=[{'expr': 'count', 'label': 'count', 'kind': 'value'}, *_OUT]),
    desc=[
        'Start temp at the head and count at 0.',
        'Each time temp is a node, step to the next node and add one.',
        'When temp is NULL, count is the number of nodes.',
    ],
    pseudo='''
        temp <- head
        count <- 0
        while temp != null
            temp <- temp.next
            count <- count + 1
        print count
    ''',
    python=_NODE + _LIST + '''

            def total_elements(self):
                temp = self.head                      # @c 132 @p 1 @say temp starts at the head, {temp}
                count = 0                             # @c 133 @p 2
                while temp is not None:               # @c 135 @p 3 @if temp is not None => {temp} is a node | temp is NULL: stop
                    temp = temp.next                  # @c 137 @p 4
                    count += 1                        # @c 138 @p 5 @say count = {count}
                out.append(count)                     # @c 140 @p 6 @say Print {count}
    ''' + _BUILD + '''

        out = []


        def execute(params):
            ll = _build(params['values'])
            ll.total_elements()                       # @c 154
            return out                                # @c 157
    ''',
)

LL_SORT = entry(
    id='ll-sort',
    name='Linked List: Sort (Swap Values)',
    category=CAT,
    source='Linked List/sort_singly_ll.cpp',
    complexity=('O(n²)', 'O(n²)', 'O(n²)', 'O(1)'),
    default_input={'values': [1, 7, 3, 4, 50, 35, 2]},
    bench=lambda n: {'values': list(range(n, 0, -1))},
    view=_ll_view('i', 'j'),
    desc=[
        'For each node i, compare it with every node j after it.',
        'If i holds a bigger value than j, swap the two values (the links never change).',
        'After the pass for i, i holds the smallest value of the rest of the list, as in selection sort.',
    ],
    pseudo='''
        for i <- head; i != null; i <- i.next
            for j <- i.next; j != null; j <- j.next
                if i.data > j.data
                    swap(i.data, j.data)
    ''',
    python=_NODE + _LIST + '''

            def sort(self):
                i = self.head                         # @c 103 @p 1 @say i starts at the head, {i}
                while i is not None:                  # @c 103 @p 1
                    j = i.next                        # @c 104 @p 2 @say j starts after i, at {j}
                    while j is not None:              # @c 104 @p 2
                        if i.data > j.data:           # @c 105 @p 3 @if i.data > j.data => {i} > {j}: swap the values | {i} <= {j}: leave them
                            i.data, j.data = j.data, i.data   # @c 106 @p 4 @say Swapped: i now holds {i}, j holds {j}
                        j = j.next                    # @c 104 @p 2
                    i = i.next                        # @c 103 @p 1
    ''' + _BUILD + '''

        def execute(params):
            ll = _build(params['values'])
            ll.sort()                                 # @c 130
            return ll                                 # @c 136
    ''',
)

LL_MERGE_SORT = entry(
    id='ll-merge-sort',
    name='Linked List: Merge Sort',
    category=CAT,
    source='Linked List/merge_sort_ll.cpp',
    complexity=('O(n log n)', 'O(n log n)', 'O(n log n)', 'O(n)'),
    default_input={'values': [3, 5, 9, 2, 10]},
    bench=lambda n: {'values': list(range(n, 0, -1))},
    view={'type': 'linked_list', 'layout': 'chain', 'val': 'data', 'head': ['^ll.head'],
          'pointers': ['head', ['rightHead', 'right_head'], 'left', 'right', 'slow', 'fast', 'prev', 'i', 'j', ['ans', 'ans.head']]},
    desc=[
        'A list of 0 or 1 nodes is sorted.',
        'splitAtMid walks slow one step and fast two steps; when fast reaches the end, slow is the middle. Cut the list there.',
        'Sort the left half and the right half recursively.',
        'merge walks both sorted halves and copies the smaller value each time into a new list (push_back).',
        'Each level of splitting does O(n) merging and there are log n levels.',
    ],
    pseudo='''
        mergeSort(head)
            if head = null or head.next = null
                return head
            rightHead <- splitAtMid(head)
            left <- mergeSort(head)
            right <- mergeSort(rightHead)
            return merge(left, right)
        splitAtMid(head)
            slow, fast <- head; prev <- null
            while fast != null and fast.next != null
                prev <- slow; slow <- slow.next; fast <- fast.next.next
            prev.next <- null
            return slow
        merge(left, right)
            i <- left; j <- right; ans <- empty list
            while i != null and j != null
                push the smaller of i.data, j.data onto ans; advance it
            push what is left of i, then of j
            return ans.head
    ''',
    python=_NODE + _LIST + '''

            def push_back(self, val):
                new_node = Node(val)                  # @c 42 @p 17
                if self.head is None:                 # @c 44 @p 17
                    self.head = self.tail = new_node  # @c 45 @p 17
                else:
                    self.tail.next = new_node         # @c 48 @p 17
                    self.tail = new_node              # @c 49 @p 17


        def merge(left, right):
            ans = List()                              # @c 66 @p 15 @say Merge {left}… and {right}… into a new list
            i = left                                  # @c 67 @p 15
            j = right                                 # @c 68 @p 15
            while i is not None and j is not None:    # @c 70 @p 16
                if i.data < j.data:                   # @c 71 @p 17 @if i.data < j.data => {i} < {j}: copy {i} | {j} <= {i}: copy {j}
                    ans.push_back(i.data)             # @c 72 @p 17
                    i = i.next                        # @c 73 @p 17
                else:
                    ans.push_back(j.data)             # @c 76 @p 17
                    j = j.next                        # @c 77 @p 17
            while i is not None:                      # @c 81 @p 18
                ans.push_back(i.data)                 # @c 82 @p 18
                i = i.next                            # @c 83 @p 18
            while j is not None:                      # @c 85 @p 18
                ans.push_back(j.data)                 # @c 86 @p 18
                j = j.next                            # @c 87 @p 18
            return ans.head                           # @c 89 @p 19


        def split_at_mid(head):
            slow = head                               # @c 94 @p 9
            fast = head                               # @c 95 @p 9
            prev = None                               # @c 96 @p 9
            while fast is not None and fast.next is not None:   # @c 98 @p 10
                prev = slow                           # @c 99 @p 11
                slow = slow.next                      # @c 100 @p 11 @say slow steps to {slow}
                fast = fast.next.next                 # @c 101 @p 11 @say fast jumps to {fast}
            if prev is not None:                      # @c 104 @p 12
                prev.next = None                      # @c 105 @p 12 @say Cut after {prev}: the right half starts at {slow}
            return slow                               # @c 108 @p 13


        def merge_sort(head):
            if head is None or head.next is None:     # @c 112 @p 2 @if head is None or head.next is None => {head} alone is already sorted | Split the list starting at {head}
                return head                           # @c 113 @p 3
            right_head = split_at_mid(head)           # @c 115 @p 4
            left = merge_sort(head)                   # @c 116 @p 5 @say The left half is sorted: {left}…
            right = merge_sort(right_head)            # @c 117 @p 6 @say The right half is sorted: {right}…
            return merge(left, right)                 # @c 118 @p 7
    ''' + _BUILD + '''

        def execute(params):
            ll = _build(params['values'])
            ll.head = merge_sort(ll.head)             # @c 132 @say The sorted list starts at {ll.head}
            return ll                                 # @c 136
    ''',
)

LL_REMOVE_DUPLICATES = entry(
    id='ll-remove-duplicates',
    name='Linked List: Remove Duplicates',
    category=CAT,
    source='Linked List/remove_duplicate_singly_ll.cpp',
    complexity=('O(n²)', 'O(n²)', 'O(n²)', 'O(1)'),
    default_input={'values': [1, 3, 2, 3, 1, 4, 2]},
    bench=lambda n: {'values': [i % max(1, n // 3) for i in range(n)]},
    view={'type': 'linked_list', 'val': 'data', 'head': ['^head'], 'pointers': [['head', '^head'], 'i', 'a', 'j']},
    desc=[
        'For each node i, scan the nodes after it with j, keeping a as the node just before j.',
        'If j holds the same value as i, unlink j: a skips over it.',
        'Otherwise move a up to j.',
        'Every pair is compared once, so it is O(n²) with no extra memory.',
    ],
    pseudo='''
        for i <- head; i != null; i <- i.next
            a <- i
            j <- a.next
            while j != null
                if i.data = j.data
                    a.next <- j.next
                    j <- a.next
                else
                    a <- j
                    j <- j.next
    ''',
    python='''
        class Node:
            def __init__(self, val):
                self.data = val
                self.next = None


        def delete_ll(head):
            temp = head                               # @c 64 @p 1
            i = temp                                  # @c 66 @p 1 @say i starts at {i}
            while i is not None:                      # @c 66 @p 1
                a = i                                 # @c 67 @p 2
                j = a.next                            # @c 68 @p 3 @say Look for copies of {i}, starting at {j}
                while j is not None:                  # @c 70 @p 4
                    if i.data == j.data:              # @c 71 @p 5 @if i.data == j.data => {j} is a copy of {i}: unlink it | {j} is different
                        a.next = j.next               # @c 72 @p 6 @say {a} now skips to {a.next}
                        j = a.next                    # @c 73 @p 7
                    else:
                        a = j                         # @c 76 @p 9
                        j = j.next                    # @c 77 @p 10
                i = i.next                            # @c 66 @p 1


        def _build(values):
            head = tail = None
            for v in values:
                node = Node(v)
                if head is None:
                    head = tail = node
                else:
                    tail.next = node
                    tail = node
            return head


        def execute(params):
            head = _build(params['values'])
            delete_ll(head)                           # @c 107
            return head                               # @c 112
    ''',
)

LL_REMOVE_NTH = entry(
    id='ll-remove-nth',
    name='Linked List: Remove a Node Counted from the End',
    category=CAT,
    source='Linked List/remove_nth.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5, 6], 'n': 3},
    bench=lambda n: {'values': list(range(1, n + 1)), 'n': 2},
    view=_ll_view('prev', 'todel', extras=_OUT),
    desc=[
        'Count the nodes with get_size().',
        'Walk prev forward size - n - 1 times from the head: it stops just before the n-th node from the end.',
        'Delete the node after prev by pointing prev past it.',
        'Removing the head (n = size) is its own case: the head moves on.',
    ],
    pseudo='''
        get_size()
            count the nodes from head
        remove_Nth(n)
            prev <- head
            size <- get_size()
            if n = size: print head.data; head <- head.next; return
            repeat size - n - 1 times
                prev <- prev.next
            todel <- prev.next
            print todel.data
            prev.next <- prev.next.next
    ''',
    python=_NODE + _LIST + '''

            def get_size(self):
                temp = self.head                      # @c 96 @p 2
                count = 0                             # @c 97 @p 2
                while temp is not None:               # @c 99 @p 2
                    temp = temp.next                  # @c 100 @p 2
                    count += 1                        # @c 101 @p 2
                return count                          # @c 104 @p 2

            def remove_nth(self, n):
                prev = self.head                      # @c 109 @p 4 @say prev starts at the head, {prev}
                size = self.get_size()                # @c 110 @p 5 @say The list has {size} nodes
                if n == size:                         # @c "if(n == size){" @p 6 @if n == size => n = size: the head goes | Walk {size - n - 1} steps
                    todel = self.head                 # @c "if(n == size){" @p 6
                    out.append('Going to delete : ' + str(todel.data))   # @c "if(n == size){" @p 6
                    self.head = self.head.next        # @c "if(n == size){" @p 6 @say The head moves on to {self.head}
                    if self.head is None:             # @c "if(n == size){" @p 6
                        self.tail = None              # @c "if(n == size){" @p 6
                    return                            # @c "if(n == size){" @p 6
                for i in range(size - n - 1):         # @c 112 @p 7 @say Step {i + 1} of {size - n - 1}
                    prev = prev.next                  # @c 113 @p 8 @say prev moves to {prev}
                todel = prev.next                     # @c 115 @p 9 @say The node after prev is {todel}
                out.append('Going to delete : ' + str(todel.data))   # @c 116 @p 10 @say Going to delete {todel}
                prev.next = prev.next.next            # @c 117 @p 11 @say {prev} now skips to {prev.next}
                if todel is self.tail:                # @c "if(todel == tail) tail = prev;" @p 11
                    self.tail = prev                  # @c "if(todel == tail) tail = prev;" @p 11 @say {prev} is the new tail
    ''' + _BUILD + '''

        out = []


        def execute(params):
            ll = _build(params['values'])
            n = params['n']
            ll.remove_nth(n)                          # @c "ll.remove_Nth(k);"
            return ll                                 # @c "return 0;"
    ''',
)

LL_ZIGZAG = entry(
    id='ll-zigzag',
    name='Linked List: Zig-Zag Rearrangement',
    category=CAT,
    source='Linked List/zig_zag_ll.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5, 6, 7]},
    bench=_values,
    view={'type': 'linked_list', 'layout': 'chain', 'val': 'data', 'head': ['^ll.head'],
          'pointers': ['slow', 'fast', 'prev', 'curr', ['next', 'nxt'], 'left', 'right', ['nextLeft', 'next_left'],
                       ['nextRight', 'next_right'], 'tail']},
    desc=[
        'Split the list at its middle with slow and fast pointers.',
        'Reverse the second half.',
        'Weave the halves together: first of the left, first of the reversed right, second of the left, and so on.',
        '1 2 3 4 5 6 7 becomes 1 7 2 6 3 5 4, all in place in O(n).',
    ],
    pseudo='''
        rightHead <- splitAtMid(head)
        right <- reverse(rightHead)
        left <- head
        while left != null and right != null
            nextLeft <- left.next; nextRight <- right.next
            left.next <- right
            right.next <- nextLeft
            left <- nextLeft; right <- nextRight
        if right != null: tail.next <- right
    ''',
    python=_NODE + _LIST + '''


        def split_at_mid(head):
            prev = None                               # @c 94 @p 1
            slow = head                               # @c 95 @p 1
            fast = head                               # @c 96 @p 1
            while fast is not None and fast.next is not None:   # @c 98 @p 1
                prev = slow                           # @c 99 @p 1
                slow = slow.next                      # @c 100 @p 1 @say slow steps to {slow}
                fast = fast.next.next                 # @c 101 @p 1 @say fast jumps to {fast}
            if prev is None:                          # @c "if(prev == NULL) return NULL;" @p 1 @if prev is None => One node or none: no second half | Cut after {prev}
                return None                           # @c "if(prev == NULL) return NULL;" @p 1
            prev.next = None                          # @c 103 @p 1 @say Cut after {prev}
            return slow                               # @c 104 @p 1


        def reverse_ll(head):
            prev = None                               # @c 108 @p 2
            curr = head                               # @c 109 @p 2
            while curr is not None:                   # @c 111 @p 2
                nxt = curr.next                       # @c 112 @p 2
                curr.next = prev                      # @c 113 @p 2 @say Point {curr} back to {prev}
                prev = curr                           # @c 114 @p 2
                curr = nxt                            # @c 115 @p 2
            return prev                               # @c 117 @p 2


        def zigzag(head):
            right_head = split_at_mid(head)           # @c 121 @p 1 @say The right half starts at {right_head}
            right_head_rev = reverse_ll(right_head)   # @c 122 @p 2 @say Reversed, it starts at {right_head_rev}
            left = head                               # @c 124 @p 3
            right = right_head_rev                    # @c 125 @p 3
            tail = right                              # @c 126 @p 3
            while left is not None and right is not None:   # @c 128 @p 4
                next_left = left.next                 # @c 129 @p 5
                next_right = right.next               # @c 130 @p 5
                left.next = right                     # @c 132 @p 6 @say {left} → {right}
                right.next = next_left                # @c 133 @p 7 @say {right} → {next_left}
                tail = right                          # @c 135 @p 8
                left = next_left                      # @c 137 @p 8
                right = next_right                    # @c 138 @p 8
            if right is not None:                     # @c 141 @p 9 @if right is not None => {right} is left over: attach it at the end | Nothing left over
                tail.next = right                     # @c 142 @p 9
            return head                               # @c 144 @p 9
    ''' + _BUILD + '''

        def execute(params):
            ll = _build(params['values'])
            ll.head = zigzag(ll.head)                 # @c 160
            return ll                                 # @c 163
    ''',
)

_CYCLE_HELPER = '''

        def _make_cycle(ll, index):
            if index < 0:
                return
            node = ll.head
            for _ in range(index):
                node = node.next
            ll.tail.next = node
'''

LL_DETECT_CYCLE = entry(
    id='ll-detect-cycle',
    name="Linked List: Detect a Cycle (Floyd's Algorithm)",
    category=CAT,
    source='Linked List/Floyd_Cycle.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5, 6], 'cycle_to': 2},
    bench=lambda n: {'values': list(range(1, n + 1)), 'cycle_to': n // 2},
    view=_ll_view('slow', 'fast', extras=_OUT),
    desc=[
        'The tail is linked back to an earlier node (cycle_to is its index; -1 for no cycle).',
        'slow moves one node per step, fast moves two.',
        'If fast reaches NULL, the list ends: there is no cycle.',
        'In a cycle, fast gains one node per step on slow, so they must meet: there is a cycle.',
        'No extra memory: just two pointers.',
    ],
    pseudo='''
        slow <- head; fast <- head
        while fast != null and fast.next != null
            slow <- slow.next
            fast <- fast.next.next
            if slow = fast
                return true
        return false
    ''',
    python=_NODE + _LIST + '''

        out = []


        def is_cycle(head):
            slow = head                               # @c 112 @p 1
            fast = head                               # @c 113 @p 1 @say slow and fast both start at {head}
            while fast is not None and fast.next is not None:   # @c 115 @p 2 @if fast is not None and fast.next is not None => fast can take two more steps | fast reached the end
                slow = slow.next                      # @c 117 @p 3 @say slow steps to {slow}
                fast = fast.next.next                 # @c 118 @p 4 @say fast jumps to {fast}
                if slow == fast:                      # @c 120 @p 5 @if slow == fast => slow and fast meet at {slow}: there is a cycle | They have not met
                    out.append('Cycle exists')        # @c 122 @p 6
                    return True                       # @c 123 @p 6
            out.append("Cycle doesn't exist")         # @c 127 @p 7
            return False                              # @c 128 @p 7
    ''' + _BUILD + _CYCLE_HELPER + '''

        def execute(params):
            ll = _build(params['values'])
            _make_cycle(ll, params['cycle_to'])
            found = is_cycle(ll.head)                 # @c 142 @say isCycle = {found}
            return found                              # @c 154
    ''',
)

LL_REMOVE_CYCLE = entry(
    id='ll-remove-cycle',
    name='Linked List: Remove a Cycle',
    category=CAT,
    source='Linked List/Remove_Cycle.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(1)'),
    default_input={'values': [1, 2, 3, 4, 5, 6], 'cycle_to': 2},
    bench=lambda n: {'values': list(range(1, n + 1)), 'cycle_to': n // 2},
    view=_ll_view('slow', 'fast', 'prev', extras=_OUT),
    desc=[
        'Find a meeting point with slow (one step) and fast (two steps). No meeting means no cycle.',
        'Move slow back to the head and step both one node at a time; they meet where the cycle starts.',
        'The node before that meeting point (prev) is the last node of the list: cut its link.',
        'If the cycle starts at the head, walk fast round until it is just behind the head instead.',
    ],
    pseudo='''
        slow <- head; fast <- head
        while fast != null and fast.next != null
            slow <- slow.next; fast <- fast.next.next
            if slow = fast: there is a cycle; stop
        if there is no cycle: return
        slow <- head
        if slow = fast (the cycle starts at the head)
            walk fast until fast.next = slow
            fast.next <- null
        else
            prev <- fast
            while slow != fast
                slow <- slow.next; prev <- fast; fast <- fast.next
            prev.next <- null
    ''',
    python=_NODE + _LIST + '''

        out = []


        def remove_cycle(head):
            slow = head                               # @c 131 @p 1
            fast = head                               # @c 132 @p 1
            cycle = False                             # @c 133 @p 1
            while fast is not None and fast.next is not None:   # @c 135 @p 2
                slow = slow.next                      # @c 137 @p 3 @say slow steps to {slow}
                fast = fast.next.next                 # @c 138 @p 3 @say fast jumps to {fast}
                if slow == fast:                      # @c 140 @p 4 @if slow == fast => They meet at {slow}: there is a cycle | They have not met
                    out.append('Cycle Exists')        # @c 142 @p 4
                    cycle = True                      # @c 143 @p 4
                    break                             # @c 144 @p 4
            if not cycle:                             # @c 148 @p 5 @if not cycle => No cycle: nothing to remove | Now find where the cycle starts
                out.append('Cycle Does not Exist')    # @c 150 @p 5
                return                                # @c 151 @p 5
            slow = head                               # @c 154 @p 6 @say slow goes back to the head
            if slow == fast:                          # @c 156 @p 7 @if slow == fast => The cycle starts at the head | Step both until they meet
                while fast.next != slow:              # @c 158 @p 8
                    fast = fast.next                  # @c 160 @p 8
                fast.next = None                      # @c 162 @p 9 @say {fast} is the last node: cut its link
            else:
                prev = fast                           # @c 166 @p 11
                while slow != fast:                   # @c 168 @p 12 @if slow != fast => Not met yet | They meet at {slow}, where the cycle starts
                    slow = slow.next                  # @c 170 @p 13
                    prev = fast                       # @c 171 @p 13
                    fast = fast.next                  # @c 172 @p 13
                prev.next = None                      # @c 174 @p 14 @say {prev} is the last node: cut its link
    ''' + _BUILD + _CYCLE_HELPER + '''

        def execute(params):
            ll = _build(params['values'])
            _make_cycle(ll, params['cycle_to'])
            remove_cycle(ll.head)                     # @c 190
            return ll                                 # @c 203
    ''',
)

LL_QUERIES = entry(
    id='ll-queries',
    name='Linked List: Insert and Delete Queries',
    category=CAT,
    source='Linked List/queries_singly_ll.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'queries': [[0, 10], [2, 5], [1, 20], [1, 30], [0, 40], [2, 0], [0, 50], [2, 2], [1, 60], [2, 3], [2, 3]]},
    bench=lambda n: {'queries': [[i % 3, (i if i % 3 < 2 else 0)] for i in range(n)]},
    view={'type': 'linked_list', 'val': 'data', 'head': ['head'],
          'pointers': [['head', 'head'], ['tail', 'tail'], ['newNode', 'new_node'], 'temp', ['del', 'del_node'], 'rmv'],
          'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=[
        'Each query is X V. X = 0 inserts V at the head, X = 1 inserts V at the tail.',
        'X = 2 deletes the node at index V (from 0), unless V is not a valid index.',
        'Deleting the head moves head on; deleting the last node walks to the second last and makes it the tail.',
        'Deleting in the middle walks to the node before index V and points it past the removed node.',
        'After every query the list is printed.',
    ],
    pseudo='''
        for each query (x, v)
            if x = 0: push_front(v)
            if x = 1: push_back(v)
            if x = 2: delete_node(v)
            print the list
        delete_node(position)
            size <- count of nodes
            if position >= size: return
            if position = 0: head <- head.next
            else if position = size - 1: walk to the second last node, make it the tail
            else: walk to node position - 1, point it past the next node
    ''',
    python='''
        class Node:
            def __init__(self, val):
                self.data = val
                self.next = None


        head = None
        tail = None
        out = []


        def push_back(value):
            global head, tail
            new_node = Node(value)                    # @c 81 @p 3 @say Create a node holding {value}
            if head is None:                          # @c 82 @p 3
                head = tail = new_node                # @c 83 @p 3 @say {new_node} is head and tail
            else:
                tail.next = new_node                  # @c 86 @p 3 @say The tail now points to {new_node}
                tail = new_node                       # @c 87 @p 3


        def push_front(value):
            global head, tail
            new_node = Node(value)                    # @c 92 @p 2 @say Create a node holding {value}
            if head is None:                          # @c 93 @p 2
                head = tail = new_node                # @c 94 @p 2 @say {new_node} is head and tail
            else:
                new_node.next = head                  # @c 97 @p 2 @say {new_node} points to the old head
                head = new_node                       # @c 98 @p 2 @say {new_node} is the new head


        def count_element(temp):
            count = 0                                 # @c 104 @p 7
            while temp is not None:                   # @c 105 @p 7
                count += 1                            # @c 106 @p 7
                temp = temp.next                      # @c 107 @p 7
            return count                              # @c 109 @p 7


        def delete_node(position):
            global head, tail
            index = count_element(head)               # @c 113 @p 7 @say The list has {index} nodes
            if index <= position:                     # @c 115 @p 8 @if index <= position => Index {position} does not exist: skip | Index {position} exists
                return                                # @c 116 @p 8
            elif position == 0:                       # @c 118 @p 9 @if position == 0 => Delete the head | Not the head
                del_node = head                       # @c 119 @p 9
                head = head.next                      # @c 120 @p 9 @say The head moves on to {head}
                del del_node                          # @c 121 @p 9
            elif position == index - 1:               # @c 123 @p 10 @if position == index - 1 => Delete the last node | A middle node
                temp = head                           # @c 124 @p 10
                while temp.next.next is not None:     # @c 125 @p 10
                    temp = temp.next                  # @c 126 @p 10
                temp.next = temp.next.next            # @c 128 @p 10 @say {temp} becomes the last node
                tail = temp                           # @c 129 @p 10
                tail.next = None                      # @c 130 @p 10
            else:
                temp = head                           # @c 133 @p 11
                for i in range(position - 1):         # @c 135 @p 11
                    temp = temp.next                  # @c 136 @p 11 @say temp moves to {temp}
                rmv = temp.next                       # @c 138 @p 11 @say Remove {rmv}
                temp.next = rmv.next                  # @c 139 @p 11 @say {temp} now skips to {temp.next}
                del rmv                               # @c 140 @p 11


        def print_list(temp):
            line = []                                 # @c 144 @p 5
            while temp is not None:                   # @c 145 @p 5
                line.append(temp.data)                # @c 146 @p 5
                temp = temp.next                      # @c 147 @p 5
            out.append(' '.join(map(str, line)))      # @c 149 @p 5


        def execute(params):
            queries = params['queries']
            for x, y in queries:                      # @c 161 @p 1 @say Query {x} {y}
                if x == 0:                            # @c 166 @p 2
                    push_front(y)                     # @c 167 @p 2
                    print_list(head)                  # @c 168 @p 5
                elif x == 1:                          # @c 170 @p 3
                    push_back(y)                      # @c 171 @p 3
                    print_list(head)                  # @c 172 @p 5
                elif x == 2:                          # @c 174 @p 4
                    delete_node(y)                    # @c 175 @p 4
                    print_list(head)                  # @c 176 @p 5
            return out                                # @c 180
    ''',
)

_DBL_VIEW = {'type': 'linked_list', 'val': 'data', 'doubly': True, 'prev': 'previous', 'head': ['self.head', 'dbl.head'],
             'pointers': [['head', ['self.head', 'dbl.head']], ['tail', ['self.tail', 'dbl.tail']], 'temp', ['newNode', 'new_node'], 'i', 'j'],
             'extras': [{'expr': 'out', 'label': 'printed'}]}

DOUBLY = entry(
    id='doubly-linked-list',
    name='Doubly Linked List',
    category=CAT,
    source='Linked List/menu_driven_doubly_ll.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'ops': [['push_back', 10], ['push_back', 20], ['push_back', 30], ['push_front', 5],
                           ['insert', 1, 7], ['erase', 2], ['pop_front'], ['pop_back'], ['reverse'], ['print']]},
    bench=lambda n: {'ops': [['push_back', i] for i in range(n)] + [['reverse'], ['erase', 1]]},
    view=_DBL_VIEW,
    desc=[
        'Each node has a next and a previous pointer, so the list can be walked both ways.',
        'push_back and push_front link the new node both ways and move tail or head.',
        'insert(position, value) walks to the node at that position and links the new node in before it.',
        'erase(position) walks there and points its two neighbours at each other.',
        'reverse swaps the values from both ends inward with i and j.',
    ],
    pseudo='''
        push_back(v): node.previous <- tail; tail.next <- node; tail <- node
        push_front(v): node.next <- head; head.previous <- node; head <- node
        pop_back(): tail <- tail.previous; tail.next <- null
        pop_front(): head <- head.next; head.previous <- null
        insert(position, v)
            temp <- the node at position
            node.next <- temp; node.previous <- temp.previous
            temp.previous.next <- node; temp.previous <- node
        erase(position)
            temp <- the node at position
            temp.previous.next <- temp.next; temp.next.previous <- temp.previous
        reverse(): i <- head; j <- tail
            while i != j and i.previous != j: swap(i.data, j.data); i <- i.next; j <- j.previous
    ''',
    python='''
        class Node:
            def __init__(self, data):
                self.data = data
                self.next = None
                self.previous = None


        out = []


        class DoublyList:
            def __init__(self):
                self.head = None
                self.tail = None

            def push_back(self, data):
                new_node = Node(data)                 # @c 58 @p 1 @say Create a node holding {data}
                if self.head is None:                 # @c 59 @p 1
                    self.head = self.tail = new_node  # @c 60 @p 1 @say {new_node} is head and tail
                else:
                    self.tail.next = new_node         # @c 63 @p 1 @say {self.tail}.next = {new_node}
                    new_node.previous = self.tail     # @c 64 @p 1 @say {new_node}.previous = {self.tail}
                    self.tail = new_node              # @c 65 @p 1 @say {new_node} is the tail

            def push_front(self, data):
                new_node = Node(data)                 # @c 70 @p 2 @say Create a node holding {data}
                if self.head is None:                 # @c 71 @p 2
                    self.head = self.tail = new_node  # @c 72 @p 2
                else:
                    new_node.next = self.head         # @c 75 @p 2 @say {new_node}.next = {self.head}
                    self.head.previous = new_node     # @c 76 @p 2 @say {self.head}.previous = {new_node}
                    self.head = new_node              # @c 77 @p 2 @say {new_node} is the head

            def pop_back(self):
                if self.head is self.tail:            # @c "if(head == tail){ delete head;"#1 @p 3 @if self.head is self.tail => One node: the list becomes empty | More than one node
                    self.head = self.tail = None      # @c "if(head == tail){ delete head;"#1 @p 3
                    return                            # @c "if(head == tail){ delete head;"#1 @p 3
                temp = self.tail                      # @c 82 @p 3
                self.tail = self.tail.previous        # @c 83 @p 3 @say The tail moves back to {self.tail}
                self.tail.next = None                 # @c 84 @p 3 @say {self.tail}.next = NULL
                del temp                              # @c 85 @p 3

            def pop_front(self):
                if self.head is self.tail:            # @c "if(head == tail){ delete head;"#2 @p 4 @if self.head is self.tail => One node: the list becomes empty | More than one node
                    self.head = self.tail = None      # @c "if(head == tail){ delete head;"#2 @p 4
                    return                            # @c "if(head == tail){ delete head;"#2 @p 4
                temp = self.head                      # @c 90 @p 4
                self.head = self.head.next            # @c 91 @p 4 @say The head moves on to {self.head}
                self.head.previous = None             # @c 92 @p 4 @say {self.head}.previous = NULL
                del temp                              # @c 93 @p 4

            def insert(self, position, value):
                if position == 0:                     # @c 129 @p 5
                    self.push_front(value)            # @c 130 @p 5
                elif position == self.size():         # @c 133 @p 5
                    self.push_back(value)             # @c 134 @p 5
                elif position < 0 or position > self.size():   # @c 137 @p 5
                    out.append('Invaild Operation')   # @c 138 @p 5
                    self.forward_traverse()           # @c 139 @p 5
                    return                            # @c 140 @p 5
                else:
                    temp = self.head                  # @c 144 @p 6
                    new_node = Node(value)            # @c 145 @p 6 @say Create a node holding {value}
                    for i in range(position):         # @c 146 @p 6
                        temp = temp.next              # @c 147 @p 6 @say temp moves to {temp}
                    new_node.next = temp              # @c 149 @p 7 @say {new_node}.next = {temp}
                    new_node.previous = temp.previous     # @c 150 @p 7 @say {new_node}.previous = {temp.previous}
                    temp.previous.next = new_node     # @c 151 @p 8 @say {new_node.previous}.next = {new_node}
                    temp.previous = new_node          # @c 152 @p 8 @say {temp}.previous = {new_node}

            def erase(self, position):
                if position == 0:                     # @c 158 @p 9
                    self.pop_front()                  # @c 159 @p 9
                elif position == self.size() - 1:     # @c 162 @p 9
                    self.pop_back()                   # @c 163 @p 9
                elif position < 0 or position >= self.size():   # @c 166 @p 9
                    out.append('Invaild Operation')   # @c 167 @p 9
                    self.forward_traverse()           # @c 168 @p 9
                    return                            # @c 169 @p 9
                else:
                    temp = self.head                  # @c 173 @p 10
                    for i in range(position):         # @c 174 @p 10
                        temp = temp.next              # @c 175 @p 10 @say temp moves to {temp}
                    temp.previous.next = temp.next    # @c 177 @p 11 @say {temp.previous}.next = {temp.next}
                    temp.next.previous = temp.previous    # @c 178 @p 11 @say {temp.next}.previous = {temp.previous}: {temp} is out

            def size(self):
                temp = self.head                      # @c 206 @p 6
                count = 0                             # @c 207 @p 6
                while temp is not None:               # @c 208 @p 6
                    count += 1                        # @c 209 @p 6
                    temp = temp.next                  # @c 210 @p 6
                return count                          # @c 212 @p 6

            def reverse(self):
                i = self.head                         # @c 235 @p 12
                j = self.tail                         # @c 236 @p 12
                while i != j and i.previous != j:     # @c 237 @p 13 @if i != j and i.previous != j => Swap {i} and {j} | i and j met in the middle
                    i.data, j.data = j.data, i.data   # @c 238 @p 13
                    i = i.next                        # @c 239 @p 13
                    j = j.previous                    # @c 240 @p 13

            def forward_traverse(self):
                temp = self.head                      # @c 245
                line = []                             # @c 245
                while temp is not None:               # @c 246
                    line.append(temp.data)            # @c 247
                    temp = temp.next                  # @c 248
                out.append(' '.join(map(str, line)))  # @c 250


        def execute(params):
            ops = params['ops']
            dbl = DoublyList()                        # @c 290
            for op in ops:                            # @c 292
                if op[0] == 'push_back':              # @c 299
                    dbl.push_back(op[1])              # @c 329
                elif op[0] == 'push_front':           # @c 299
                    dbl.push_front(op[1])             # @c 321
                elif op[0] == 'insert':               # @c 299
                    dbl.insert(op[1], op[2])          # @c 341
                elif op[0] == 'erase':                # @c 299
                    dbl.erase(op[1])                  # @c 369
                elif op[0] == 'pop_front':            # @c 299
                    dbl.pop_front()                   # @c 349
                elif op[0] == 'pop_back':             # @c 299
                    dbl.pop_back()                    # @c 354
                elif op[0] == 'reverse':              # @c 299
                    dbl.reverse()                     # @c 374
                elif op[0] == 'print':                # @c 299
                    dbl.forward_traverse()            # @c 302
            return dbl                                # @c 299
    ''',
)

CIRCULAR = entry(
    id='circular-linked-list',
    name='Circular Linked List',
    category=CAT,
    source='Linked List/menu_driven_circular_ll.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5]},
    bench=_values,
    view={'type': 'linked_list', 'val': 'data', 'circular': True, 'head': ['self.head', 'c.head'],
          'pointers': [['head', ['self.head', 'c.head']], ['tail', ['self.tail', 'c.tail']], 'temp', ['newNode', 'new_node']],
          'extras': [{'expr': 'out', 'label': 'printed'}]},
    desc=[
        'The tail\'s next points back to the head, so there is no NULL at the end.',
        'push_back links the old tail to the new node and the new node to the head.',
        'push_front makes the new node the head and re-points the tail at it.',
        'pop_front moves head on and re-points the tail; pop_back walks to the node before the tail.',
        'Printing stops when it comes back round to the head.',
        'The program reads values until -1, appends each, then prints, pops the back, prints, pops the front and prints.',
    ],
    pseudo='''
        push_back(v): tail.next <- node; node.next <- head; tail <- node
        (unused here) push_front(v): node.next <- head; head <- node; tail.next <- head
        pop_front(): head <- head.next; tail.next <- head
        pop_back()
            temp <- head
            while temp.next != tail: temp <- temp.next
            delete tail; temp.next <- head; tail <- temp
        print(): print head, then walk until back at head
    ''',
    python='''
        class Node:
            def __init__(self, data):
                self.data = data
                self.next = None


        out = []


        class CircularList:
            def __init__(self):
                self.head = None
                self.tail = None

            def push_back(self, val):
                new_node = Node(val)                  # @c 42 @p 1 @say Create a node holding {val}
                if self.head is None:                 # @c 43 @p 1
                    self.head = self.tail = new_node  # @c 44 @p 1
                    self.tail.next = self.head        # @c 45 @p 1 @say {new_node} points to itself
                else:
                    self.tail.next = new_node         # @c 48 @p 1 @say {self.tail} → {new_node}
                    new_node.next = self.head         # @c 49 @p 1 @say {new_node} → the head, {self.head}
                    self.tail = new_node              # @c 50 @p 1 @say {new_node} is the tail

            def print(self):
                temp = self.head                      # @c 66 @p 8
                if temp is None:                      # @c "if(temp == NULL){ cout << endl;" @p 8
                    out.append('')                    # @c "if(temp == NULL){ cout << endl;" @p 8
                    return                            # @c "if(temp == NULL){ cout << endl;" @p 8
                line = [temp.data]                    # @c 67 @p 8
                temp = temp.next                      # @c 68 @p 8
                while temp != self.head:              # @c 69 @p 8
                    line.append(temp.data)            # @c 70 @p 8
                    temp = temp.next                  # @c 71 @p 8
                out.append(' '.join(map(str, line)))  # @c 73 @p 8

            def pop_back(self):
                if self.head is self.tail:            # @c "if(head == tail){ delete head;"#1 @p 5 @if self.head is self.tail => One node: the list becomes empty | More than one node
                    self.head = self.tail = None      # @c "if(head == tail){ delete head;"#1 @p 5
                    return                            # @c "if(head == tail){ delete head;"#1 @p 5
                temp = self.head                      # @c 76 @p 5
                while temp.next != self.tail:         # @c 77 @p 6 @if temp.next != self.tail => {temp} is not just before the tail | {temp} is just before the tail
                    temp = temp.next                  # @c 78 @p 6
                temp.next = self.head                 # @c 81 @p 7 @say {temp} now points back to the head
                self.tail = temp                      # @c 82 @p 7 @say The old tail is deleted; {temp} is the tail

            def pop_front(self):
                if self.head is self.tail:            # @c "if(head == tail){ delete head;"#2 @p 3 @if self.head is self.tail => One node: the list becomes empty | More than one node
                    self.head = self.tail = None      # @c "if(head == tail){ delete head;"#2 @p 3
                    return                            # @c "if(head == tail){ delete head;"#2 @p 3
                temp = self.head                      # @c 85 @p 3
                self.head = self.head.next            # @c 86 @p 3 @say The head moves on to {self.head}
                self.tail.next = self.head            # @c 87 @p 3 @say The tail now points to {self.head}
                del temp                              # @c 88 @p 3


        def execute(params):
            values = params['values']
            c = CircularList()                        # @c 149
            for x in values:                          # @c 151
                c.push_back(x)                        # @c 157
            c.print()                                 # @c 163
            c.pop_back()                              # @c 165
            c.print()                                 # @c 167
            c.pop_front()                             # @c 171
            c.print()                                 # @c 173
            return c                                  # @c 181
    ''',
)

BROWSER_HISTORY = entry(
    id='browser-history',
    name='Browser History (Doubly Linked List)',
    category=CAT,
    source='Linked List/browsing_history.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'pages': ['facebook', 'google', 'phitron', 'youtube', 'twitter'],
                   'commands': ['visit phitron', 'prev', 'prev', 'prev', 'prev', 'next', 'visit twitter', 'next', 'next', 'prev', 'visit django', 'prev']},
    bench=lambda n: {'pages': [f'p{i}' for i in range(n)], 'commands': [('next' if i % 3 else f'visit p{i}') for i in range(n)]},
    view={'type': 'linked_list', 'val': 'data', 'doubly': True, 'prev': 'previous', 'head': ['head'],
          'pointers': [['current', 'temp'], 'temp2'], 'extras': [{'expr': 's', 'label': 'command', 'kind': 'value'}, {'expr': 'out', 'label': 'printed'}]},
    desc=[
        'The pages are a doubly linked list; you start at the head.',
        '"visit X" searches the list from the head and moves there if X is in it.',
        '"next" and "prev" follow one link, if there is one.',
        'Anything that cannot be done prints "Not Available" and leaves you where you are.',
    ],
    pseudo='''
        current <- head
        for each command
            if it is "visit X"
                walk from head looking for X; if found, current <- that node
            else if it is "next"
                if current.next = null: print "Not Available"
                else current <- current.next; print it
            else ("prev")
                if current.previous = null: print "Not Available"
                else current <- current.previous; print it
    ''',
    python='''
        class Node:
            def __init__(self, data):
                self.data = data
                self.next = None
                self.previous = None


        head = None
        tail = None
        out = []


        def push_back(val):
            global head, tail
            new_node = Node(val)                      # @c 94
            if head is None:                          # @c 96
                head = tail = new_node                # @c 97
            else:
                tail.next = new_node                  # @c 100
                new_node.previous = tail              # @c 101
                tail = new_node                       # @c 102


        def _build(pages):
            for p in pages:
                push_back(p)


        def execute(params):
            _build(params['pages'])
            temp = head                               # @c 124 @p 1 @say You start at the head, {temp}
            for s in params['commands']:              # @c 126 @p 2 @core @say Command: {s}
                words = s.split()                     # @c 130 @p 2
                word = words[0]                       # @c 132 @p 2
                if word == 'visit':                   # @c 134 @p 3
                    temp2 = head                      # @c 135 @p 4
                    word = words[1]                   # @c 136 @p 4 @say Look for {word} from the head
                    flag = False                      # @c 137 @p 4
                    while temp2 is not None:          # @c 138 @p 4
                        if temp2.data == word:        # @c 139 @p 4 @if temp2.data == word => Found {word} | {temp2} is not {word}
                            out.append(word)          # @c 140 @p 4
                            flag = True               # @c 141 @p 4
                            temp = temp2              # @c 142 @p 4 @say Move to {temp}
                            break                     # @c 143 @p 4
                        temp2 = temp2.next            # @c 145 @p 4
                    if not flag:                      # @c 147 @p 4 @if not flag => {word} is not in the history | Done
                        out.append('Not Available')   # @c 148 @p 4
                elif word == 'next':                  # @c 151 @p 5
                    if temp.next is None:             # @c 152 @p 6 @if temp.next is None => {temp} is the last page | There is a next page
                        out.append('Not Available')   # @c 153 @p 6
                    else:
                        temp = temp.next              # @c 156 @p 7 @say Move forward to {temp}
                        out.append(temp.data)         # @c 157 @p 7
                else:
                    if temp.previous is None:         # @c 161 @p 9 @if temp.previous is None => {temp} is the first page | There is a previous page
                        out.append('Not Available')   # @c 162 @p 9
                    else:
                        temp = temp.previous          # @c 165 @p 10 @say Move back to {temp}
                        out.append(temp.data)         # @c 166 @p 10
            return out                                # @c 171
    ''',
)

ENTRIES = [
    LL_INSERT_HEAD_TAIL, LL_INSERT_POSITION, LL_DELETE_HEAD_TAIL, LL_FREE, LL_SEARCH, LL_SEARCH_RECURSIVE, LL_COUNT,
    LL_REVERSE, LL_SORT, LL_MERGE_SORT, LL_REMOVE_DUPLICATES, LL_REMOVE_NTH, LL_ZIGZAG, LL_DETECT_CYCLE,
    LL_REMOVE_CYCLE, LL_QUERIES, DOUBLY, CIRCULAR, BROWSER_HISTORY,
]
