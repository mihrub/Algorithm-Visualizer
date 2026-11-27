"""Trees: Binary Trees/, Binary Search Trees/ and the AVL tree (requested;
the repository has no AVL file, so its C++ is written here in the
repository's own style and says so)."""
import random

from . import entry

CAT = 'Trees'


def _level_order(values):
    """Level-order list with -1 for an empty child, the input format the
    repository's inputTree() reads."""
    if not values:
        return [-1]
    root = {'v': values[0], 'l': None, 'r': None}

    def put(node, v):
        side = 'l' if v < node['v'] else 'r'
        if node[side] is None:
            node[side] = {'v': v, 'l': None, 'r': None}
        else:
            put(node[side], v)
    for v in values[1:]:
        put(root, v)
    out, queue = [root['v']], [root]
    while queue:
        n = queue.pop(0)
        for side in ('l', 'r'):
            c = n[side]
            out.append(c['v'] if c else -1)
            if c:
                queue.append(c)
    return out


def _bst_bench(n):
    rnd = random.Random(n)
    vals = rnd.sample(range(1, 10 * n), n)
    return {'tree': _level_order(vals), 'value': rnd.randrange(1, 10 * n)}


def _avl_bench(n):
    return {'values': list(range(1, n + 1))}


def _avl_delete_bench(n):
    return {'values': list(range(1, n + 1)), 'delete': list(range(1, n + 1, 3))}


# The tree view: the whole tree hangs off execute()'s root ("^root"); the
# recursion's own subtree root is the live pointer.
def _tree_view(*pointers, live=None, height=None, extras=None):
    v = {'type': 'binary_tree', 'root': ['^root'], 'val': 'data', 'pointers': list(pointers)}
    if live:
        v['live'] = live
    if height:
        v['height'] = height
    if extras:
        v['extras'] = extras
    return v


_INPUT_TREE_PY = '''
        def _input_tree(values):
            """inputTree(): level-order values, -1 for an empty child."""
            it = iter(values)
            x = next(it)
            root = None if x == -1 else Node(x)
            q = [root] if root else []
            while q:
                front = q.pop(0)
                a, b = next(it, -1), next(it, -1)
                front.left = None if a == -1 else Node(a)
                front.right = None if b == -1 else Node(b)
                if front.left is not None:
                    q.append(front.left)
                if front.right is not None:
                    q.append(front.right)
            return root
'''

BST_INSERT = entry(
    id='bst-insert',
    name='BST Insertion',
    category=CAT,
    source='Binary Search Trees/bst_insert.cpp',
    complexity=('O(log n)', 'O(log n)', 'O(n)', 'O(h)'),
    default_input={'tree': [18, 7, 21, -1, 12, 20, 26, 9, 15, -1, -1, -1, -1, -1, -1, -1, -1], 'value': 13},
    bench=_bst_bench,
    view=_tree_view(['root', 'root'], live='root', extras=[{'expr': 'value', 'label': 'inserting', 'kind': 'value'}]),
    desc=[
        'Start at the root of the binary search tree.',
        'If the value is smaller than the node, go left; otherwise go right.',
        'When the side you need is empty, create the new node there.',
        'Every step goes one level down, so the work is the height of the tree.',
        'An empty tree just gets the value as its root.',
    ],
    pseudo='''
        insert(root, value)
            if root = null
                root <- new node(value); return
            if value < root.data
                if root.left = null
                    root.left <- new node(value)
                else
                    insert(root.left, value)
            else
                if root.right = null
                    root.right <- new node(value)
                else
                    insert(root.right, value)
    ''',
    python='''
        class Node:
            def __init__(self, data):
                self.data = data
                self.left = None
                self.right = None
    ''' + _INPUT_TREE_PY + '''

        def insert(root, value):
            if root is None:                      # @c 83 @p 2 @if root is None => The tree is empty | At node {root}
                root = Node(value)                # @c 84 @p 3 @say Create the root {value}
                return root                       # @c "return;"#2 @p 3
            if root.data > value:                 # @c 86 @p 4 @if root.data > value => {value} < {root}, so go left | {value} >= {root}, so go right
                if root.left is None:             # @c 87 @p 5 @if root.left is None => The left side of {root} is empty | {root} already has a left child, {root.left}
                    root.left = Node(value)       # @c 88 @p 6 @say Attach {value} as the left child of {root}
                else:
                    insert(root.left, value)      # @c 91 @p 8 @say Go down to {root.left}
            else:
                if root.right is None:            # @c 95 @p 10 @if root.right is None => The right side of {root} is empty | {root} already has a right child, {root.right}
                    root.right = Node(value)      # @c 96 @p 11 @say Attach {value} as the right child of {root}
                else:
                    insert(root.right, value)     # @c 99 @p 13 @say Go down to {root.right}
            return root                           # @c 102 @say Back up from {root}


        def execute(params):
            root = _input_tree(params['tree'])
            value = params['value']
            root = insert(root, value)            # @c 112
            return root                           # @c 116
    ''',
)


AVL_CPP = r'''
#include<iostream>
#include<algorithm>
using namespace std;

class Node{
public:
    int data;
    Node* left;
    Node* right;
    int height;
    Node(int data){
        this->data = data;
        this->left = NULL;
        this->right = NULL;
        this->height = 1;
    }
};

int height(Node* node){
    if(node == NULL){
        return 0;
    }
    return node->height;
}

int getBalance(Node* node){
    if(node == NULL){
        return 0;
    }
    return height(node->left) - height(node->right);
}

Node* rightRotate(Node* y){
    Node* x = y->left;
    Node* T2 = x->right;
    x->right = y;
    y->left = T2;
    y->height = 1 + max(height(y->left), height(y->right));
    x->height = 1 + max(height(x->left), height(x->right));
    return x;
}

Node* leftRotate(Node* x){
    Node* y = x->right;
    Node* T2 = y->left;
    y->left = x;
    x->right = T2;
    x->height = 1 + max(height(x->left), height(x->right));
    y->height = 1 + max(height(y->left), height(y->right));
    return y;
}

Node* insert(Node* node, int key){
    if(node == NULL){
        return new Node(key);
    }
    if(key < node->data){
        node->left = insert(node->left, key);
    }
    else if(key > node->data){
        node->right = insert(node->right, key);
    }
    else{
        return node;
    }

    node->height = 1 + max(height(node->left), height(node->right));
    int balance = getBalance(node);

    if(balance > 1 && key < node->left->data){
        return rightRotate(node);
    }
    if(balance < -1 && key > node->right->data){
        return leftRotate(node);
    }
    if(balance > 1 && key > node->left->data){
        node->left = leftRotate(node->left);
        return rightRotate(node);
    }
    if(balance < -1 && key < node->right->data){
        node->right = rightRotate(node->right);
        return leftRotate(node);
    }
    return node;
}

Node* minValueNode(Node* node){
    Node* current = node;
    while(current->left != NULL){
        current = current->left;
    }
    return current;
}

Node* deleteNode(Node* root, int key){
    if(root == NULL){
        return root;
    }
    if(key < root->data){
        root->left = deleteNode(root->left, key);
    }
    else if(key > root->data){
        root->right = deleteNode(root->right, key);
    }
    else{
        if(root->left == NULL || root->right == NULL){
            Node* temp = root->left ? root->left : root->right;
            delete root;
            return temp;
        }
        Node* temp = minValueNode(root->right);
        root->data = temp->data;
        root->right = deleteNode(root->right, temp->data);
    }

    root->height = 1 + max(height(root->left), height(root->right));
    int balance = getBalance(root);

    if(balance > 1 && getBalance(root->left) >= 0){
        return rightRotate(root);
    }
    if(balance > 1 && getBalance(root->left) < 0){
        root->left = leftRotate(root->left);
        return rightRotate(root);
    }
    if(balance < -1 && getBalance(root->right) <= 0){
        return leftRotate(root);
    }
    if(balance < -1 && getBalance(root->right) > 0){
        root->right = rightRotate(root->right);
        return leftRotate(root);
    }
    return root;
}

void preOrder(Node* root){
    if(root == NULL){
        return;
    }
    cout << root->data << " ";
    preOrder(root->left);
    preOrder(root->right);
}

int main(){
    int n;
    cin >> n;
    Node* root = NULL;
    for(int i = 0; i < n; i++){
        int x;
        cin >> x;
        root = insert(root, x);
    }
    preOrder(root);
    cout << endl;

    int q;
    cin >> q;
    for(int i = 0; i < q; i++){
        int x;
        cin >> x;
        root = deleteNode(root, x);
    }
    preOrder(root);
    cout << endl;
    return 0;
}
'''

AVL_NOTE = ('// Written for AlgoBench: the repository has no AVL tree file, so this follows\n'
            '// the style of Binary Search Trees/bst_insert.cpp (class Node, NULL checks).')

# Shared Python for both AVL entries (insert, rotations, heights).
_AVL_CORE_PY = '''
        class Node:
            def __init__(self, data):
                self.data = data
                self.left = None
                self.right = None
                self.height = 1


        def height(node):
            if node is None:                      # @c "if(node == NULL){"#1
                return 0                          # @c "return 0;"#1
            return node.height                    # @c "return node->height;"


        def get_balance(node):
            if node is None:                      # @c "if(node == NULL){"#2
                return 0                          # @c "return 0;"#2
            return height(node.left) - height(node.right)   # @c "return height(node->left) - height(node->right);"


        def right_rotate(y):
            x = y.left                            # @c "Node* x = y->left;" @say Rotate right at {y}: its left child {x} moves up
            T2 = x.right                          # @c "Node* T2 = x->right;" @say T2 = {T2}, the subtree that changes sides
            x.right = y                           # @c "x->right = y;" @say {y} becomes the right child of {x}
            y.left = T2                           # @c "y->left = T2;" @say T2 ({T2}) becomes the left child of {y}
            y.height = 1 + max(height(y.left), height(y.right))   # @c "y->height = 1 + max(height(y->left), height(y->right));"#1 @say Height of {y} is now {y.height}
            x.height = 1 + max(height(x.left), height(x.right))   # @c "x->height = 1 + max(height(x->left), height(x->right));"#1 @say Height of {x} is now {x.height}
            return x                              # @c "return x;" @say {x} is the root of this subtree now


        def left_rotate(x):
            y = x.right                           # @c "Node* y = x->right;" @say Rotate left at {x}: its right child {y} moves up
            T2 = y.left                           # @c "Node* T2 = y->left;" @say T2 = {T2}, the subtree that changes sides
            y.left = x                            # @c "y->left = x;" @say {x} becomes the left child of {y}
            x.right = T2                          # @c "x->right = T2;" @say T2 ({T2}) becomes the right child of {x}
            x.height = 1 + max(height(x.left), height(x.right))   # @c "x->height = 1 + max(height(x->left), height(x->right));"#2 @say Height of {x} is now {x.height}
            y.height = 1 + max(height(y.left), height(y.right))   # @c "y->height = 1 + max(height(y->left), height(y->right));"#2 @say Height of {y} is now {y.height}
            return y                              # @c "return y;" @say {y} is the root of this subtree now


        def insert(node, key):
            if node is None:                      # @c "if(node == NULL){"#3 @p 2 @if node is None => Empty spot: {key} goes here | At {node}
                return Node(key)                  # @c "return new Node(key);" @p 3 @say Create the leaf {key}
            if key < node.data:                   # @c "if(key < node->data){" @p 4 @if key < node.data => {key} < {node}: go left | {key} is not less than {node}
                node.left = insert(node.left, key)    # @c "node->left = insert(node->left, key);" @p 5 @say Link the left subtree of {node} back
            elif key > node.data:                 # @c "else if(key > node->data){" @p 6 @if key > node.data => {key} > {node}: go right | {key} equals {node}
                node.right = insert(node.right, key)  # @c "node->right = insert(node->right, key);" @p 7 @say Link the right subtree of {node} back
            else:
                return node                       # @c "return node;"#1 @p 9 @say {key} is already in the tree: nothing to insert
            node.height = 1 + max(height(node.left), height(node.right))   # @c "node->height = 1 + max(height(node->left), height(node->right));" @p 10 @say Height of {node} is {node.height}
            balance = get_balance(node)           # @c "int balance = getBalance(node);" @p 11 @say Balance of {node} = h(left) - h(right) = {balance}
            if balance > 1 and key < node.left.data:     # @c "if(balance > 1 && key < node->left->data){" @p 12 @if balance > 1 and key < node.left.data => Left-Left case at {node}: one right rotation | Not the Left-Left case
                return right_rotate(node)                # @c "return rightRotate(node);"#1 @p 13
            if balance < -1 and key > node.right.data:   # @c "if(balance < -1 && key > node->right->data){" @p 14 @if balance < -1 and key > node.right.data => Right-Right case at {node}: one left rotation | Not the Right-Right case
                return left_rotate(node)                 # @c "return leftRotate(node);"#1 @p 15
            if balance > 1 and key > node.left.data:     # @c "if(balance > 1 && key > node->left->data){" @p 16 @if balance > 1 and key > node.left.data => Left-Right case at {node}: rotate {node.left} left, then {node} right | Not the Left-Right case
                node.left = left_rotate(node.left)       # @c "node->left = leftRotate(node->left);"#1 @p 17
                return right_rotate(node)                # @c "return rightRotate(node);"#2 @p 18
            if balance < -1 and key < node.right.data:   # @c "if(balance < -1 && key < node->right->data){" @p 19 @if balance < -1 and key < node.right.data => Right-Left case at {node}: rotate {node.right} right, then {node} left | {node} is balanced
                node.right = right_rotate(node.right)    # @c "node->right = rightRotate(node->right);"#1 @p 20
                return left_rotate(node)                 # @c "return leftRotate(node);"#2 @p 21
            return node                           # @c "return node;"#2 @p 22
'''

_AVL_INSERT_PSEUDO = '''
    insert(node, key)
        if node = null
            return new node(key)
        if key < node.data
            node.left <- insert(node.left, key)
        else if key > node.data
            node.right <- insert(node.right, key)
        else
            return node
        node.height <- 1 + max(height(left), height(right))
        balance <- height(left) - height(right)
        if balance > 1 and key < node.left.data
            return rightRotate(node)
        if balance < -1 and key > node.right.data
            return leftRotate(node)
        if balance > 1 and key > node.left.data
            node.left <- leftRotate(node.left)
            return rightRotate(node)
        if balance < -1 and key < node.right.data
            node.right <- rightRotate(node.right)
            return leftRotate(node)
        return node
'''

AVL_INSERT = entry(
    id='avl-insert',
    name='AVL Tree Insertion',
    category=CAT,
    cpp=AVL_CPP,
    cpp_note=AVL_NOTE,
    complexity=('O(log n)', 'O(log n)', 'O(log n)', 'O(log n)'),
    default_input={'values': [10, 20, 30, 40, 50, 25]},
    bench=_avl_bench,
    bench_sizes=[8, 16, 32, 64],
    view=_tree_view(['node', 'node'], 'x', 'y', 'T2', live='node', height='height',
                    extras=[{'expr': 'key', 'label': 'inserting', 'kind': 'value'}]),
    desc=[
        'Insert the key as in a binary search tree: go left if smaller, right if larger.',
        'On the way back up, update each node\'s height: 1 + the taller child.',
        'Balance = height(left) - height(right). An AVL tree keeps it between -1 and +1.',
        'Left-Left (balance > 1, key went left of the left child): rotate right.',
        'Right-Right (balance < -1, key went right of the right child): rotate left.',
        'Left-Right: rotate the left child left, then the node right. Right-Left: the mirror.',
        'A rotation restores the height, so at most one rebalance happens per insertion.',
    ],
    pseudo=_AVL_INSERT_PSEUDO,
    python=_AVL_CORE_PY + '''

        def execute(params):
            values = params['values']
            root = None                           # @c "Node* root = NULL;"
            for key in values:                    # @c "for(int i = 0; i < n; i++){"#1
                root = insert(root, key)          # @c "root = insert(root, x);" @say {key} is in; the root is {root}
            return root                           # @c "return 0;"#3
    ''',
)

AVL_DELETE = entry(
    id='avl-delete',
    name='AVL Tree Deletion',
    category=CAT,
    cpp=AVL_CPP,
    cpp_note=AVL_NOTE,
    complexity=('O(log n)', 'O(log n)', 'O(log n)', 'O(log n)'),
    default_input={'values': [9, 5, 10, 0, 6, 11, -1, 1, 2], 'delete': [10]},
    bench=_avl_delete_bench,
    bench_sizes=[8, 16, 32, 64],
    view=_tree_view(['root', 'root'], 'temp', 'current', 'x', 'y', 'T2', live='root', height='height',
                    extras=[{'expr': 'key', 'label': 'deleting', 'kind': 'value'}]),
    desc=[
        'The tree is built with AVL insertion first (that part is the other entry).',
        'Find the key as in a binary search tree.',
        'A node with at most one child is replaced by that child.',
        'A node with two children takes the smallest value of its right subtree, which is then deleted there.',
        'On the way back up, update heights and compute each balance.',
        'Balance > 1: rotate right (Left-Left) or left-then-right (Left-Right), judged by the left child\'s balance.',
        'Balance < -1: rotate left (Right-Right) or right-then-left (Right-Left). Unlike insertion, several rotations can be needed.',
    ],
    pseudo='''
        deleteNode(root, key)
            if root = null
                return root
            if key < root.data
                root.left <- deleteNode(root.left, key)
            else if key > root.data
                root.right <- deleteNode(root.right, key)
            else
                if root has at most one child
                    return that child (or null)
                temp <- smallest node in root.right
                root.data <- temp.data
                root.right <- deleteNode(root.right, temp.data)
            root.height <- 1 + max(height(left), height(right))
            balance <- height(left) - height(right)
            if balance > 1 and balance(root.left) >= 0
                return rightRotate(root)
            if balance > 1 and balance(root.left) < 0
                root.left <- leftRotate(root.left)
                return rightRotate(root)
            if balance < -1 and balance(root.right) <= 0
                return leftRotate(root)
            if balance < -1 and balance(root.right) > 0
                root.right <- rightRotate(root.right)
                return leftRotate(root)
            return root
    ''',
    python=_AVL_CORE_PY + '''

        def min_value_node(node):
            current = node                        # @c "Node* current = node;" @p 11 @say Look for the smallest value under {node}
            while current.left is not None:       # @c "while(current->left != NULL){" @p 11 @if current.left is not None => {current} has a left child: keep going left | {current} is the smallest
                current = current.left            # @c "current = current->left;" @p 11
            return current                        # @c "return current;" @p 11


        def delete_node(root, key):
            if root is None:                      # @c "if(root == NULL){"#1 @p 2 @if root is None => {key} is not in the tree | At {root}
                return root                       # @c "return root;"#1 @p 3
            if key < root.data:                   # @c "if(key < root->data){" @p 4 @if key < root.data => {key} < {root}: go left | {key} is not less than {root}
                root.left = delete_node(root.left, key)     # @c "root->left = deleteNode(root->left, key);" @p 5 @say Link the left subtree of {root} back
            elif key > root.data:                 # @c "else if(key > root->data){" @p 6 @if key > root.data => {key} > {root}: go right | Found {key}
                root.right = delete_node(root.right, key)   # @c "root->right = deleteNode(root->right, key);" @p 7 @say Link the right subtree of {root} back
            else:
                if root.left is None or root.right is None:   # @c "if(root->left == NULL || root->right == NULL){" @p 9 @if root.left is None or root.right is None => {root} has at most one child | {root} has two children
                    temp = root.left if root.left is not None else root.right   # @c "Node* temp = root->left ? root->left : root->right;" @p 10 @say Its replacement is {temp}
                    return temp                   # @c "return temp;" @p 10 @say {temp} takes the place of {root}
                temp = min_value_node(root.right)     # @c "Node* temp = minValueNode(root->right);" @p 11 @say The in-order successor is {temp}
                root.data = temp.data             # @c "root->data = temp->data;" @p 12 @say Copy {temp} into this node
                root.right = delete_node(root.right, temp.data)   # @c "root->right = deleteNode(root->right, temp->data);" @p 13 @say Delete the copied value from the right subtree
            root.height = 1 + max(height(root.left), height(root.right))   # @c "root->height = 1 + max(height(root->left), height(root->right));" @p 14 @say Height of {root} is {root.height}
            balance = get_balance(root)           # @c "int balance = getBalance(root);" @p 15 @say Balance of {root} = {balance}
            if balance > 1 and get_balance(root.left) >= 0:      # @c "if(balance > 1 && getBalance(root->left) >= 0){" @p 16 @if balance > 1 and get_balance(root.left) >= 0 => Left-Left case at {root}: rotate right | Not Left-Left
                return right_rotate(root)                       # @c "return rightRotate(root);"#1 @p 17
            if balance > 1 and get_balance(root.left) < 0:       # @c "if(balance > 1 && getBalance(root->left) < 0){" @p 18 @if balance > 1 and get_balance(root.left) < 0 => Left-Right case at {root} | Not Left-Right
                root.left = left_rotate(root.left)              # @c "root->left = leftRotate(root->left);" @p 19
                return right_rotate(root)                       # @c "return rightRotate(root);"#2 @p 20
            if balance < -1 and get_balance(root.right) <= 0:    # @c "if(balance < -1 && getBalance(root->right) <= 0){" @p 21 @if balance < -1 and get_balance(root.right) <= 0 => Right-Right case at {root}: rotate left | Not Right-Right
                return left_rotate(root)                        # @c "return leftRotate(root);"#1 @p 22
            if balance < -1 and get_balance(root.right) > 0:     # @c "if(balance < -1 && getBalance(root->right) > 0){" @p 23 @if balance < -1 and get_balance(root.right) > 0 => Right-Left case at {root} | {root} is balanced
                root.right = right_rotate(root.right)           # @c "root->right = rightRotate(root->right);" @p 24
                return left_rotate(root)                        # @c "return leftRotate(root);"#2 @p 25
            return root                           # @c "return root;"#2 @p 26


        def _build(values):
            root = None
            for v in values:
                root = insert(root, v)
            return root


        def execute(params):
            root = _build(params['values'])
            for key in params['delete']:          # @c "for(int i = 0; i < q; i++){"
                root = delete_node(root, key)     # @c "root = deleteNode(root, x);" @say {key} is gone; the root is {root}
            return root                           # @c "return 0;"#3
    ''',
)

# ─── Binary trees (Binary Trees/) and the other BST programs ─────────────────

_NODE_PY = '''
        class Node:
            def __init__(self, data):
                self.data = data
                self.left = None
                self.right = None
'''

# The trees the repository's mains build or show in comments.
SAMPLE_TREE = [10, 20, 30, 40, -1, 50, 60, -1, -1, -1, -1, -1, -1]
ALL_TREE = [10, 20, 30, 40, 50, 60, 70, 80, -1, -1, -1, 90, -1, -1, -1, -1, 100, -1, 110, -1, -1, -1, -1]
BST_TREE = [18, 7, 21, -1, 12, 20, 26, 9, 15, -1, -1, -1, -1, -1, -1, -1, -1]


def _tree_bench(n):
    return {'tree': _level_order(random.Random(n).sample(range(1, 10 * n), n))}


def _tv(*pointers, live='root', extras=None):
    return _tree_view(*[p if isinstance(p, list) else [p, p] for p in pointers], live=live, extras=extras)


_Q = {'expr': 'q', 'label': 'queue'}
_PRINTED = {'expr': 'out', 'label': 'printed'}


def _tree_entry(*, id, name, source, fn_py, execute_py, desc, pseudo, complexity=('O(n)', 'O(n)', 'O(n)', 'O(h)'),
                tree=None, extra_input=None, view=None, bench=_tree_bench):
    default = {'tree': tree or ALL_TREE}
    default.update(extra_input or {})
    return entry(
        id=id, name=name, category=CAT, source=source, complexity=complexity, default_input=default,
        bench=(lambda n: {**bench(n), **(extra_input or {})}), view=view or _tv('root', extras=[_PRINTED]),
        desc=desc, pseudo=pseudo,
        python=_NODE_PY + _INPUT_TREE_PY + '''

        out = []

    ''' + fn_py + execute_py,
    )


BINARY_TREE_BUILD = entry(
    id='binary-tree-build',
    name='Build a Binary Tree (Level-Order Input)',
    category=CAT,
    source='Binary Trees/binary_tree_input.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(n)'),
    default_input={'values': SAMPLE_TREE},
    bench=lambda n: {'values': _tree_bench(n)['tree']},
    view={'type': 'binary_tree', 'root': ['^root'], 'val': 'data', 'live': 'front',
          'pointers': [['front', 'front'], ['myLeft', 'my_left'], ['myRight', 'my_right']],
          'extras': [{'expr': 'q', 'label': 'queue'}, {'expr': 'values[pos:]', 'label': 'input left'}]},
    desc=[
        'The input lists the tree level by level: the root, then each node\'s left and right child, -1 for none.',
        'Create the root and put it in a queue.',
        'Take the front node, read two values, and create its left and right children (or leave them NULL).',
        'Queue each child that exists; it reads its own two children later.',
        'Each node is created once and queued once: O(n).',
    ],
    pseudo='''
        read x; root <- null if x = -1 else new node(x)
        if root != null: push root
        while the queue is not empty
            front <- pop the queue
            read a and b
            front.left <- null if a = -1 else new node(a)
            front.right <- null if b = -1 else new node(b)
            push the children that exist
        return root
    ''',
    python=_NODE_PY + '''

        def input_tree(values):
            pos = 0
            x = values[pos]; pos += 1                 # @c 23 @p 1 @say Read {x}
            if x == -1:                               # @c 25 @p 1
                root = None                           # @c 26 @p 1
            else:
                root = Node(x)                        # @c 28 @p 1 @say The root is {root}
            q = []                                    # @c 29 @p 2
            if root is not None:                      # @c 30 @p 2
                q.append(root)                        # @c 31 @p 2
            while q:                                  # @c 33 @p 3
                front = q.pop(0)                      # @c 34 @p 4 @say Children of {front}
                a = values[pos]; b = values[pos + 1]; pos += 2   # @c 38 @p 5 @say Read {a} and {b}
                if a == -1:                           # @c 41 @p 6
                    my_left = None                    # @c 42 @p 6
                else:
                    my_left = Node(a)                 # @c 44 @p 6
                if b == -1:                           # @c 45 @p 7
                    my_right = None                   # @c 46 @p 7
                else:
                    my_right = Node(b)                # @c 48 @p 7
                front.left = my_left                  # @c 50 @p 6 @say {front}.left = {my_left}
                front.right = my_right                # @c 51 @p 7 @say {front}.right = {my_right}
                if front.left is not None:            # @c 53 @p 8
                    q.append(front.left)              # @c 54 @p 8
                if front.right is not None:           # @c 55 @p 8
                    q.append(front.right)             # @c 56 @p 8
            return root                               # @c 58 @p 9


        def execute(params):
            values = params['values']
            root = input_tree(values)                 # @c 62
            return root                               # @c 65
    ''',
)

LEVEL_ORDER = _tree_entry(
    id='level-order-traversal',
    name='Level-Order Traversal (BFS)',
    source='Binary Trees/level_order.cpp',
    tree=SAMPLE_TREE,
    view=_tv(['current', 'current_node'], live='current', extras=[_Q, _PRINTED]),
    desc=[
        'Visit the tree level by level, left to right.',
        'Start with the root in a queue.',
        'Take the front node, print it, and queue its left and right children.',
        'The queue holds the next level while the current one is printed. O(n).',
    ],
    pseudo='''
        if root = null: return
        push root
        while the queue is not empty
            current <- pop the queue; print current
            if current.left != null: push current.left
            if current.right != null: push current.right
    ''',
    fn_py='''
        def level_order_traversal(root):
            if root is None:                          # @c 35 @p 1
                return                                # @c 36 @p 1
            q = []                                    # @c 39 @p 2
            q.append(root)                            # @c 40 @p 2
            while q:                                  # @c 42 @p 3
                current_node = q.pop(0)               # @c 43 @p 4 @say Take {current_node} from the front
                out.append(current_node.data)         # @c 45 @p 4 @say Print {current_node}
                if current_node.left is not None:     # @c 46 @p 5
                    q.append(current_node.left)       # @c 47 @p 5 @say Queue {current_node.left}
                if current_node.right is not None:    # @c 49 @p 6
                    q.append(current_node.right)      # @c 50 @p 6 @say Queue {current_node.right}
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            level_order_traversal(root)               # @c 86
            return out                                # @c 89
    ''',
)

LEVEL_ORDER_LINES = _tree_entry(
    id='level-order-by-line',
    name='Level-Order Traversal, One Level per Line',
    source='Binary Trees/level_order_newline.cpp',
    tree=SAMPLE_TREE,
    view=_tv('current', live='current', extras=[_Q, _PRINTED]),
    desc=[
        'Same as level order, but each level is printed on its own line.',
        'A NULL marker goes into the queue after each level.',
        'Taking a NULL means a level is done: end the line and, if nodes are still waiting, queue a new marker.',
    ],
    pseudo='''
        push root; push NULL
        while the queue is not empty
            current <- pop the queue
            if current = NULL
                end the line
                if the queue is empty: stop
                push NULL
            else
                print current; push its children
    ''',
    fn_py='''
        def level_order(root):
            if root is None:                          # @c 22
                out.append('Empty')                   # @c 23
                return                                # @c 24
            q = []                                    # @c 26 @p 1
            q.append(root)                            # @c 27 @p 1
            q.append(None)                            # @c 28 @p 1 @say A NULL marks the end of level 0
            line = []                                 # @c 28 @p 1
            while q:                                  # @c 30 @p 2
                current = q.pop(0)                    # @c 31 @p 3
                if current is None:                   # @c 34 @p 4 @if current is None => End of a level | Print {current}
                    out.append(' '.join(map(str, line))); line = []   # @c 35 @p 5
                    if not q:                         # @c 36 @p 6
                        break                         # @c 37 @p 6
                    q.append(None)                    # @c 39 @p 7 @say Mark the end of the next level
                else:
                    line.append(current.data)         # @c 43 @p 9
                    if current.left is not None:      # @c 45 @p 9
                        q.append(current.left)        # @c 46 @p 9
                    if current.right is not None:     # @c 48 @p 9
                        q.append(current.right)       # @c 49 @p 9
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            level_order(root)                         # @c 83
            return out                                # @c 87
    ''',
)

COUNT_NODES = _tree_entry(
    id='count-nodes',
    name='Count the Nodes (BFS)',
    source='Binary Trees/count_nodes.cpp',
    view=_tv('front', live='front', extras=[_Q, {'expr': 'count', 'label': 'count', 'kind': 'value'}]),
    desc=[
        'Walk the tree with a queue, as in level order.',
        'Add one to the count for every node taken from the queue.',
        'Each node is counted once: O(n).',
    ],
    pseudo='''
        count <- 0; if the tree is empty return 0; push root
        while the queue is not empty
            front <- pop the queue
            count <- count + 1
            push front's children
        return count
    ''',
    fn_py='''
        def count_nodes(root):
            count = 0                                 # @c 60 @p 1
            q = []                                    # @c 61 @p 1
            if root is None:                          # @c "if(root == NULL) return 0;" @p 1 @if root is None => The tree is empty: 0 nodes | Start at the root, {root}
                return 0                              # @c "if(root == NULL) return 0;" @p 1
            q.append(root)                            # @c 62 @p 1
            while q:                                  # @c 64 @p 2
                front = q.pop(0)                      # @c 65 @p 3
                count += 1                            # @c 67 @p 4 @say {front} is node number {count}
                if front.left is not None:            # @c 68 @p 5
                    q.append(front.left)              # @c 69 @p 5
                if front.right is not None:           # @c 71 @p 5
                    q.append(front.right)             # @c 72 @p 5
            return count                              # @c 75 @p 6
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            total = count_nodes(root)                 # @c 81 @say The tree has {total} nodes
            return total                              # @c 83
    ''',
)


def _rec(id, name, fn, cline, ret_line, label, desc, pseudo, fn_py, out_label=None):
    """A recursive binary_tree_all.cpp function, called from that file's main()."""
    return _tree_entry(
        id=id, name=name, source='Binary Trees/binary_tree_all.cpp', desc=desc, pseudo=pseudo, fn_py=fn_py,
        complexity=('O(n)', 'O(n)', 'O(n)', 'O(h)'),
        execute_py=f'''

        def execute(params):
            root = _input_tree(params['tree'])
            result = {fn}(root)                       # @c {cline} @say {label} = {{result}}
            return result                             # @c {ret_line}
    ''',
        view=_tv('root', extras=[_PRINTED] if out_label else None),
    )


COUNT_NODES_REC = _rec(
    'count-nodes-recursive', 'Count the Nodes (Recursive)', 'count_node', 181, 187, 'Total nodes',
    ['countNode(NULL) is 0.', 'Otherwise it is countNode(left) + countNode(right) + 1 for the node itself.', 'Every node is visited once: O(n) time, O(h) stack.'],
    '''
        countNode(root)
            if root = null: return 0
            l <- countNode(root.left)
            r <- countNode(root.right)
            return l + r + 1
    ''',
    '''
        def count_node(root):
            if root is None:                          # @c 116 @p 2 @if root is None => An empty subtree: 0 | At {root}
                return 0                              # @c 117 @p 2
            l = count_node(root.left)                 # @c 119 @p 3 @say The left of {root} has {l} nodes
            r = count_node(root.right)                # @c 120 @p 4 @say The right of {root} has {r} nodes
            return l + r + 1                          # @c 121 @p 5 @say {root}'s subtree has {l + r + 1} nodes
    ''')

TREE_HEIGHT = _rec(
    'tree-height', 'Height of a Binary Tree', 'max_height', 182, 187, 'Height',
    ['An empty tree has height 0; a leaf has height 1.', 'Otherwise the height is 1 + the taller of the two subtrees.'],
    '''
        maxHeight(root)
            if root = null: return 0
            if root is a leaf: return 1
            l <- maxHeight(root.left)
            r <- maxHeight(root.right)
            return max(l, r) + 1
    ''',
    '''
        def max_height(root):
            if root is None:                          # @c 125 @p 2 @if root is None => An empty subtree: height 0 | At {root}
                return 0                              # @c 126 @p 2
            if root.left is None and root.right is None:   # @c 128 @p 3 @if root.left is None and root.right is None => {root} is a leaf: height 1 | {root} has children
                return 1                              # @c 129 @p 3
            l = max_height(root.left)                 # @c 131 @p 4 @say Left of {root}: height {l}
            r = max_height(root.right)                # @c 132 @p 5 @say Right of {root}: height {r}
            return max(l, r) + 1                      # @c 133 @p 6 @say {root}: height {max(l, r) + 1}
    ''')

COUNT_LEAVES = _rec(
    'count-leaf-nodes', 'Count the Leaf Nodes', 'count_leaf_nodes', 183, 187, 'Leaf nodes',
    ['A leaf (no children) counts 1; NULL counts 0.', 'Any other node counts the leaves of its two subtrees.', 'O(n).'],
    '''
        countLeafNodes(root)
            if root = null: return 0
            if root is a leaf: return 1
            return countLeafNodes(root.left) + countLeafNodes(root.right)
    ''',
    '''
        def count_leaf_nodes(root):
            if root is None:                          # @c 137 @p 2
                return 0                              # @c 138 @p 2
            if root.left is None and root.right is None:   # @c 140 @p 3 @if root.left is None and root.right is None => {root} is a leaf | {root} is not a leaf
                return 1                              # @c 141 @p 3
            l = count_leaf_nodes(root.left)           # @c 143 @p 4
            r = count_leaf_nodes(root.right)          # @c 144 @p 4
            return l + r                              # @c 145 @p 4 @say {root}'s subtree has {l + r} leaves
    ''')

TREE_SUM = _rec(
    'tree-sum', 'Sum of All Nodes', 'sumof_nodes', 184, 187, 'Sum of nodes',
    ['Sum of an empty subtree is 0.', 'Otherwise add the left subtree\'s sum, the right subtree\'s sum and the node\'s value.',
     'The program prints each subtree\'s sum as it finishes (post-order). O(n).'],
    '''
        sumofNodes(root)
            if root = null: return 0
            l <- sumofNodes(root.left)
            r <- sumofNodes(root.right)
            print l + r + root.data
            return l + r + root.data
    ''',
    '''
        def sumof_nodes(root):
            if root is None:                          # @c 149 @p 2
                return 0                              # @c 150 @p 2
            l = sumof_nodes(root.left)                # @c 152 @p 3
            r = sumof_nodes(root.right)               # @c 153 @p 4
            current = l + r + root.data               # @c 154 @p 5
            out.append(current)                       # @c 155 @p 5 @say Sum under {root}: {l} + {r} + {root} = {current}
            return l + r + root.data                  # @c 156 @p 6
    ''', out_label=True)

LEAF_NODES = _tree_entry(
    id='leaf-nodes',
    name='Print the Leaf Nodes',
    source='Binary Trees/leaf_node.cpp',
    desc=['Walk the tree recursively, left subtree first.', 'A node with no children is a leaf: print it.',
          'Leaves come out left to right. O(n).'],
    pseudo='''
        print_leaf_nodes(root)
            if root = null: return
            if root is a leaf: print root; return
            print_leaf_nodes(root.left)
            print_leaf_nodes(root.right)
    ''',
    fn_py='''
        def print_leaf_nodes(root):  # @core
            if root is None:                          # @c 76 @p 2
                return                                # @c 77 @p 2
            if root.left is None and root.right is None:   # @c 79 @p 3 @if root.left is None and root.right is None => {root} is a leaf: print it | {root} is not a leaf
                out.append(root.data)                 # @c 80 @p 3
                return                                # @c 81 @p 3
            print_leaf_nodes(root.left)               # @c 83 @p 4
            print_leaf_nodes(root.right)              # @c 84 @p 5
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            print_leaf_nodes(root)                    # @c 90
            return out                                # @c 93
    ''',
)

NODES_AT_LEVEL = _tree_entry(
    id='nodes-at-level',
    name='Print the Nodes at a Level',
    source='Binary Trees/level_node_print.cpp',
    extra_input={'x': 2},
    view=_tv('front', live='front', extras=[_Q, _PRINTED]),
    desc=['Walk the tree level by level with a queue of (node, level) pairs.',
          'Print every node whose level is x (the root is level 0).',
          'If no node is at that level, print "Invalid".'],
    pseudo='''
        push (root, 0)
        while the queue is not empty
            (front, level) <- pop the queue
            if level = x: print front
            push (child, level + 1) for each child
        if nothing was printed: print "Invalid"
    ''',
    fn_py='''
        def level_node(root, x):
            flag = False                              # @c 52 @p 1
            q = []                                    # @c 53 @p 1
            q.append((root, 0))                       # @c 54 @p 1
            while q:                                  # @c 55 @p 2
                front = q[0][0]                       # @c 56 @p 3
                level = q[0][1]                       # @c 57 @p 3 @say {front} is on level {level}
                q.pop(0)                              # @c 58 @p 3
                if level == x:                        # @c 59 @p 4 @if level == x => Level {x}: print {front} | Not level {x}
                    flag = True                       # @c 60 @p 4
                    out.append(front.data)            # @c 61 @p 4
                if front.left is not None:            # @c 63 @p 5
                    q.append((front.left, level + 1)) # @c 64 @p 5
                if front.right is not None:           # @c 66 @p 5
                    q.append((front.right, level + 1))   # @c 67 @p 5
            if not flag:                              # @c 70 @p 6
                out.append('Invalid')                 # @c 71 @p 6
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            x = params['x']
            level_node(root, x)                       # @c 81
            return out                                # @c 83
    ''',
)

OUTER_VIEW = _tree_entry(
    id='tree-outer-view',
    name='Outer View of a Binary Tree',
    source='Binary Trees/print_outer_tree.cpp',
    desc=['Print the outline of the tree: the left edge from the bottom up, the root, then the right edge from the top down.',
          'print_left_tree goes down the left children first (or the right child when there is no left) and prints on the way back.',
          'print_right_tree prints first, then goes down the right children (or the left child when there is no right).',
          'A root with only one subtree prints that whole side instead.'],
    pseudo='''
        if root has both children
            print the left edge bottom-up
            print root
            print the right edge top-down
        else if only a right child: print root and its right side top-down
        else if only a left child: print its left side bottom-up, then root
        else: print root
    ''',
    fn_py='''
        def print_left_tree(root):  # @core
            if root is None:                          # @c 59 @p 2
                return                                # @c 60 @p 2
            print_left_tree(root.left)                # @c 62 @p 2
            if root.left is None:                     # @c 63 @p 2
                print_left_tree(root.right)           # @c 64 @p 2
            out.append(root.data)                     # @c 65 @p 2 @say Left edge: {root}


        def print_right_tree(root):  # @core
            if root is None:                          # @c 69 @p 4
                return                                # @c 70 @p 4
            out.append(root.data)                     # @c 72 @p 4 @say Right edge: {root}
            if root.right is None:                    # @c 73 @p 4
                print_right_tree(root.left)           # @c 74 @p 4
            print_right_tree(root.right)              # @c 76 @p 4


        def print_node1(root):  # @core
            if root is None:                          # @c 80 @p 5
                return                                # @c 81 @p 5
            out.append(root.data)                     # @c 83 @p 5
            print_node1(root.left)                    # @c 84 @p 5
            print_node1(root.right)                   # @c 85 @p 5


        def print_node2(root):  # @core
            if root is None:                          # @c 89 @p 6
                return                                # @c 90 @p 6
            print_node2(root.left)                    # @c 92 @p 6
            print_node2(root.right)                   # @c 93 @p 6
            out.append(root.data)                     # @c 94 @p 6


        def merge_two_node(root):
            if root.left is not None and root.right is not None:   # @c 98 @p 1 @if root.left is not None and root.right is not None => {root} has both sides | {root} is missing a side
                print_left_tree(root.left)            # @c 99 @p 2
                out.append(root.data)                 # @c 100 @p 3 @say The root, {root}
                print_right_tree(root.right)          # @c 101 @p 4
            elif root.left is None and root.right is not None:     # @c 103 @p 5
                print_node1(root)                     # @c 104 @p 5
            elif root.right is None and root.left is not None:     # @c 106 @p 6
                print_node2(root)                     # @c 107 @p 6
            else:
                out.append(root.data)                 # @c 110 @p 7
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            merge_two_node(root)                      # @c 121
            return out                                # @c 123
    ''',
)

SUM_WITHOUT_LEAVES = _tree_entry(
    id='sum-without-leaves',
    name='Sum of the Non-Leaf Nodes',
    source='Binary Trees/sum_without_leaf_node.cpp',
    view=_tv('root'),
    desc=['NULL and leaves contribute 0.', 'Every other node adds its value to the sums of its two subtrees.',
          'The result is the sum of the internal nodes. O(n).'],
    pseudo='''
        without_leaf_sum(root)
            if root = null: return 0
            if root is a leaf: return 0
            return without_leaf_sum(root.left) + without_leaf_sum(root.right) + root.data
    ''',
    fn_py='''
        def without_leaf_sum(root):
            if root is None:                          # @c 52 @p 2
                return 0                              # @c 53 @p 2
            if root.left is None and root.right is None:   # @c 55 @p 3 @if root.left is None and root.right is None => {root} is a leaf: 0 | {root} is internal
                return 0                              # @c 56 @p 3
            l = without_leaf_sum(root.left)           # @c 59 @p 4
            r = without_leaf_sum(root.right)          # @c 60 @p 4
            return l + r + root.data                  # @c 61 @p 4 @say {l} + {r} + {root} = {l + r + root.data}
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            total = without_leaf_sum(root)            # @c 66 @say The non-leaf nodes add up to {total}
            return total                              # @c 68
    ''',
)

TREE_SEARCH = _tree_entry(
    id='tree-search',
    name='Search a Binary Tree',
    source='Binary Trees/binary_tree_practice.cpp',
    extra_input={'data': 100},
    view=_tv('root', extras=[{'expr': 'data', 'label': 'looking for', 'kind': 'value'}]),
    desc=['A binary tree has no ordering, so every subtree may need a look.',
          'NULL: not found. A node holding the value: found.',
          'Otherwise search the left subtree and the right subtree; found if either finds it.',
          'Both subtrees are searched, so every node is visited: O(n).'],
    pseudo='''
        searchNode(root, data)
            if root = null: return false
            if root.data = data: return true
            left <- searchNode(root.left, data)
            right <- searchNode(root.right, data)
            return left or right
    ''',
    fn_py='''
        def search_node(root, data):
            if root is None:                          # @c 187 @p 2
                return False                          # @c 188 @p 2
            if root.data == data:                     # @c 190 @p 3 @if root.data == data => Found {data} at {root} | {root} is not {data}
                return True                           # @c 191 @p 3
            left_side = search_node(root.left, data)  # @c 193 @p 4
            right_side = search_node(root.right, data)   # @c 194 @p 5
            return left_side or right_side            # @c 195 @p 6
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            data = params['data']
            found = search_node(root, data)           # @c 237 @say Search for {data}: {'Found' if found else 'Not Found'}
            return found                              # @c 244
    ''',
)

TREE_MAX_MIN = _tree_entry(
    id='tree-max-min',
    name='Largest and Smallest Value in a Binary Tree',
    source='Binary Trees/binary_tree_practice.cpp',
    view=_tv('root', extras=[_PRINTED]),
    desc=['maxNode(NULL) is INT_MIN, so an empty side never wins.',
          'Otherwise take the larger of the two subtrees\' maxima and the node\'s value.',
          'minNode is the mirror image, with INT_MAX for NULL. Each is O(n).'],
    pseudo='''
        maxNode(root)
            if root = null: return -infinity
            return max(maxNode(root.left), maxNode(root.right), root.data)
        minNode(root)
            if root = null: return +infinity
            return min(minNode(root.left), minNode(root.right), root.data)
    ''',
    fn_py='''
        INT_MIN = -2147483648
        INT_MAX = 2147483647


        def max_node(root):
            if root is None:                          # @c 157 @p 2
                return INT_MIN                        # @c 158 @p 2
            left_side = max_node(root.left)           # @c 160 @p 3
            right_side = max_node(root.right)         # @c 161 @p 3
            return max(max(left_side, right_side), root.data)   # @c 162 @p 3 @say Largest under {root}: {max(max(left_side, right_side), root.data)}


        def min_node(root):
            if root is None:                          # @c 166 @p 5
                return INT_MAX                        # @c 167 @p 5
            left_side = min_node(root.left)           # @c 169 @p 6
            right_side = min_node(root.right)         # @c 170 @p 6
            return min(min(left_side, right_side), root.data)   # @c 171 @p 6 @say Smallest under {root}: {min(min(left_side, right_side), root.data)}
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            out.append(max_node(root))                # @c 224 @say Max Node: {out[-1]}
            out.append(min_node(root))                # @c 225 @say Min Node: {out[-1]}
            return out                                # @c 244
    ''',
)

TREE_LEAF_SUM = _tree_entry(
    id='tree-leaf-sum',
    name='Sum of the Leaf Nodes',
    source='Binary Trees/binary_tree_practice.cpp',
    view=_tv('root'),
    desc=['NULL adds 0; a leaf adds its own value.', 'Any other node adds up the leaf sums of its two subtrees. O(n).'],
    pseudo='''
        leafSum(root)
            if root = null: return 0
            if root is a leaf: return root.data
            return leafSum(root.left) + leafSum(root.right)
    ''',
    fn_py='''
        def leaf_sum(root):
            if root is None:                          # @c 121 @p 2
                return 0                              # @c 122 @p 2
            if root.left is None and root.right is None:   # @c 124 @p 3 @if root.left is None and root.right is None => {root} is a leaf: add {root} | {root} is internal
                return root.data                      # @c 125 @p 3
            left_sum = leaf_sum(root.left)            # @c 127 @p 4
            right_sum = leaf_sum(root.right)          # @c 128 @p 4
            return left_sum + right_sum               # @c 129 @p 4 @say Leaves under {root} add up to {left_sum + right_sum}
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            total = leaf_sum(root)                    # @c 221 @say Leaf Sum: {total}
            return total                              # @c 244
    ''',
)

BST_SEARCH = _tree_entry(
    id='bst-search',
    name='BST Search',
    source='Binary Search Trees/bst.cpp',
    tree=BST_TREE,
    extra_input={'value': 15},
    complexity=('O(1)', 'O(log n)', 'O(n)', 'O(h)'),
    view=_tv('root', extras=[{'expr': 'value', 'label': 'looking for', 'kind': 'value'}]),
    bench=_bst_bench,
    desc=['In a binary search tree, smaller values are on the left and larger on the right.',
          'Compare with the node: equal means found.',
          'If the node is larger, only the left subtree can hold the value; otherwise only the right.',
          'One path from the root: O(height), O(log n) when the tree is balanced.'],
    pseudo='''
        search(root, value)
            if root = null: return false
            if root.data = value: return true
            if root.data > value: return search(root.left, value)
            else: return search(root.right, value)
    ''',
    fn_py='''
        def search(root, value):
            if root is None:                          # @c 83 @p 2 @if root is None => Fell off the tree: {value} is not here | At {root}
                return False                          # @c 84 @p 2
            if root.data == value:                    # @c 86 @p 3 @if root.data == value => Found {value} | {root} is not {value}
                return True                           # @c 87 @p 3
            if root.data > value:                     # @c 89 @p 4 @if root.data > value => {value} < {root}: go left | {value} > {root}: go right
                return search(root.left, value)       # @c 90 @p 4
            else:
                return search(root.right, value)      # @c 93 @p 5
    ''',
    execute_py='''

        def execute(params):
            root = _input_tree(params['tree'])
            value = params['value']
            found = search(root, value)               # @c 104 @say {'Found' if found else 'Not Found'}
            return found                              # @c 111
    ''',
)

SORTED_TO_BST = entry(
    id='sorted-array-to-bst',
    name='Sorted Array to Balanced BST',
    category=CAT,
    source='Binary Search Trees/array_to_bst.cpp',
    complexity=('O(n)', 'O(n)', 'O(n)', 'O(log n)'),
    default_input={'arr': [1, 2, 3, 4, 5, 6, 7]},
    bench=lambda n: {'arr': list(range(1, n + 1))},
    view={'type': 'binary_tree', 'root': ['^root'], 'val': 'data', 'live': 'root',
          'pointers': [['root', 'root'], ['leftRoot', 'left_root'], ['rightRoot', 'right_root']],
          'extras': [{'expr': 'arr[l:r + 1]', 'label': 'range [l..r]'}]},
    desc=[
        'The middle element of the sorted array becomes the root: half the values are smaller, half larger.',
        'Build the left subtree from the left half and the right subtree from the right half, the same way.',
        'An empty range (l > r) gives NULL.',
        'Each value becomes one node, and the tree is as balanced as possible: height about log n.',
    ],
    pseudo='''
        convert(arr, l, r)
            if l > r: return null
            mid <- (l + r) / 2
            root <- new node(arr[mid])
            leftRoot <- convert(arr, l, mid - 1)
            rightRoot <- convert(arr, mid + 1, r)
            root.left <- leftRoot; root.right <- rightRoot
            return root
    ''',
    python=_NODE_PY + '''

        def convert(arr, size, l, r):
            if l > r:                                 # @c 83 @p 2 @if l > r => Empty range: NULL | Range [{l}..{r}]
                return None                           # @c 84 @p 2
            mid = (l + r) // 2                        # @c 87 @p 3 @say mid = {mid}
            root = Node(arr[mid])                     # @c 88 @p 4 @say {arr[mid]} is the root of [{l}..{r}]
            left_root = convert(arr, size, l, mid - 1)    # @c 89 @p 5 @say The left subtree of {root} is {left_root}
            right_root = convert(arr, size, mid + 1, r)   # @c 90 @p 6 @say The right subtree of {root} is {right_root}
            root.left = left_root                     # @c 91 @p 7
            root.right = right_root                   # @c 92 @p 7 @say Hang both subtrees under {root}
            return root                               # @c 93 @p 8


        def execute(params):
            arr = params['arr']
            n = len(arr)
            root = convert(arr, n, 0, n - 1)          # @c 106
            return root                               # @c 109
    ''',
)

ENTRIES = [BINARY_TREE_BUILD, LEVEL_ORDER, LEVEL_ORDER_LINES, COUNT_NODES, COUNT_NODES_REC, TREE_HEIGHT, COUNT_LEAVES,
           TREE_SUM, LEAF_NODES, NODES_AT_LEVEL, OUTER_VIEW, SUM_WITHOUT_LEAVES, TREE_SEARCH, TREE_MAX_MIN,
           TREE_LEAF_SUM, BST_SEARCH, BST_INSERT, SORTED_TO_BST, AVL_INSERT, AVL_DELETE]
