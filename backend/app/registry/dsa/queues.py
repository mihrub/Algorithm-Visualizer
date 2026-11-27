"""Queues: Queue/ and the queue programs in Lab Work/."""
from . import entry

CAT = 'Queues'
_OUT = [{'expr': 'out', 'label': 'printed'}]


def _nums(n):
    return list(range(1, n + 1))


QUEUE_LL = entry(
    id='queue-linked-list',
    name='Queue (Linked List)',
    category=CAT,
    source='Queue/queue.cpp',
    complexity=('O(1)', 'O(1)', 'O(1)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4]},
    bench=lambda n: {'values': _nums(n)},
    view={'type': 'linked_list', 'val': 'data', 'head': ['self.head', 'q.head'],
          'pointers': [['front', ['self.head', 'q.head']], ['rear', ['self.tail', 'q.tail']], 'temp', ['newNode', 'new_node']],
          'extras': _OUT},
    desc=[
        'The queue is a linked list: the front is the head, the rear is the tail.',
        'push links a new node after the tail and makes it the tail. O(1).',
        'pop moves the head to the next node and deletes the old head. O(1).',
        'front reads the head\'s value; the queue is empty when head is NULL.',
    ],
    pseudo='''
        push(val)
            node <- new node(val)
            if head = null: head <- tail <- node
            else: tail.next <- node; tail <- node
        pop()
            if empty: print "Queue is Empty"; return
            temp <- head; head <- head.next; delete temp
        front(): return head.data
        empty(): return head = null
    ''',
    python='''
        out = []


        class Node:
            def __init__(self, data):
                self.data = data
                self.next = None


        class Queue:
            def __init__(self):
                self.head = None
                self.tail = None

            def push(self, val):
                new_node = Node(val)                  # @c 29 @p 2 @say Create a node holding {val}
                if self.head is None:                 # @c 30 @p 3
                    self.head = self.tail = new_node  # @c 31 @p 3 @say {new_node} is front and rear
                else:
                    self.tail.next = new_node         # @c 34 @p 4 @say The rear, {self.tail}, points to {new_node}
                    self.tail = new_node              # @c 35 @p 4 @say {new_node} is the new rear

            def pop(self):
                if self.empty():                      # @c 40 @p 6
                    out.append('Queue is Empty')      # @c 41 @p 6
                    return                            # @c 42 @p 6
                temp = self.head                      # @c 44 @p 7 @say Dequeue the front, {temp}
                self.head = self.head.next            # @c 45 @p 7 @say The front is now {self.head}
                del temp                              # @c 46 @p 7

            def front(self):
                return self.head.data                 # @c 51 @p 8

            def empty(self):
                return self.head is None              # @c 55 @p 9


        def execute(params):
            values = params['values']
            q = Queue()                               # @c 61
            for x in values:                          # @c 63
                q.push(x)                             # @c 63
            while not q.empty():                      # @c 68
                out.append(q.front())                 # @c 69 @say Print the front, {out[-1]}
                q.pop()                               # @c 70
            return out                                # @c 73
    ''',
)

CIRCULAR_QUEUE = entry(
    id='circular-queue',
    name='Circular Queue (Array)',
    category=CAT,
    source='Queue/circular_queue.cpp',
    complexity=('O(1)', 'O(1)', 'O(1)', 'O(n)'),
    default_input={'capacity': 4, 'values': [1, 2, 3, 4, 5], 'push_after': 5},
    bench=lambda n: {'capacity': n, 'values': _nums(n + 1), 'push_after': 0},
    view={'type': '1d_array', 'expr': ['self.arr', 'q.arr'],
          'pointers': [['front', ['self.f', 'q.f']], ['rear', ['self.r', 'q.r']]],
          'extras': [{'expr': ['self.size', 'q.size'], 'label': 'size', 'kind': 'value'}, *_OUT]},
    desc=[
        'A fixed array of capacity slots, with f (front index), r (rear index) and size.',
        'push moves r forward with wrap-around, r = (r + 1) % capacity, and writes there.',
        'pop moves f forward the same way; nothing is copied or shifted.',
        'Because indices wrap, slots freed at the front are reused at the rear. Every operation is O(1).',
        'size tells full from empty, since f and r alone look the same in both cases.',
    ],
    pseudo='''
        push(x)
            if size = capacity: print "Queue is Full"; return
            r <- (r + 1) mod capacity
            arr[r] <- x; size <- size + 1
        pop()
            if size = 0: print "Queue is Empty"; return
            f <- (f + 1) mod capacity; size <- size - 1
        front(): return arr[f]
    ''',
    python='''
        out = []


        class Queue:
            def __init__(self, capacity):
                self.capacity = capacity
                self.arr = [None] * capacity
                self.size = 0
                self.f = 0
                self.r = -1

            def push(self, data):
                if self.size == self.capacity:        # @c 23 @p 2 @if self.size == self.capacity => The queue is full | {self.size} of {self.capacity} slots used
                    out.append('Queue is Full')       # @c 24 @p 2
                    return                            # @c 25 @p 2
                self.r = (self.r + 1) % self.capacity # @c 27 @p 3 @say rear wraps to index {self.r}
                self.arr[self.r] = data               # @c 28 @p 4 @say arr[{self.r}] = {data}
                self.size += 1                        # @c 29 @p 4

            def pop(self):
                if self.empty():                      # @c 33 @p 6
                    out.append('Queue is Empty')      # @c 34 @p 6
                    return                            # @c 35 @p 6
                self.f = (self.f + 1) % self.capacity # @c 37 @p 7 @say front moves to index {self.f}
                self.size -= 1                        # @c 38 @p 7

            def front(self):
                if self.empty():                      # @c 42 @p 8
                    out.append('Queue is Empty')      # @c 43 @p 8
                    return -1                         # @c 44 @p 8
                return self.arr[self.f]               # @c 46 @p 8

            def empty(self):
                return self.size == 0                 # @c 50

            def print_rear(self):
                out.append(self.arr[self.r])          # @c 54 @say The rear holds {self.arr[self.r]}


        def execute(params):
            capacity, values, again = params['capacity'], params['values'], params['push_after']
            q = Queue(capacity)                       # @c 60
            for x in values:                          # @c 62
                q.push(x)                             # @c 62
            out.append(q.front())                     # @c 68 @say front() = {out[-1]}
            q.pop()                                   # @c 69
            out.append(q.front())                     # @c 70 @say front() = {out[-1]}
            q.push(again)                             # @c 71
            out.append(q.front())                     # @c 72 @say front() = {out[-1]}
            q.print_rear()                            # @c 74
            return out                                # @c 76
    ''',
)

DEQUE = entry(
    id='deque-operations',
    name='Deque (Double-Ended Queue)',
    category=CAT,
    source='Queue/deque.cpp',
    complexity=('O(1)', 'O(1)', 'O(1)', 'O(n)'),
    default_input={'front': [1, 2], 'back': [3, 4]},
    bench=lambda n: {'front': _nums(n // 2), 'back': _nums(n - n // 2)},
    view={'type': 'containers', 'items': [{'expr': 'deq', 'kind': 'deque', 'label': 'deq'}], 'extras': _OUT},
    desc=[
        'A deque allows adding and removing at both ends in O(1).',
        'push_front adds before the front; push_back adds after the back.',
        'pop_front and pop_back remove from either end.',
        'front and back read the two ends without removing.',
    ],
    pseudo='''
        push_front(1); push_front(2)
        push_back(3); push_back(4)
        print the deque, front and back
        pop_back(); pop_front()
        print front, back and the deque
    ''',
    python='''
        from collections import deque

        out = []


        def execute(params):
            fronts, backs = params['front'], params['back']
            if len(fronts) + len(backs) < 3:
                raise ValueError('This program pops twice and then reads the front and back: give it at least 3 values in all.')
            deq = deque()                             # @c 10
            for x in fronts:                          # @c 12 @p 1
                deq.appendleft(x)                     # @c 12 @p 1 @say push_front({x})
            for x in backs:                           # @c 15 @p 2
                deq.append(x)                         # @c 15 @p 2 @say push_back({x})
            out.append(' '.join(map(str, deq)))       # @c 18 @p 3 @say Print {list(deq)}
            out.append('Front : ' + str(deq[0]))      # @c 23 @p 3 @say Front: {deq[0]}
            out.append('Back : ' + str(deq[-1]))      # @c 24 @p 3 @say Back: {deq[-1]}
            deq.pop()                                 # @c 26 @p 4 @say pop_back()
            deq.popleft()                             # @c 27 @p 4 @say pop_front()
            out.append('Front : ' + str(deq[0]))      # @c 29 @p 5
            out.append('Back : ' + str(deq[-1]))      # @c 30 @p 5
            out.append(' '.join(map(str, deq)))       # @c 32 @p 5
            return out                                # @c 37
    ''',
)

QUEUE_TWO_STACKS = entry(
    id='queue-using-two-stacks',
    name='Queue Using Two Stacks',
    category=CAT,
    source='Queue/queue_using_two_stack_2.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5, 6], 'push_after': 12},
    bench=lambda n: {'values': _nums(n), 'push_after': 0},
    view={'type': 'containers', 'items': [
        {'expr': ['self.s', 'q.s'], 'kind': 'stack', 'label': 's (front on top)'},
        {'expr': ['self.ss', 'q.ss'], 'kind': 'stack', 'label': 'ss (helper)'},
    ], 'extras': _OUT},
    desc=[
        'Keep the queue in one stack s with the front on top, so pop and front are O(1).',
        'push(val): move everything from s to the helper ss, push val onto the empty s, then move everything back.',
        'The new value ends at the bottom of s, behind every older value: queue order.',
        'So push costs O(n) and pop costs O(1).',
    ],
    pseudo='''
        push(val)
            while s not empty: push top(s) onto ss; pop s
            push val onto s
            while ss not empty: push top(ss) onto s; pop ss
        pop(): if s not empty: pop s
        front(): return top(s)
    ''',
    python='''
        out = []


        class Queue:
            def __init__(self):
                self.s = []
                self.ss = []

            def push(self, val):
                while self.s:                         # @c 14 @p 2
                    self.ss.append(self.s[-1])        # @c 15 @p 2 @say Move {self.ss[-1]} to the helper
                    self.s.pop()                      # @c 16 @p 2
                self.s.append(val)                    # @c 18 @p 3 @say Push {val} onto the empty s: it is now the back
                while self.ss:                        # @c 19 @p 4
                    self.s.append(self.ss[-1])        # @c 20 @p 4 @say Move {self.s[-1]} back
                    self.ss.pop()                     # @c 21 @p 4

            def pop(self):
                if self.s:                            # @c 25 @p 5
                    self.s.pop()                      # @c 26 @p 5 @say Dequeue the front
                else:
                    out.append('Queue is Empty')      # @c 28 @p 5

            def front(self):
                return self.s[-1]                     # @c 31 @p 6

            def empty(self):
                return len(self.s) == 0               # @c 34

            def size(self):
                return len(self.s)                    # @c 37


        def execute(params):
            values, again = params['values'], params['push_after']
            if len(values) < 2:
                raise ValueError('This program pops once and then reads the front: give it at least 2 values.')
            q = Queue()                               # @c 44
            for x in values:                          # @c 46
                q.push(x)                             # @c 46
            out.append('Front : ' + str(q.front()))   # @c 53
            out.append('Size : ' + str(q.size()))     # @c 54
            out.append('Empty : ' + str(int(q.empty())))   # @c 55
            q.pop()                                   # @c 57
            out.append(str(q.front()))                # @c 59
            out.append('Size : ' + str(q.size()))     # @c 61
            q.push(again)                             # @c 63
            out.append(str(q.front()))                # @c 64
            drained = []                              # @c 66
            while not q.empty():                      # @c 66
                drained.append(q.front())             # @c 67
                q.pop()                               # @c 68
            out.append(' '.join(map(str, drained)))   # @c 70
            out.append('Empty : ' + str(int(q.empty())))   # @c 72
            return out                                # @c 73
    ''',
)

STACK_QUEUE_POP = entry(
    id='stack-using-queue-pop',
    name='Stack Using Queues (Costly Pop)',
    category=CAT,
    source='Queue/stack_using_two_queue.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5, 6, 7, 8]},
    bench=lambda n: {'values': _nums(n)},
    view={'type': 'containers', 'items': [
        {'expr': ['self.q', 's.q'], 'kind': 'queue', 'label': 'q'},
        {'expr': 'q2', 'kind': 'queue', 'label': 'q2'},
    ], 'extras': _OUT},
    desc=[
        'push is just push onto the queue q: O(1). The top of the stack is the back of q.',
        'pop moves every value but the last from q into a new queue q2, drops the last one, and makes q2 the queue.',
        'So pop costs O(n). top reads q.back().',
    ],
    pseudo='''
        push(val): push val onto q
        pop()
            q2 <- empty queue
            while q not empty
                x <- front(q); pop q
                if q is empty: break  (x was the top: drop it)
                push x onto q2
            q <- q2
        top(): return back(q)
    ''',
    python='''
        from collections import deque

        out = []


        class Stack:
            def __init__(self):
                self.q = deque()

            def push(self, val):
                self.q.append(val)                    # @c 14 @p 1 @say Push {val} at the back of q

            def pop(self):
                q2 = deque()                          # @c 18 @p 3
                while self.q:                         # @c 19 @p 4
                    x = self.q[0]                     # @c 20 @p 5
                    self.q.popleft()                  # @c 21 @p 5 @say Take {x} from the front
                    if not self.q:                    # @c 22 @p 6 @if not self.q => {x} was the last: it is the top, drop it | Keep {x}
                        break                         # @c 23 @p 6
                    q2.append(x)                      # @c 24 @p 7 @say Move {x} to q2
                self.q = q2                           # @c 26 @p 8 @say q2 becomes the queue

            def top(self):
                return self.q[-1]                     # @c 30 @p 9

            def empty(self):
                return len(self.q) == 0               # @c 33


        def execute(params):
            values = params['values']
            if len(values) < 1:
                raise ValueError('This program pops once before printing: give it at least 1 value.')
            s = Stack()                               # @c 43
            for x in values:                          # @c 45
                s.push(x)                             # @c 45
            s.pop()                                   # @c 54
            while not s.empty():                      # @c 56
                out.append(s.top())                   # @c 57 @say Print the top, {out[-1]}
                s.pop()                               # @c 58
            return out                                # @c 62
    ''',
)

STACK_QUEUE_PUSH = entry(
    id='stack-using-two-queues',
    name='Stack Using Two Queues (Costly Push)',
    category=CAT,
    source='Queue/stack_using_2_queue.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
    bench=lambda n: {'values': _nums(n)},
    view={'type': 'containers', 'items': [
        {'expr': ['self.q', 's.q'], 'kind': 'queue', 'label': 'q (top at the front)'},
        {'expr': ['self.qq', 's.qq'], 'kind': 'queue', 'label': 'qq (helper)'},
    ], 'extras': _OUT},
    desc=[
        'Keep the stack in queue q with the top at the front, so pop and top are O(1).',
        'push(val): move everything from q to qq, push val onto the empty q, then move everything back behind it.',
        'The new value is at the front: it will be the first out, as a stack needs.',
        'push costs O(n); pop and top are O(1).',
    ],
    pseudo='''
        push(val)
            while q not empty: push front(q) onto qq; pop q
            push val onto q
            while qq not empty: push front(qq) onto q; pop qq
        pop(): if q not empty: pop q
        top(): return front(q)
    ''',
    python='''
        from collections import deque

        out = []


        class Stack:
            def __init__(self):
                self.q = deque()
                self.qq = deque()

            def push(self, val):
                while self.q:                         # @c 14 @p 2
                    self.qq.append(self.q[0])         # @c 15 @p 2 @say Move {self.qq[-1]} to the helper
                    self.q.popleft()                  # @c 16 @p 2
                self.q.append(val)                    # @c 18 @p 3 @say {val} goes first into the empty q: it is the top
                while self.qq:                        # @c 19 @p 4
                    self.q.append(self.qq[0])         # @c 20 @p 4 @say Move {self.q[-1]} back behind it
                    self.qq.popleft()                 # @c 21 @p 4

            def pop(self):
                if self.q:                            # @c 25 @p 5
                    self.q.popleft()                  # @c 26 @p 5 @say Pop the top
                else:
                    out.append('Stack is Empty')      # @c 28 @p 5

            def top(self):
                return self.q[0]                      # @c 31 @p 6

            def empty(self):
                return len(self.q) == 0               # @c 34

            def size(self):
                return len(self.q)                    # @c 37


        def execute(params):
            values = params['values']
            if len(values) < 2:
                raise ValueError('This program pops once and then reads the top: give it at least 2 values.')
            s = Stack()                               # @c 43
            for x in values:                          # @c 45
                s.push(x)                             # @c 45
            out.append('Top : ' + str(s.top()))       # @c 56
            out.append('Empty : ' + str(int(s.empty())))   # @c 57
            out.append('Size : ' + str(s.size()))     # @c 58
            s.pop()                                   # @c 60
            out.append('Top : ' + str(s.top()))       # @c 62
            out.append('Size : ' + str(s.size()))     # @c 63
            drained = []                              # @c 65
            while not s.empty():                      # @c 65
                drained.append(s.top())               # @c 66
                s.pop()                               # @c 67
            out.append(' '.join(map(str, drained)))   # @c 69
            out.append('Empty : ' + str(int(s.empty())))   # @c 71
            return out                                # @c 73
    ''',
)

QUEUE_REVERSAL = entry(
    id='queue-reversal',
    name='Reverse a Queue',
    category=CAT,
    source='Queue/queue_reversal.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5]},
    bench=lambda n: {'values': _nums(n)},
    view={'type': 'containers', 'items': [
        {'expr': '^q', 'kind': 'queue', 'label': 'q'},
        {'expr': 's', 'kind': 'stack', 'label': 's'},
    ], 'extras': _OUT},
    desc=[
        'Dequeue every value onto a stack: the front goes in first and ends at the bottom.',
        'Pop the stack back into the queue: the last value comes out first.',
        'The queue now holds the values in reverse order. O(n) time, O(n) extra space.',
    ],
    pseudo='''
        while q not empty: push front(q) onto s; pop q
        while s not empty: push top(s) onto q; pop s
    ''',
    python='''
        from collections import deque

        out = []


        def queue_reversal(q):
            s = []                                    # @c 11
            while q:                                  # @c 13 @p 1
                s.append(q[0])                        # @c 14 @p 1 @say Move {s[-1]} from the queue to the stack
                q.popleft()                           # @c 15 @p 1
            while s:                                  # @c 18 @p 2
                q.append(s[-1])                       # @c 19 @p 2 @say Move {q[-1]} back into the queue
                s.pop()                               # @c 20 @p 2


        def execute(params):
            values = params['values']
            q = deque()                               # @c 28
            for x in values:                          # @c 30
                q.append(x)                           # @c 33
            queue_reversal(q)                         # @c 36
            while q:                                  # @c 38
                out.append(q[0])                      # @c 39
                q.popleft()                           # @c 40
            return out                                # @c 43
    ''',
)

INTERLEAVE = entry(
    id='interleave-queues',
    name='Interleave the Halves of a Queue',
    category=CAT,
    source='Queue/interleave_two_queues.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [1, 2, 3, 4, 5, 6]},
    bench=lambda n: {'values': _nums(2 * (n // 2) or 2)},
    view={'type': 'containers', 'items': [
        {'expr': 'q', 'kind': 'queue', 'label': 'q'},
        {'expr': 'qq', 'kind': 'queue', 'label': 'qq'},
    ], 'extras': _OUT},
    desc=[
        'Move the first half of q into a second queue qq.',
        'Then repeat while q is not empty: rotate one value of the first half to the back of qq, then append one value from q.',
        'qq ends up as first[0], second[0], first[1], second[1], …',
    ],
    pseudo='''
        half <- n / 2
        repeat half times: push front(q) onto qq; pop q
        while q not empty
            a <- front(qq); push a onto qq; pop qq
            b <- front(q); push b onto qq; pop q
        print qq
    ''',
    python='''
        from collections import deque

        out = []


        def execute(params):
            values = params['values']
            q = deque()                               # @c 10
            n = len(values)                           # @c 12
            for x in values:                          # @c 14
                q.append(x)                           # @c 17
            half = n // 2                             # @c 20 @p 1 @say half = {half}
            qq = deque()                              # @c 22 @p 2
            while half:                               # @c 23 @p 2
                half -= 1                             # @c 23 @p 2
                qq.append(q[0])                       # @c 24 @p 2 @say Move {qq[-1]} to qq
                q.popleft()                           # @c 25 @p 2
            while q:                                  # @c 28 @p 3
                a = qq[0]                             # @c 30 @p 4
                qq.append(a)                          # @c 31 @p 4 @say Rotate {a} to the back of qq
                qq.popleft()                          # @c 32 @p 4
                b = q[0]                              # @c 34 @p 5
                qq.append(b)                          # @c 35 @p 5 @say Then append {b} from q
                q.popleft()                           # @c 36 @p 5
            while qq:                                 # @c 40 @p 6
                out.append(qq[0])                     # @c 41 @p 6
                qq.popleft()                          # @c 42 @p 6
            return out                                # @c 46
    ''',
)

FIRST_NON_REPEATING = entry(
    id='first-non-repeating-character',
    name='First Non-Repeating Character in a Stream',
    category=CAT,
    source='Queue/first_non_repeating_char.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'s': 'aabc'},
    bench=lambda n: {'s': ''.join(chr(97 + (i * 7) % 26) for i in range(n))},
    view={'type': 'containers', 'items': [
        {'expr': 's', 'kind': 'list', 'label': 's', 'at': 'i'},
        {'expr': 'q', 'kind': 'queue', 'label': 'candidates'},
        {'expr': '{chr(97 + k): c for k, c in enumerate(freq) if c}', 'kind': 'value', 'label': 'freq'},
    ], 'extras': _OUT},
    desc=[
        'Read the characters one at a time; after each one, print the first character seen exactly once so far.',
        'Every character joins a queue of candidates, and its count goes up.',
        'Drop candidates from the front while they have been seen more than once.',
        'The front of the queue is the answer, or -1 when the queue is empty. Each character is queued and dropped once: O(n).',
    ],
    pseudo='''
        for each character c
            push c onto q; freq[c] <- freq[c] + 1
            while q not empty and freq[front(q)] > 1
                pop q
            print -1 if q is empty, else front(q)
    ''',
    python='''
        from collections import deque

        out = []


        def first_non_repeating_char(s):
            q = deque()                               # @c 10
            freq = [0] * 27                           # @c 11
            length = len(s)                           # @c 12
            for i in range(length):                   # @c 13 @p 1 @say Read '{s[i]}'
                q.append(s[i])                        # @c 14 @p 2
                freq[ord(s[i]) - ord('a')] += 1       # @c 15 @p 2 @say '{s[i]}' seen {freq[ord(s[i]) - ord('a')]} times
                while q and freq[ord(q[0]) - ord('a')] > 1:   # @c 16 @p 3 @if q and freq[ord(q[0]) - ord('a')] > 1 => '{q[0]}' repeats: drop it | The front is unique
                    q.popleft()                       # @c 17 @p 4
                if not q:                             # @c 19 @p 5
                    out.append('-1')                  # @c 20 @p 5 @say Print -1
                else:
                    out.append(q[0])                  # @c 23 @p 5 @say Print '{q[0]}'


        def execute(params):
            s = params['s']
            first_non_repeating_char(s)               # @c 32
            return out                                # @c 34
    ''',
)

ACKERMANN = entry(
    id='ackermann-function',
    name='Ackermann Function',
    category=CAT,
    source='Queue/ackermann_function.cpp',
    complexity=('O(1)', 'O(A(m,n))', 'O(A(m,n))', 'O(A(m,n))'),
    default_input={'m': 2, 'n': 2},
    bench=lambda n: {'m': 2, 'n': n},
    bench_sizes=[1, 2, 3, 4],
    view={'type': 'containers', 'items': [{'expr': '@calls', 'kind': 'stack', 'label': 'calls in progress'}],
          'extras': [{'expr': 'a', 'label': 'answer', 'kind': 'value'}]},
    desc=[
        'A(0, n) = n + 1.',
        'A(m, 0) = A(m - 1, 1).',
        'A(m, n) = A(m - 1, A(m, n - 1)): the inner call must finish before the outer one can start.',
        'It grows faster than any loop-nesting can express (it is not primitive recursive); even A(4, 2) has 19,729 digits.',
        'The stack drawn here is the chain of calls still waiting for an answer.',
    ],
    pseudo='''
        ackermann(m, n)
            if m = 0: return n + 1
            if m > 0 and n = 0: return ackermann(m - 1, 1)
            if m > 0 and n > 0: return ackermann(m - 1, ackermann(m, n - 1))
    ''',
    python='''
        def ackermann(m, n):
            if m == 0:                                # @c 9 @p 2 @if m == 0 => A(0, {n}) = {n + 1} | m = {m} is not 0
                return n + 1                          # @c 10 @p 2
            elif m > 0 and n == 0:                    # @c 12 @p 3 @if m > 0 and n == 0 => A({m}, 0) = A({m - 1}, 1) | n = {n} is not 0
                return ackermann(m - 1, 1)            # @c 13 @p 3
            elif m > 0 and n > 0:                     # @c 15 @p 4 @say A({m}, {n}) = A({m - 1}, A({m}, {n - 1})): first the inner call
                return ackermann(m - 1, ackermann(m, n - 1))   # @c 16 @p 4
            return 0                                  # @c 18


        def execute(params):
            m, n = params['m'], params['n']
            a = ackermann(m, n)                       # @c 26 @say A({m}, {n}) = {a}
            return a                                  # @c 29
    ''',
)

ENTRIES = [QUEUE_LL, CIRCULAR_QUEUE, DEQUE, QUEUE_TWO_STACKS, STACK_QUEUE_POP, STACK_QUEUE_PUSH, QUEUE_REVERSAL,
           INTERLEAVE, FIRST_NON_REPEATING, ACKERMANN]
