"""Stacks: Stack/ and the stack programs in Lab Work/."""
import random

from . import entry

CAT = 'Stacks'


def _infix_bench(n):
    rnd = random.Random(n)
    letters = 'abcdefghijklmnopqrstuvwxyz'
    parts = [letters[0]]
    for i in range(1, n):
        parts.append(rnd.choice('+-*/'))
        parts.append(letters[i % 26])
    return {'infix': ''.join(parts)}


INFIX_TO_POSTFIX = entry(
    id='infix-to-postfix',
    name='Infix to Postfix',
    category=CAT,
    source='Stack/infix_to_postix.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'infix': 'a+b*(c-d)/e'},
    bench=_infix_bench,
    view={'type': 'containers', 'items': [
        {'expr': 'infix', 'kind': 'list', 'label': 'infix', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'operator stack'},
        {'expr': 'postfix', 'kind': 'text', 'label': 'postfix'},
    ]},
    desc=[
        'Read the infix expression left to right.',
        'An operand (a letter) goes straight to the postfix output.',
        'An opening bracket is pushed onto the stack.',
        'A closing bracket pops operators to the output until the matching opening bracket, which is discarded.',
        'An operator first pops every operator of greater or equal precedence, then is pushed.',
        'At the end, pop whatever is left on the stack to the output.',
    ],
    pseudo='''
        for each character c of infix
            if c is an operand
                append c to postfix
            else if c = '('
                push c
            else if c = ')'
                while top != '('
                    append pop() to postfix
                pop the '('
            else (c is an operator)
                while precedence(top) >= precedence(c) and top != '('
                    append pop() to postfix
                push c
        while the stack is not empty
            append pop() to postfix
    ''',
    python='''
        def precedence(ch):
            if ch == '+' or ch == '-':            # @c 11
                return 1                          # @c 12
            if ch == '*' or ch == '/':            # @c 13
                return 2                          # @c 14
            if ch == '^':                         # @c 15
                return 3                          # @c 16
            return -1                             # @c 17


        def execute(params):
            infix = params['infix']
            postfix = ''                          # @c 26
            s = []                                # @c 28
            length = len(infix)                   # @c 29
            for i in range(length):               # @c 31 @p 1 @say Read '{infix[i]}'
                if infix[i].isalpha():            # @c 33 @p 2 @if infix[i].isalpha() => '{infix[i]}' is an operand | '{infix[i]}' is not an operand
                    postfix += infix[i]           # @c 34 @p 3 @say Write '{infix[i]}' to the output
                elif infix[i] == '(':             # @c 36 @p 4 @if infix[i] == '(' => An opening bracket | Not an opening bracket
                    s.append(infix[i])            # @c 37 @p 5 @say Push '(' onto the stack
                elif infix[i] == ')':             # @c 39 @p 6 @if infix[i] == ')' => A closing bracket: empty the stack down to '(' | Not a closing bracket
                    while s and s[-1] != '(':     # @c 41 @p 7 @if s and s[-1] != '(' => '{s[-1]}' is above the '(' | Reached the '('
                        postfix += s[-1]          # @c 43 @p 8 @say Write '{postfix[-1]}' to the output
                        s.pop()                   # @c 44 @p 8 @say Pop it off the stack
                    if s:                         # @c 47 @p 9
                        s.pop()                   # @c 48 @p 9 @say Discard the '('
                elif infix[i] == '+' or infix[i] == '-' or infix[i] == '*' or infix[i] == '/' or infix[i] == '^':   # @c 51 @p 10 @say '{infix[i]}' is an operator
                    ch = infix[i]                 # @c 53 @p 10
                    while s and precedence(s[-1]) >= precedence(ch) and s[-1] != '(':   # @c 54 @p 11 @if s and precedence(s[-1]) >= precedence(ch) and s[-1] != '(' => '{s[-1]}' has precedence at least that of '{ch}': it leaves first | Nothing on top outranks '{ch}'
                        postfix += s[-1]          # @c 56 @p 12 @say Write '{postfix[-1]}' to the output
                        s.pop()                   # @c 57 @p 12 @say Pop it off the stack
                    s.append(ch)                  # @c 59 @p 13 @say Push '{ch}'
            while s:                              # @c 63 @p 14 @if s => The input is used up; '{s[-1]}' is still on the stack | The stack is empty
                postfix += s[-1]                  # @c 65 @p 15 @say Write '{postfix[-1]}' to the output
                s.pop()                           # @c 66 @p 15 @say Pop it off the stack
            return postfix                        # @c 69 @say Postfix: {postfix}
    ''',
)

_OUT = [{'expr': 'out', 'label': 'printed'}]


def _nums(n):
    return list(range(1, n + 1))


STACK_ARRAY = entry(
    id='stack-array',
    name='Stack (Array)',
    category=CAT,
    source='Stack/stack_using_array.cpp',
    complexity=('O(1)', 'O(1)', 'O(1)', 'O(n)'),
    default_input={'values': [10, 20, 30, 40]},
    bench=lambda n: {'values': _nums(min(n, 9))},
    bench_sizes=[2, 4, 6, 9],
    view={'type': 'containers', 'items': [
        {'expr': ['self.arr', 's.arr'], 'size': ['self.count + 1', 's.count + 1'], 'kind': 'stack', 'label': 'arr[0..count]'},
        {'expr': ['self.count', 's.count'], 'kind': 'value', 'label': 'count'},
    ], 'extras': _OUT},
    desc=[
        'The stack is an array of SIZE slots and count, the index of the top (-1 when empty).',
        'push checks for overflow, then writes the value at ++count.',
        'pop checks for underflow, then just moves count down: the old value stays in the array but is no longer on the stack.',
        'top returns arr[count]; every operation is O(1).',
        'print pops as it prints, so the stack is empty afterwards and the last pop reports Underflow.',
    ],
    pseudo='''
        push(val)
            if count = SIZE - 1: print "Overflow"; return
            count <- count + 1; arr[count] <- val
        pop()
            if count = -1: print "Underflow"; return
            count <- count - 1
        top()
            return arr[count] if not empty, else -1
        print()
            while count != -1: print arr[count]; count <- count - 1
    ''',
    python='''
        SIZE = 10
        out = []


        class Stack:
            def __init__(self):
                self.arr = [0] * SIZE
                self.count = -1

            def push(self, val):
                if self.count == SIZE - 1:            # @c 15 @p 2 @if self.count == SIZE - 1 => The stack is full | There is room
                    out.append('Overflow')            # @c 16 @p 2
                    return                            # @c 17 @p 2
                self.count += 1                       # @c 19 @p 3
                self.arr[self.count] = val            # @c 19 @p 3 @say Push {val}: arr[{self.count}] = {val}

            def pop(self):
                if self.count == -1:                  # @c 22 @p 5 @if self.count == -1 => The stack is empty | Pop {self.arr[self.count]}
                    out.append('Underflow')           # @c 23 @p 5 @say Underflow
                    return                            # @c 24 @p 5
                self.count -= 1                       # @c 26 @p 6 @say count = {self.count}

            def top(self):
                if not self.empty():                  # @c 29 @p 8
                    return self.arr[self.count]       # @c 30 @p 8
                else:
                    return -1                         # @c 32 @p 8

            def empty(self):
                return self.count == -1               # @c 35

            def print(self):
                line = []                             # @c 38 @p 10
                while self.count != -1:               # @c 38 @p 10
                    line.append(self.arr[self.count]) # @c 39 @p 10 @say Print {line[-1]}
                    self.count -= 1                   # @c 39 @p 10
                out.append(' '.join(map(str, line)))  # @c 41 @p 10


        def execute(params):
            values = params['values']
            s = Stack()                               # @c 47
            for x in values:                          # @c 49
                s.push(x)                             # @c 55
            out.append(s.top())                       # @c 58 @say top() = {out[-1]}
            s.pop()                                   # @c 59
            out.append(s.top())                       # @c 60 @say top() = {out[-1]}
            s.print()                                 # @c 62
            out.append(int(s.empty()))                # @c 63 @say empty() = {out[-1]}
            s.pop()                                   # @c 64
            return out                                # @c 67
    ''',
)

STACK_LINKED_LIST = entry(
    id='stack-linked-list',
    name='Stack (Linked List)',
    category=CAT,
    source='Stack/stack_ll.cpp',
    complexity=('O(1)', 'O(1)', 'O(1)', 'O(n)'),
    default_input={'push': [34, 56], 'pops': 1},
    bench=lambda n: {'push': _nums(n), 'pops': n // 2},
    view={'type': 'linked_list', 'val': 'data', 'head': ['self.head', 'll.head'],
          'pointers': [['top', ['self.head', 'll.head']], 'temp', ['newNode', 'new_node']], 'extras': _OUT},
    desc=[
        'The top of the stack is the head of a singly linked list.',
        'push is push_front: the new node points at the old head and becomes the head. O(1).',
        'pop is pop_front: the head moves to the next node and the old head is deleted. O(1).',
        'The stack grows without a fixed size, one node per value.',
    ],
    pseudo='''
        push(val)  (push_front)
            node <- new node(val)
            node.next <- head
            head <- node
        pop()  (pop_front)
            temp <- head
            head <- head.next
            delete temp
    ''',
    python='''
        out = []


        class Node:
            def __init__(self, data):
                self.data = data
                self.next = None


        class List:
            def __init__(self):
                self.head = None
                self.tail = None

            def push_front(self, val):
                new_node = Node(val)                  # @c 28 @p 2 @say Create a node holding {val}
                if self.head is None:                 # @c 30 @p 3
                    self.head = self.tail = new_node  # @c 31 @p 4 @say {new_node} is the top
                else:
                    new_node.next = self.head         # @c 34 @p 3 @say {new_node} points to the old top, {self.head}
                    self.head = new_node              # @c 35 @p 4 @say {new_node} is the new top

            def pop_front(self):
                temp = self.head                      # @c 41 @p 6 @say Pop the top, {temp}
                self.head = self.head.next            # @c 42 @p 7 @say The top is now {self.head}
                temp.next = None                      # @c 43 @p 8
                del temp                              # @c 44 @p 8

            def print(self):
                temp = self.head                      # @c 48
                while temp is not None:               # @c 50
                    out.append(temp.data)             # @c 51
                    temp = temp.next                  # @c 52


        def execute(params):
            pushes, pops = params['push'], params['pops']
            ll = List()                               # @c 86
            for v in pushes:                          # @c 87
                ll.push_front(v)                      # @c 87
            ll.print()                                # @c 90
            for _ in range(pops):                     # @c 92
                ll.pop_front()                        # @c 92
            ll.print()                                # @c 93
            return out                                # @c 98
    ''',
)

VALID_PARENTHESES = entry(
    id='valid-parentheses',
    name='Valid Parentheses',
    category=CAT,
    source='Stack/valid_paranthesis.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'strings': ['{({[()]})}', '{()))))[(((]]]']},
    bench=lambda n: {'strings': ['(' * n + ')' * n]},
    view={'type': 'containers', 'items': [
        {'expr': 'text', 'kind': 'list', 'label': 'str', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'stack'},
    ], 'extras': _OUT},
    desc=[
        'Push every opening bracket.',
        'A closing bracket must match the bracket on top of the stack: pop it if it does.',
        'A closing bracket with an empty stack, or the wrong kind on top, means the string is not valid.',
        'At the end the string is valid only if the stack is empty (every bracket was closed).',
    ],
    pseudo='''
        for each character ch
            if ch is ( { or [
                push ch
            else
                if the stack is empty: return false
                if top matches ch: pop
                else: return false
        return stack is empty
    ''',
    python='''
        out = []


        def is_valid(text):
            s = []                                    # @c 11 @p 1
            for i in range(len(text)):                # @c 13 @p 1
                ch = text[i]                          # @c 14 @p 1 @say Read '{ch}'
                if text[i] == '(' or text[i] == '{' or text[i] == '[':   # @c 15 @p 2 @if text[i] in '({[' => '{ch}' opens a bracket | '{ch}' closes a bracket
                    s.append(text[i])                 # @c 16 @p 3 @say Push '{ch}'
                else:
                    if not s:                         # @c 19 @p 5 @if not s => Nothing is open: not valid | '{s[-1]}' is on top
                        return False                  # @c 20 @p 5
                    top = s[-1]                       # @c 22 @p 6
                    if (top == '(' and ch == ')') or (top == '{' and ch == '}') or (top == '[' and ch == ']'):   # @c 23 @p 6 @if (top == '(' and ch == ')') or (top == '{' and ch == '}') or (top == '[' and ch == ']') => '{top}' and '{ch}' match | '{top}' and '{ch}' do not match: not valid
                        s.pop()                       # @c 24 @p 6 @say Pop '{top}'
                    else:
                        return False                  # @c 27 @p 7
            return not s                              # @c 31 @p 8 @if not s => Every bracket was closed: valid | Brackets were left open: not valid


        def execute(params):
            for text in params['strings']:            # @c 39
                out.append('YES' if is_valid(text) else 'NO')   # @c 39
            return out                                # @c 42
    ''',
)

POLISH_NOTATION = entry(
    id='infix-to-prefix',
    name='Infix to Postfix and Prefix (Polish Notation)',
    category=CAT,
    source='Stack/polish_notation.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'infix': '(a-b/c)*(a/k-l)'},
    bench=_infix_bench,
    view={'type': 'containers', 'items': [
        {'expr': 'infix', 'kind': 'list', 'label': 'infix', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'operator stack'},
        {'expr': ['prefix', 'postfix'], 'kind': 'text', 'label': 'output'},
    ], 'extras': _OUT},
    desc=[
        'Postfix: operands go to the output; operators wait on a stack until something of higher precedence, or equal precedence except ^, arrives.',
        'Prefix: reverse the infix and swap ( with ).',
        'Convert that with the same stack method (popping on equal precedence only for ^, which is right-associative).',
        'Reverse the result: that is the prefix (Polish) form.',
    ],
    pseudo='''
        infix_to_postfix(infix)
            for each character c
                operand: append; '(': push; ')': pop to the output until '('
                operator: pop while top has higher precedence, or equal and c != '^'; push c
            pop the rest to the output
        infix_to_prefix(infix)
            reverse infix; swap '(' and ')'
            for each character c
                operand: append; '(': push; ')': pop to the output until '('
                operator: pop while top has higher precedence, or equal and c = '^'; push c
            pop the rest to the output
            reverse the output
    ''',
    python='''
        out = []


        def precedence(c):
            if c == '+' or c == '-':                  # @c 10
                return 1                              # @c 11
            elif c == '*' or c == '/':                # @c 12
                return 2                              # @c 13
            elif c == '^':                            # @c 14
                return 3                              # @c 15
            else:
                return -1                             # @c 17


        def infix_to_postfix(infix):
            postfix = ''                              # @c 20 @p 1
            s = []                                    # @c 21 @p 1
            for i in range(len(infix)):               # @c 22 @p 2 @say Read '{infix[i]}'
                if infix[i].isalpha():                # @c 23 @p 3
                    postfix += infix[i]               # @c 24 @p 3 @say Operand '{infix[i]}' to the output
                elif infix[i] == '(':                 # @c 26 @p 3
                    s.append(infix[i])                # @c 27 @p 3 @say Push '('
                elif infix[i] == ')':                 # @c 29 @p 3
                    while s[-1] != '(':               # @c 30 @p 3
                        postfix += s[-1]              # @c 31 @p 3 @say Pop '{postfix[-1]}' to the output
                        s.pop()                       # @c 32 @p 3
                    s.pop()                           # @c 34 @p 3 @say Discard the '('
                else:
                    while s and s[-1] != '(' and (precedence(infix[i]) < precedence(s[-1]) or (precedence(infix[i]) == precedence(s[-1]) and infix[i] != '^')):   # @c 37 @p 4
                        postfix += s[-1]              # @c 38 @p 4 @say Pop '{postfix[-1]}' to the output
                        s.pop()                       # @c 39 @p 4
                    s.append(infix[i])                # @c 41 @p 4 @say Push '{infix[i]}'
            while s:                                  # @c 44 @p 5
                postfix += s[-1]                      # @c 45 @p 5 @say Pop '{postfix[-1]}' to the output
                s.pop()                               # @c 46 @p 5
            return postfix                            # @c 48 @p 5 @say Postfix: {postfix}


        def infix_to_prefix(infix):
            infix = infix[::-1]                       # @c 54 @p 7 @say Reverse the infix: {infix}
            infix = list(infix)                       # @c 54 @p 7
            for i in range(len(infix)):               # @c 56 @p 7
                if infix[i] == '(':                   # @c 57 @p 7
                    infix[i] = ')'                    # @c 58 @p 7 @say Swap '(' for ')'
                elif infix[i] == ')':                 # @c 60 @p 7
                    infix[i] = '('                    # @c 61 @p 7 @say Swap ')' for '('
            prefix = ''                               # @c 65 @p 8
            s = []                                    # @c 66 @p 8
            for i in range(len(infix)):               # @c 68 @p 8 @say Read '{infix[i]}'
                if infix[i].isalpha():                # @c 69 @p 9
                    prefix += infix[i]                # @c 70 @p 9 @say Operand '{infix[i]}' to the output
                elif infix[i] == '(':                 # @c 72 @p 9
                    s.append(infix[i])                # @c 73 @p 9 @say Push '('
                elif infix[i] == ')':                 # @c 75 @p 9
                    while s[-1] != '(':               # @c 76 @p 9
                        prefix += s[-1]               # @c 77 @p 9 @say Pop '{prefix[-1]}' to the output
                        s.pop()                       # @c 78 @p 9
                    s.pop()                           # @c 80 @p 9 @say Discard the '('
                else:
                    while s and s[-1] != '(' and (precedence(infix[i]) < precedence(s[-1]) or (precedence(infix[i]) == precedence(s[-1]) and infix[i] == '^')):   # @c 83 @p 10
                        prefix += s[-1]               # @c 84 @p 10 @say Pop '{prefix[-1]}' to the output
                        s.pop()                       # @c 85 @p 10
                    s.append(infix[i])                # @c 87 @p 10 @say Push '{infix[i]}'
            while s:                                  # @c 91 @p 11
                prefix += s[-1]                       # @c 92 @p 11 @say Pop '{prefix[-1]}' to the output
                s.pop()                               # @c 93 @p 11
            prefix = prefix[::-1]                     # @c 95 @p 12 @say Reverse it: prefix = {prefix}
            return prefix                             # @c 97 @p 12


        def execute(params):
            infix = params['infix']
            postfix = infix_to_postfix(infix)         # @c 106 @say Postfix: {postfix}
            out.append('Postfix : ' + postfix)        # @c 107
            prefix = infix_to_prefix(infix)           # @c 109 @say Prefix: {prefix}
            out.append('Prefix : ' + prefix)          # @c 110
            return out                                # @c 113
    ''',
)

EVALUATE_POSTFIX = entry(
    id='evaluate-postfix',
    name='Evaluate a Postfix Expression',
    category=CAT,
    source='Stack/evaluate_postfix.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'postfix': '231*+9-'},
    bench=lambda n: {'postfix': '1' + '1+' * max(1, n - 1)},
    view={'type': 'containers', 'items': [
        {'expr': 'postfix', 'kind': 'list', 'label': 'postfix', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'stack'},
    ], 'extras': _OUT},
    desc=[
        'Read the expression left to right. Operands are single digits.',
        'A digit is pushed as a number.',
        'An operator pops a (the top) and then b, computes b op a, and pushes the result.',
        'At the end the only value on the stack is the answer.',
        'Division truncates toward zero, as C++ integer division does.',
    ],
    pseudo='''
        for each character ch
            if ch is a digit
                push(ch - '0')
            else if ch is + - * /
                a <- pop()
                b <- pop()
                push(b ch a)
        print top
    ''',
    python='''
        import math

        out = []


        def evaluate(a, b, c):
            if c == '+':                              # @c 10
                return b + a                          # @c 11
            elif c == '-':                            # @c 12
                return b - a                          # @c 13
            elif c == '*':                            # @c 14
                return b * a                          # @c 15
            elif c == '/':                            # @c 16
                return int(b / a)                     # @c 17
            elif c == '^':                            # @c 18
                return int(math.pow(b, a))            # @c 19
            else:
                return 0                              # @c 21


        def evaluate_postfix(postfix):
            s = []                                    # @c 25 @p 1
            for i in range(len(postfix)):             # @c 26 @p 1
                ch = postfix[i]                       # @c 27 @p 1 @say Read '{ch}'
                if ch.isdigit():                      # @c 28 @p 2 @if ch.isdigit() => '{ch}' is an operand | '{ch}' is not a digit
                    s.append(ord(ch) - ord('0'))      # @c 29 @p 3 @say Push {s[-1]}
                elif ch == '+' or ch == '-' or ch == '*' or ch == '/':   # @c 31 @p 4 @if ch in '+-*/' => '{ch}' is an operator | Skip '{ch}'
                    a = s[-1]                         # @c 32 @p 5 @say a = {a}
                    s.pop()                           # @c 33 @p 5
                    b = s[-1]                         # @c 34 @p 6 @say b = {b}
                    s.pop()                           # @c 35 @p 6
                    result = evaluate(a, b, ch)       # @c 36 @p 7 @say {b} {ch} {a} = {result}
                    s.append(result)                  # @c 37 @p 7 @say Push {result}
            out.append(s[-1])                         # @c 40 @p 8 @say The result is {s[-1]}


        def execute(params):
            postfix = params['postfix']
            evaluate_postfix(postfix)                 # @c 48
            return out                                # @c 50
    ''',
)

NEXT_GREATER = entry(
    id='next-greater-element',
    name='Next Greater Element',
    category=CAT,
    source='Stack/next_greater_element.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'arr': [6, 8, 0, 1, 3]},
    bench=lambda n: {'arr': [(i * 37) % 101 for i in range(n)]},
    view={'type': 'containers', 'items': [
        {'expr': 'arr', 'kind': 'list', 'label': 'arr', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'stack'},
        {'expr': 'ans', 'kind': 'list', 'label': 'ans'},
    ], 'extras': _OUT},
    desc=[
        'Walk the array from the right; the stack holds candidates for "next greater", nearest on top.',
        'Pop every candidate that is not greater than the current value: it can never be the answer for anything to the left.',
        'If the stack is empty there is no greater value to the right (-1); otherwise the top is the answer.',
        'Push the current value as a candidate. Each value is pushed and popped at most once, so it is O(n).',
    ],
    pseudo='''
        ans[n-1] <- -1; push(arr[n-1])
        for i from n-2 down to 0
            while stack not empty and arr[i] >= top
                pop
            ans[i] <- -1 if stack empty, else top
            push(arr[i])
        print ans
    ''',
    python='''
        out = []


        def next_greater(arr, ans):
            s = []                                    # @c 10 @p 1
            index = len(arr) - 1                      # @c 11 @p 1
            ans[index] = -1                           # @c 12 @p 1 @say ans[{index}] = -1: nothing to its right
            s.append(arr[index])                      # @c 13 @p 1 @say Push {arr[index]}
            for i in range(index - 1, -1, -1):        # @c 15 @p 2
                current = arr[i]                      # @c 16 @p 2 @say Find the next greater for {current}
                while s and current >= s[-1]:         # @c 17 @p 3 @if s and current >= s[-1] => {s[-1]} is not greater than {current}: pop it | Stop popping
                    s.pop()                           # @c 18 @p 4
                if not s:                             # @c 21 @p 5
                    ans[i] = -1                       # @c 22 @p 5 @say ans[{i}] = -1
                else:
                    ans[i] = s[-1]                    # @c 25 @p 5 @say ans[{i}] = {ans[i]}
                s.append(current)                     # @c 27 @p 6 @say Push {current}
            for j in range(len(ans)):                 # @c 30 @p 7
                out.append(ans[j])                    # @c 31 @p 7


        def execute(params):
            arr = list(params['arr'])
            ans = [0] * len(arr)                      # @c 40
            next_greater(arr, ans)                    # @c 42
            return out                                # @c 44
    ''',
)

STOCK_SPAN = entry(
    id='stock-span',
    name='Stock Span',
    category=CAT,
    source='Stack/stock_span.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'stock': [100, 80, 60, 70, 60, 85, 100]},
    bench=lambda n: {'stock': [(i * 53) % 97 for i in range(n)]},
    view={'type': 'containers', 'items': [
        {'expr': 'stock', 'kind': 'list', 'label': 'stock', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'stack (indices)'},
        {'expr': 'span', 'kind': 'list', 'label': 'span'},
    ], 'extras': _OUT},
    desc=[
        'The span of day i is how many days in a row, ending today, the price was at most today\'s.',
        'The stack keeps indices of earlier days with higher prices, nearest on top.',
        'Pop every day whose price is not above today\'s.',
        'If none is left the span reaches back to day 0 (i + 1 days); otherwise it is i - (that day\'s index).',
        'Push today\'s index. Each index is pushed and popped once: O(n).',
    ],
    pseudo='''
        push(0); span[0] <- 1
        for i from 1 to n-1
            while stack not empty and stock[i] >= stock[top]
                pop
            span[i] <- i + 1 if stack empty, else i - top
            push(i)
        print span
    ''',
    python='''
        out = []


        def stock_span(stock, span):
            s = []                                    # @c 6 @p 1
            s.append(0)                               # @c 7 @p 1
            span[0] = 1                               # @c 8 @p 1 @say span[0] = 1
            for i in range(1, len(stock)):            # @c 10 @p 2
                curr_ele = stock[i]                   # @c 13 @p 2 @say Day {i}: price {curr_ele}
                while s and curr_ele >= stock[s[-1]]: # @c 15 @p 3 @if s and curr_ele >= stock[s[-1]] => Day {s[-1]} ({stock[s[-1]]}) is not higher: pop it | Stop popping
                    s.pop()                           # @c 17 @p 4
                if not s:                             # @c 20 @p 5
                    span[i] = i + 1                   # @c 22 @p 5 @say No higher day before: span[{i}] = {span[i]}
                else:
                    pre_high = s[-1]                  # @c 27 @p 5 @say The last higher day is {pre_high}
                    span[i] = i - pre_high            # @c 28 @p 5 @say span[{i}] = {i} - {pre_high} = {span[i]}
                s.append(i)                           # @c 31 @p 6
            for i in range(len(span)):                # @c 39 @p 7
                out.append(span[i])                   # @c 41 @p 7


        def execute(params):
            stock = list(params['stock'])
            span = [0] * len(stock)                   # @c 50
            stock_span(stock, span)                   # @c 52
            return out                                # @c 54
    ''',
)

REVERSE_STRING = entry(
    id='reverse-string-stack',
    name='Reverse a String with a Stack',
    category=CAT,
    source='Stack/string_reverse.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'str': 'abcdef'},
    bench=lambda n: {'str': ''.join(chr(97 + i % 26) for i in range(n))},
    view={'type': 'containers', 'items': [
        {'expr': 'text', 'kind': 'list', 'label': 'str', 'at': 'i'},
        {'expr': 's', 'kind': 'stack', 'label': 'stack'},
        {'expr': 'ans', 'kind': 'text', 'label': 'ans'},
    ]},
    desc=[
        'Push every character of the string.',
        'Pop them one by one into the answer: the last character pushed comes out first.',
        'The answer is the string reversed. O(n) time and O(n) extra space.',
    ],
    pseudo='''
        for each character c: push c
        while the stack is not empty
            ans <- ans + top
            pop
        return ans
    ''',
    python='''
        def reverse_string(text):
            ans = ''                                  # @c 10
            s = []                                    # @c 11
            for i in range(len(text)):                # @c 13 @p 1
                s.append(text[i])                     # @c 14 @p 1 @say Push '{text[i]}'
            while s:                                  # @c 17 @p 2
                ch = s[-1]                            # @c 18 @p 3 @say The top is '{ch}'
                ans += ch                             # @c 19 @p 3 @say ans = "{ans}"
                s.pop()                               # @c 20 @p 4
            return ans                                # @c 23 @p 5


        def execute(params):
            text = params['str']
            result = reverse_string(text)             # @c 30 @say Reversed: {result}
            return result                             # @c 32
    ''',
)

_RECURSIVE_STACK_PY = '''
        def push_back(s, value):
            if not s:                                 # @c "if(s.empty()){"#1 @p 2 @if not s => The stack is empty: {value} goes to the bottom | Hold {s[-1]} and go deeper
                s.append(value)                       # @c "s.push(value);" @p 3 @say Push {value} at the bottom
                return                                # @c "return;"#1 @p 3
            temp = s[-1]                              # @c "int temp = s.top();"#1 @p 4
            s.pop()                                   # @c "s.pop();"#1 @p 4 @say Lift {temp} off
            push_back(s, value)                       # @c "push_back(s,value);" @p 5
            s.append(temp)                            # @c "s.push(temp);"#1 @p 6 @say Put {temp} back on top
'''

INSERT_AT_BOTTOM = entry(
    id='insert-at-bottom',
    name='Insert at the Bottom of a Stack',
    category=CAT,
    source='Stack/push_bottom.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'stack': [3, 2, 1], 'value': 4},
    bench=lambda n: {'stack': _nums(n), 'value': 0},
    view={'type': 'containers', 'items': [{'expr': '^s', 'kind': 'stack', 'label': 'stack'}],
          'extras': [{'expr': 'temp', 'label': 'held in this call', 'kind': 'value'}, {'expr': 'out', 'label': 'printed'}]},
    desc=[
        'To reach the bottom, lift the top value and hold it in this call.',
        'Recurse until the stack is empty, then push the new value: it is now at the bottom.',
        'As the calls return, each puts its held value back on top, in the original order.',
        'The call stack does the holding, so it takes O(n) time and O(n) recursion.',
    ],
    pseudo='''
        push_back(s, value)
            if s is empty
                push value; return
            temp <- top; pop
            push_back(s, value)
            push temp
    ''',
    python='''
        out = []

    ''' + _RECURSIVE_STACK_PY + '''

        def execute(params):
            s = list(params['stack'])
            value = params['value']
            push_back(s, value)                       # @c 32
            while s:                                  # @c 34
                out.append(s[-1])                     # @c 35
                s.pop()                               # @c 36
            return out                                # @c 39
    ''',
)

REVERSE_STACK = entry(
    id='reverse-stack',
    name='Reverse a Stack with Recursion',
    category=CAT,
    source='Stack/reverse_stack.cpp',
    complexity=('O(n²)', 'O(n²)', 'O(n²)', 'O(n)'),
    default_input={'stack': [3, 2, 1]},
    bench=lambda n: {'stack': _nums(n)},
    view={'type': 'containers', 'items': [{'expr': '^s', 'kind': 'stack', 'label': 'stack'}],
          'extras': [{'expr': 'temp', 'label': 'held in this call', 'kind': 'value'}, {'expr': 'out', 'label': 'printed'}]},
    desc=[
        'reverse_stack lifts the top value, reverses the rest recursively, then puts the value at the bottom.',
        'Putting a value at the bottom is itself recursive (push_back lifts everything off and puts it back).',
        'So the old top ends at the bottom, the next one just above it, and so on.',
        'Each of the n values is pushed to the bottom in O(n): O(n²) in total, with no second stack.',
    ],
    pseudo='''
        push_back(s, value)  (insert at the bottom)
            if s is empty
                push value; return
            temp <- top; pop
            push_back(s, value)
            push temp
        reverse_stack(s)
            if s is empty: return
            temp <- top; pop
            reverse_stack(s)
            push_back(s, temp)
    ''',
    python='''
        out = []

    ''' + _RECURSIVE_STACK_PY + '''

        def reverse_stack(s):
            if not s:                                 # @c "if(s.empty()){"#2 @p 8 @if not s => The stack is empty: start putting values back | Lift {s[-1]} off
                return                                # @c "return;"#2 @p 8
            temp = s[-1]                              # @c "int temp = s.top();"#2 @p 9
            s.pop()                                   # @c "s.pop();"#2 @p 9 @say Hold {temp}
            reverse_stack(s)                          # @c "reverse_stack(s);"#1 @p 10
            push_back(s, temp)                        # @c "push_back(s,temp);" @p 11 @say {temp} is now at the bottom


        def execute(params):
            s = list(params['stack'])
            reverse_stack(s)                          # @c 42
            while s:                                  # @c 45
                out.append(s[-1])                     # @c 46
                s.pop()                               # @c 47
            return out                                # @c 51
    ''',
)

BACKSPACE_COMPARE = entry(
    id='backspace-string-compare',
    name='Backspace String Compare',
    category=CAT,
    source='Stack/backspace_string_compare.cpp',
    complexity=('O(n + m)', 'O(n + m)', 'O(n + m)', 'O(n + m)'),
    default_input={'s': 'ab#c', 't': 'ad#c'},
    bench=lambda n: {'s': 'ab#' * n, 't': 'ac#' * n},
    view={'type': 'containers', 'items': [
        {'expr': 's', 'kind': 'list', 'label': 's'},
        {'expr': 'ss', 'kind': 'stack', 'label': 'typed s'},
        {'expr': 't', 'kind': 'list', 'label': 't'},
        {'expr': 'tt', 'kind': 'stack', 'label': 'typed t'},
    ], 'extras': _OUT},
    desc=[
        '# is a backspace. Type each string into its own stack.',
        'A letter is pushed; a # pops the last letter, if there is one.',
        'The two strings are equal after backspaces when the two stacks are equal.',
    ],
    pseudo='''
        for each character c of s
            if c is a letter: push c onto ss
            else if c = '#' and ss is not empty: pop ss
        do the same for t into tt
        return ss = tt
    ''',
    python='''
        out = []


        def cmp(s, t):
            ss = []                                   # @c 11 @p 1
            tt = []                                   # @c 12 @p 4
            for i in range(len(s)):                   # @c 14 @p 1
                if s[i].isalpha():                    # @c 15 @p 2 @if s[i].isalpha() => Type '{s[i]}' | '{s[i]}' is a backspace
                    ss.append(s[i])                   # @c 16 @p 2
                elif s[i] == '#':                     # @c 18 @p 3
                    if ss:                            # @c 19 @p 3
                        ss.pop()                      # @c 20 @p 3 @say Erase the last letter
            for i in range(len(t)):                   # @c 25 @p 4
                if t[i].isalpha():                    # @c 26 @p 4 @if t[i].isalpha() => Type '{t[i]}' | '{t[i]}' is a backspace
                    tt.append(t[i])                   # @c 27 @p 4
                elif t[i] == '#':                     # @c 29 @p 4
                    if tt:                            # @c 30 @p 4
                        tt.pop()                      # @c 31 @p 4 @say Erase the last letter
            return ss == tt                           # @c 36 @p 5 @if ss == tt => Both type "{''.join(ss)}": equal | "{''.join(ss)}" and "{''.join(tt)}" differ


        def execute(params):
            s = params['s']
            t = params['t']
            out.append(int(cmp(s, t)))                # @c 47 @say cmp = {out[-1]}
            return out                                # @c 49
    ''',
)

TOWER_OF_HANOI = entry(
    id='tower-of-hanoi',
    name='Tower of Hanoi',
    category=CAT,
    source='Stack/tower_of_hanoi.cpp',
    complexity=('O(2ⁿ)', 'O(2ⁿ)', 'O(2ⁿ)', 'O(n)'),
    default_input={'n': 4},
    bench=lambda n: {'n': max(1, n)},
    bench_sizes=[2, 3, 4, 5],
    view={'type': 'containers', 'items': [
        {'expr': "pegs['A']", 'kind': 'stack', 'label': 'A'},
        {'expr': "pegs['B']", 'kind': 'stack', 'label': 'B'},
        {'expr': "pegs['C']", 'kind': 'stack', 'label': 'C'},
    ], 'extras': [{'expr': 'out', 'label': 'moves'}]},
    desc=[
        'Move n disks from source to destination, never putting a bigger disk on a smaller one.',
        'First move the top n - 1 disks out of the way onto the helper peg (recursively).',
        'Move disk n to the destination.',
        'Then move the n - 1 disks from the helper onto it (recursively).',
        'That is 2ⁿ - 1 moves. The pegs are drawn from the printed moves.',
    ],
    pseudo='''
        hanoi(n, source, helper, destination)
            if n = 1
                move disk 1 from source to destination; return
            hanoi(n - 1, source, destination, helper)
            move disk n from source to destination
            hanoi(n - 1, helper, source, destination)
    ''',
    python='''
        out = []
        pegs = {'A': [], 'B': [], 'C': []}


        def tower_of_hanoi(n, source, helper, destination):
            if n == 1:                                # @c 9 @p 2 @if n == 1 => One disk: move it straight | Move {n - 1} disks out of the way first
                out.append(f'{n} Transfered to {source} to {destination}'); pegs[destination].append(pegs[source].pop())   # @c 10 @p 3 @say Move disk 1 from {source} to {destination}
                return                                # @c 11 @p 3
            tower_of_hanoi(n - 1, source, destination, helper)   # @c 13 @p 4
            out.append(f'{n} Transfered to {source} to {destination}'); pegs[destination].append(pegs[source].pop())   # @c 14 @p 5 @say Move disk {n} from {source} to {destination}
            tower_of_hanoi(n - 1, helper, source, destination)   # @c 15 @p 6


        def execute(params):
            n = params['n']
            pegs['A'] = list(range(n, 0, -1))         # @c 20 @say {n} disks start on peg A
            tower_of_hanoi(n, 'A', 'B', 'C')          # @c 20
            return out                                # @c 22
    ''',
)

TWO_STACK_CHECK = entry(
    id='two-stack-check',
    name='Check Two Stacks Are the Same',
    category=CAT,
    source='Stack/two_stack_check.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'s': [10, 20, 30, 40, 50], 'ss': [10, 20, 30, 40, 50]},
    bench=lambda n: {'s': _nums(n), 'ss': _nums(n)},
    view={'type': 'containers', 'items': [
        {'expr': ['s.vec'], 'kind': 'stack', 'label': 's'},
        {'expr': ['ss.vec'], 'kind': 'stack', 'label': 'ss'},
    ], 'extras': _OUT},
    desc=[
        'Each stack is a class wrapping a vector (no STL stack).',
        'Different sizes: not the same.',
        'Otherwise compare the tops and pop both, until a pair differs (not the same) or the stacks are empty (the same).',
    ],
    pseudo='''
        if size(s) != size(ss): print NO
        else
            while s is not empty
                if top(s) != top(ss): print NO; return
                pop s; pop ss
            print YES
    ''',
    python='''
        out = []


        class Stack:
            def __init__(self):
                self.vec = []

            def push(self, val):
                self.vec.append(val)                  # @c 46

            def pop(self):
                self.vec.pop()                        # @c 49

            def top(self):
                return self.vec[-1]                   # @c 52

            def empty(self):
                return len(self.vec) == 0             # @c 55

            def size(self):
                return len(self.vec)                  # @c 58


        def check(s, ss):
            length1 = s.size()                        # @c 63 @p 1
            length2 = ss.size()                       # @c 64 @p 1
            if length1 != length2:                    # @c 66 @p 1 @if length1 != length2 => Sizes {length1} and {length2} differ | Both hold {length1} values
                out.append('NO')                      # @c 67 @p 1
            else:
                while not s.empty():                  # @c 70 @p 3
                    if s.top() != ss.top():           # @c 71 @p 4 @if s.top() != ss.top() => {s.top()} and {ss.top()} differ | Both tops are {s.top()}
                        out.append('NO')              # @c 72 @p 4
                        return                        # @c 73 @p 4
                    s.pop()                           # @c 75 @p 5
                    ss.pop()                          # @c 76 @p 5
                out.append('YES')                     # @c 78 @p 6


        def _fill(values):
            st = Stack()
            for v in values:
                st.push(v)
            return st


        def execute(params):
            s = _fill(params['s'])
            ss = _fill(params['ss'])
            check(s, ss)                              # @c 105
            return out                                # @c 108
    ''',
)

STACK_COPY = entry(
    id='stack-copy',
    name='Copy a Stack in Insertion Order',
    category=CAT,
    source='Stack/stack_copy.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [10, 20, 30, 40, 50]},
    bench=lambda n: {'values': _nums(n)},
    view={'type': 'containers', 'items': [
        {'expr': 's', 'kind': 'stack', 'label': 's'},
        {'expr': 'ss', 'kind': 'stack', 'label': 'ss'},
    ], 'extras': _OUT},
    desc=[
        'Push the input values onto s: the last one is on top.',
        'Move every value from s to ss by popping: the order flips, so the first value is now on top of ss.',
        'Popping ss prints the values in the order they were inserted.',
    ],
    pseudo='''
        push the n values onto s
        while s is not empty
            push top(s) onto ss; pop s
        while ss is not empty
            print top(ss); pop ss
    ''',
    python='''
        out = []


        def execute(params):
            values = params['values']
            s = []                                    # @c 24 @p 1
            for x in values:                          # @c 27 @p 1
                s.append(x)                           # @c 30 @p 1 @say Push {x} onto s
            ss = []                                   # @c 33 @p 2
            while s:                                  # @c 35 @p 2
                ss.append(s[-1])                      # @c 36 @p 3 @say Move {ss[-1]} from s to ss
                s.pop()                               # @c 37 @p 3
            while ss:                                 # @c 40 @p 4
                out.append(ss[-1])                    # @c 41 @p 5 @say Print {ss[-1]}
                ss.pop()                              # @c 42 @p 5
            return out                                # @c 46
    ''',
)

STACK_QUEUE_COMPARE = entry(
    id='stack-queue-compare',
    name='Compare a Stack and a Queue',
    category=CAT,
    source='Stack/stack_queue.cpp',
    complexity=('O(1)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'stack': [10, 20, 30, 40, 50], 'queue': [50, 40, 30, 20, 10]},
    bench=lambda n: {'stack': _nums(n), 'queue': _nums(n)[::-1]},
    view={'type': 'containers', 'items': [
        {'expr': 's', 'kind': 'stack', 'label': 'stack'},
        {'expr': 'q', 'kind': 'queue', 'label': 'queue'},
    ], 'extras': _OUT},
    desc=[
        'Removing from a stack takes the newest value first; removing from a queue takes the oldest first.',
        'Different sizes: not the same.',
        'Otherwise compare the stack\'s top with the queue\'s front and remove both, until a pair differs or both are empty.',
        'So they match when the queue holds the stack\'s values in reverse insertion order.',
    ],
    pseudo='''
        push the values onto the stack and the queue
        if the sizes differ: print NO
        else
            while the stack is not empty
                if top != front: print NO; stop
                pop the stack; pop the queue
            print YES
    ''',
    python='''
        from collections import deque

        out = []


        def execute(params):
            values, queued = params['stack'], params['queue']
            s = []                                    # @c 45 @p 1
            n = len(values)                           # @c 47 @p 1
            for x in values:                          # @c 48 @p 1
                s.append(x)                           # @c 51 @p 1
            q = deque()                               # @c 54 @p 1
            m = len(queued)                           # @c 56 @p 1
            for x in queued:                          # @c 57 @p 1
                q.append(x)                           # @c 60 @p 1
            if n != m:                                # @c 63 @p 2 @if n != m => Sizes {n} and {m} differ | Both hold {n} values
                out.append('NO')                      # @c 64 @p 2
            else:
                while s:                              # @c 67 @p 4
                    if s[-1] != q[0]:                 # @c 68 @p 5 @if s[-1] != q[0] => top {s[-1]} != front {q[0]} | top and front are both {s[-1]}
                        out.append('NO')              # @c 69 @p 5
                        return out                    # @c 70 @p 5
                    s.pop()                           # @c 72 @p 6
                    q.popleft()                       # @c 73 @p 6
                out.append('YES')                     # @c 75 @p 7
            return out                                # @c 78
    ''',
)

REVERSE_QUEUE_STACK = entry(
    id='reverse-queue-with-stack',
    name='Reverse a Queue with a Stack',
    category=CAT,
    source='Stack/another_stack_queue.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': [10, 20, 30, 40, 50]},
    bench=lambda n: {'values': _nums(n)},
    view={'type': 'containers', 'items': [
        {'expr': 'q', 'kind': 'queue', 'label': 'queue'},
        {'expr': 's', 'kind': 'stack', 'label': 'stack'},
    ], 'extras': _OUT},
    desc=[
        'Empty the queue into a stack: front first, so the last value ends on top.',
        'Empty the stack back into the queue: now the values are queued in reverse.',
        'Print the queue from the front.',
    ],
    pseudo='''
        while q is not empty: push front(q); pop q
        while s is not empty: push top(s) onto q; pop s
        while q is not empty: print front(q); pop q
    ''',
    python='''
        from collections import deque

        out = []


        def execute(params):
            values = params['values']
            q = deque()                               # @c 26
            for x in values:                          # @c 29
                q.append(x)                           # @c 32
            s = []                                    # @c 35 @p 1
            while q:                                  # @c 36 @p 1
                s.append(q[0])                        # @c 37 @p 1 @say Move {s[-1]} from the queue to the stack
                q.popleft()                           # @c 38 @p 1
            while s:                                  # @c 41 @p 2
                q.append(s[-1])                       # @c 42 @p 2 @say Move {q[-1]} back into the queue
                s.pop()                               # @c 43 @p 2
            while q:                                  # @c 46 @p 3
                out.append(q[0])                      # @c 47 @p 3 @say Print {q[0]}
                q.popleft()                           # @c 48 @p 3
            return out                                # @c 52
    ''',
)

ENTRIES = [STACK_ARRAY, STACK_LINKED_LIST, VALID_PARENTHESES, INFIX_TO_POSTFIX, POLISH_NOTATION, EVALUATE_POSTFIX,
           NEXT_GREATER, STOCK_SPAN, REVERSE_STRING, INSERT_AT_BOTTOM, REVERSE_STACK, BACKSPACE_COMPARE, TOWER_OF_HANOI,
           TWO_STACK_CHECK, STACK_COPY, STACK_QUEUE_COMPARE, REVERSE_QUEUE_STACK]
