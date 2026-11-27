"""Edits AlgoBench applies to the repository's C++ when it loads.

The copies in cpp/ stay exactly as they are in the repository. Each edit here
is (line, old text, new text, note): ``old`` must occur once on that line and is
replaced by ``new`` (which may hold extra lines). The code shown carries no
marker. Line numbers are the repository file's own. Notes are for maintainers:
once the same change is made in the repository, copy the file into cpp/ again
and drop its entry here. The Python mirrors follow the edited C++, and
tests/test_dsa_fuzz.py checks both on random and edge-case inputs.
"""

_ONE_NODE = 'if(head == tail){ delete head; head = tail = NULL; return; }'
_POP_BACK_WHY = 'with one node, temp->next->next read through NULL'


def _pop_back(line, loop, indent=8):
    """pop_back walks to the node before the tail; a one-node list has none."""
    return (line, loop, f'{_ONE_NODE}\n{" " * indent}{loop}', _POP_BACK_WHY)


_EMPTY_TREE_WHY = 'an empty tree (-1) became a node holding -1'
_BFS_PUSH_WHY = 'children were never pushed, so only the source was expanded'
_BOUNDS_FIRST_WHY = 'visited was read before valid(), outside the array at the edges'
_HEAP_SMALL_WHY ='deleting from a heap of one read v[0] after it was gone (and an empty heap has no back())'

_EMPTY_MAIN_LIST = ('List ll;', 'List ll;\n    int n;\n    cin >> n;\n    for(int i = 0; i<n; i++){\n        int x;\n        cin >> x;\n        ll.push_back(x);\n    }\n')

CPP_FIXES = {
    # ─── Linked lists ───
    'Linked List/Insert_Middle.cpp': [
        (28, 'Node *temp = head;', 'Node *temp = head;\n    if(pos == 0){ newNode->next = head; head = newNode; if(tail == NULL) tail = newNode; return; }',
         'position 0 inserted after the head, and an empty list crashed'),
        (38, 'newNode->next = temp->next;', 'if(temp == NULL){ cout << "Invaild Index" << endl; return; }\n    newNode->next = temp->next;',
         'temp is NULL when pos is one past the end'),
        (39, 'temp->next = newNode;', 'temp->next = newNode;\n    if(temp == tail) tail = newNode;', 'inserting after the tail must move tail'),
        (41, '}', '}\n\nvoid push_back(int val){\n    Node *newNode = new Node(val);\n    if(head == NULL){\n        head = tail = newNode;\n    }\n    else{\n'
              '        tail->next = newNode;\n        tail = newNode;\n    }\n}\n\nvoid print(){\n    Node *temp = head;\n    while(temp != NULL){\n'
              '        cout << temp->data << " ";\n        temp = temp->next;\n    }\n    cout << endl;\n}', 'the list had no way to add or print nodes'),
        (47, _EMPTY_MAIN_LIST[0], _EMPTY_MAIN_LIST[1] + '    int val,pos;\n    cin >> val >> pos;\n    ll.insert(val,pos);\n    ll.print();', 'main was empty'),
    ],
    'Linked List/remove_nth.cpp': [
        _pop_back(75, 'while(temp->next->next != NULL){'),
        (110, 'int size = get_size();', 'int size = get_size();\n        if(n == size){ Node *todel = head; cout << "Going to delete : " << todel->data << endl; head = head->next; if(head == NULL) tail = NULL; return; }',
         'removing the head (n = size) needs its own case'),
        (112, 'i<(size-n)', 'i<(size-n-1)', 'walked size-n steps, one too many: it removed the wrong node'),
        (117, 'prev->next = prev->next->next;', 'prev->next = prev->next->next;\n        if(todel == tail) tail = prev;', 'removing the last node must move tail'),
        (125, _EMPTY_MAIN_LIST[0], _EMPTY_MAIN_LIST[1] + '    int k;\n    cin >> k;\n    ll.remove_Nth(k);\n    ll.print();', 'main was empty'),
    ],
    'Linked List/search_ll.cpp': [
        _pop_back(75, 'while(temp->next->next != NULL){'),
        (117, _EMPTY_MAIN_LIST[0], _EMPTY_MAIN_LIST[1] + '    int key;\n    cin >> key;\n    ll.search(key);', 'main was empty'),
    ],
    'Linked List/pop_ll.cpp': [
        (78, 'head = NULL;', 'head = NULL;\n            tail = NULL;', 'tail was left pointing at the deleted node'),
        (105, _EMPTY_MAIN_LIST[0], _EMPTY_MAIN_LIST[1] + '    int q;\n    cin >> q;\n    while(q--){\n        int op;\n        cin >> op;\n'
                                    '        if(op == 0) ll.pop_front();\n        else ll.pop_back();\n    }\n    ll.print();', 'main was empty (0 pops the front, 1 the back)'),
    ],
    'Linked List/recursive_ll.cpp': [
        _pop_back(74, 'while(temp->next->next != NULL){'),
        (100, 'helper(temp->next,key,index+1);', 'return helper(temp->next,key,index+1);',
         'the result was not returned (undefined behaviour: -O0 printed 2, -O1 -1, -O2 nothing)'),
    ],
    'Linked List/zig_zag_ll.cpp': [
        _pop_back(73, 'while(temp->next->next != NULL){'),
        (83, 'cout << temp->data ;', 'if(temp == NULL){ cout << endl; return; }\n        cout << temp->data ;', 'an empty list has no first node to print'),
        (103, 'prev->next = NULL;', 'if(prev == NULL) return NULL;\n    prev->next = NULL;', 'a list of one node has no second half (prev stays NULL)'),
    ],
    'Linked List/Floyd_Cycle.cpp': [_pop_back(86, 'while (temp->next->next != NULL)')],
    'Linked List/Remove_Cycle.cpp': [_pop_back(86, 'while (temp->next->next != NULL)')],
    'Lab Work/ll_total_elements.cpp': [_pop_back(111, 'while (temp->next->next != NULL)')],
    'Linked List/reverse_singly_ll.cpp': [_pop_back(74, 'while(temp->next->next != NULL){')],
    'Linked List/sort_singly_ll.cpp': [_pop_back(75, 'while(temp->next->next != NULL){')],
    'Linked List/menu_driven_circular_ll.cpp': [
        (67, 'cout << temp->data << " ";', 'if(temp == NULL){ cout << endl; return; }\n        cout << temp->data << " ";', 'an empty list has no first node to print'),
        (76, 'Node* temp = head;', f'{_ONE_NODE}\n        Node* temp = head;', 'with one node, the tail was deleted and left dangling'),
        (85, 'Node* temp = head;', f'{_ONE_NODE}\n        Node* temp = head;', 'with one node, head moved to itself and was deleted'),
        (94, 'if(fast == slow){', 'slow = slow->next; fast = fast->next->next;\n            if(fast == slow){',
         'compared before moving (always true at once), and fast moved one step, not two'),
        (97, 'slow = slow->next;', '', 'these two moves now come before the comparison'),
        (98, 'fast = fast->next;', '', None),
        (103, 'Node* temp = head;', 'Node* temp = head;\n        if(temp == NULL){ cout << "Not Found" << endl; return; }', 'an empty list has nothing to search'),
        (104, 'temp->data = val', 'temp->data == val', 'assigned val instead of comparing'),
        (113, '}', '}\n            temp = temp->next;', 'temp never advanced, so the loop never ended'),
        (118, 'return head->data;', 'return head == NULL ? -1 : head->data;', 'main asks for the front after popping, when the list may be empty'),
        (121, 'return tail->data;', 'return tail == NULL ? -1 : tail->data;', 'main asks for the back after popping, when the list may be empty'),
    ],
    'Linked List/menu_driven_doubly_ll.cpp': [
        (82, 'Node* temp = tail;', f'{_ONE_NODE}\n        Node* temp = tail;', 'with one node, tail->previous is NULL'),
        (90, 'Node* temp = head;', f'{_ONE_NODE}\n        Node* temp = head;', 'with one node, head->next is NULL'),
        (133, 'position == size() - 1', 'position == size()', 'appending is position == size(); size() - 1 is before the last node'),
        (137, 'position > size()', 'position < 0 || position > size()', 'a negative position is invalid too'),
        (166, 'position > size()', 'position < 0 || position >= size()', 'there is no node at position size()'),
        (186, 'temp->previous->next = temp->next;', 'if(temp->previous != NULL) temp->previous->next = temp->next; else head = temp->next;',
         'removing the head: there is no previous node'),
        (187, 'temp->next->previous = temp->previous;', 'if(temp->next != NULL) temp->next->previous = temp->previous; else tail = temp->previous;',
         'removing the tail: there is no next node'),
        (263, 'return head->data;', 'return head == NULL ? -1 : head->data;', 'an empty list has no front'),
        (267, 'return tail->data;', 'return tail == NULL ? -1 : tail->data;', 'an empty list has no back'),
        (278, 'temp->next->previous = newNode;', 'if(temp->next != NULL) temp->next->previous = newNode; else tail = newNode;',
         'inserting at the end: there is no next node'),
        (321, 'dbl.push_back(value);', 'dbl.push_front(value);', 'menu option 4 ("Front Element Pushed") pushed to the back'),
    ],

    # ─── Trees ───
    'Binary Trees/binary_tree_all.cpp': [
        (63, 'q.push(root);', 'if(root == NULL) return;\n    q.push(root);', 'an empty tree has nothing to print'),
        (81, 'Node* root', 'if(x == -1) return NULL;\n    Node* root', _EMPTY_TREE_WHY),
        (126, 'return 1;', 'return 0;', 'an empty tree has height 0 (it returned 1)'),
    ],
    'Binary Trees/binary_tree_practice.cpp': [
        (24, 'Node* root', 'if(n == -1) return NULL;\n    Node* root', _EMPTY_TREE_WHY),
        (88, 'q.push(root);', 'if(root == NULL) return;\n    q.push(root);', 'an empty tree has nothing to print'),
        (146, 'return 1;', 'return 0;', 'an empty tree has height 0 (it returned 1)'),
    ],
    'Binary Trees/count_nodes.cpp': [
        (24, 'Node* root', 'if(x == -1) return NULL;\n    Node* root', _EMPTY_TREE_WHY),
        (62, 'q.push(root);', 'if(root == NULL) return 0;\n    q.push(root);', 'an empty tree has no nodes to count'),
    ],
    'Binary Trees/level_node_print.cpp': [
        (18, 'Node* root', 'if(x == -1) return NULL;\n    Node* root', _EMPTY_TREE_WHY),
        (54, 'q.push({root,0});', 'if(root == NULL){ cout << "Invalid" << endl; return; }\n    q.push({root,0});', 'an empty tree has no levels'),
    ],
    'Binary Trees/sum_without_leaf_node.cpp': [
        (18, 'Node* root', 'if(x == -1) return NULL;\n    Node* root', _EMPTY_TREE_WHY + ' (and then read garbage children forever)'),
    ],
    'Binary Search Trees/bst.cpp': [
        (26, 'root = NULL;', 'return NULL;', 'an empty tree must stop here: the loop below read the children of NULL'),
        (67, 'q.push(root);', 'if(root == NULL){ cout << endl; return; }\n    q.push(root);', 'an empty tree has nothing to print'),
    ],
    'Binary Search Trees/bst_insert.cpp': [
        (26, 'root = NULL;', 'return NULL;', 'an empty tree must stop here: the loop below read the children of NULL'),
        (67, 'q.push(root);', 'if(root == NULL){ cout << endl; return; }\n    q.push(root);', 'an empty tree has nothing to print'),
        (84, 'root = new Node(value);', 'root = new Node(value);\n        return;', 'without it the value was inserted a second time under the new root'),
    ],
    'Binary Search Trees/array_to_bst.cpp': [
        (26, 'root = NULL;', 'return NULL;', 'an empty tree must stop here: the loop below read the children of NULL'),
        (67, 'q.push(root);', 'if(root == NULL){ cout << endl; return; }\n    q.push(root);', 'an empty tree has nothing to print'),
    ],

    # ─── Heaps ───
    'Heap/delete_in_max_heap.cpp': [
        (30, 'v[0] = v.back();', 'if(v.size() <= 1){ v.clear(); return; }\n    v[0] = v.back();', _HEAP_SMALL_WHY),
    ],
    'Heap/delete_in_min_heap.cpp': [
        (24, 'v[0] = v.back();', 'if(v.size() <= 1){ v.clear(); return; }\n    v[0] = v.back();', _HEAP_SMALL_WHY),
        (41, 'left_value >= right_value', 'left_value <= right_value', 'a min-heap swaps with the SMALLER child (this picked the larger)'),
        (45, 'right_value > left_value', 'right_value < left_value', 'a min-heap swaps with the SMALLER child (this picked the larger)'),
    ],

    # ─── Divide and conquer ───
    'Divide and Conquer/count_inversions.cpp': [
        (14, 'arr[i] < arr[j]', 'arr[i] <= arr[j]', 'equal values matched neither branch, so the loop never ended (equal is not an inversion)'),
        (59, 'int n = 6;', 'int arr[] ={6,3,5,2,7};', 'the array comes first so n can be counted from it'),
        (60, 'int arr[] ={6,3,5,2,7};', 'int n = sizeof(arr)/sizeof(arr[0]);', 'n was 6 for a 5-element array'),
    ],

    # ─── Dynamic programming ───
    'Dynamic Programming/frog-1.cpp': [
        (22, 'dp[2] = abs(v[2] - v[1]);', 'if(n >= 2) dp[2] = abs(v[2] - v[1]);', 'with one stone there is no v[2] or dp[2]'),
    ],
    'Dynamic Programming/equal_sum.cpp': [
        (22, 'if(sum >= arr[i]){', 'if(dp[i][sum] != -1) return dp[i][sum];\n    if(sum >= arr[i]){', 'dp was written but never read, so nothing was memoized (exponential time)'),
    ],
    'Dynamic Programming/make_it.cpp': [
        (57, 'bool l,r;', 'bool l = false, r = false;', 'l and r were uninitialised, so the answer was YES for everything'),
        (64, 'return l || r;', 'return dp[n] = l || r;', 'dp was read but never stored'),
    ],

    # ─── Graphs ───
    'Graph/single_source_shortest_distance.cpp': [
        (29, 'level[child] = level[parent] + 1;', 'level[child] = level[parent] + 1; q.push(child);', _BFS_PUSH_WHY),
        (56, ',edge);', ',node);', 'passed the edge count where the node count belongs (the arrays are sized by it)'),
    ],
    'Graph/shortest_path_printing.cpp': [
        (21, 'visited[source] = true;', 'visited[source] = true; level[source] = 0;', 'the source is 0 edges from itself (it stayed -1)'),
        (31, 'parent_node[child] = parent;', 'parent_node[child] = parent; q.push(child);', _BFS_PUSH_WHY),
        (74, ',edge);', ',node);', 'passed the edge count where the node count belongs (the arrays are sized by it)'),
    ],
    'Graph/check_if_a_node_is_connected_or_not.cpp': [
        (10, 'int edge){', 'int node){', 'visited needs a slot per node, not per edge'),
        (11, 'visited[edge+1]', 'visited[node+1]', 'sized by the edge count: out of bounds with fewer edges than nodes'),
        (52, ',edge);', ',node);', 'pass the node count'),
    ],
    'Graph/2D_grid_shortest_distance_extended.cpp': [
        (38, '!visited[ci][cj] && valid(ci,cj)', 'valid(ci,cj) && !visited[ci][cj]', _BOUNDS_FIRST_WHY),
    ],
    'Graph/knight_moves.cpp': [
        (87, '!visited[ci][cj] && valid(ci,cj)', 'valid(ci,cj) && !visited[ci][cj]', _BOUNDS_FIRST_WHY),
    ],
    'Graph/maze.cpp': [
        (129, '!vis[ci][cj] && valid(ci,cj)', 'valid(ci,cj) && !vis[ci][cj]', _BOUNDS_FIRST_WHY),
    ],
    'Graph/can_go.cpp': [
        (71, "(!visited[ci][cj] && valid(ci,cj) && grid[ci][cj] == '.') || (grid[ci][cj] == 'A' || grid[ci][cj] == 'B')",
         "valid(ci,cj) && !visited[ci][cj] && (grid[ci][cj] == '.' || grid[ci][cj] == 'A' || grid[ci][cj] == 'B')",
         'A and B cells were pushed without the bounds or visited check, so neighbouring A and B pushed each other forever'),
    ],
    'Disjoint Set Union/detect_cycle_in_undirected_graph_using_dsu.cpp': [
        (53, 'memset(group_size,1,sizeof(group_size));', 'for(int i = 0; i < 1005; i++) group_size[i] = 1;',
         'memset sets bytes, so every size started at 16,843,009, not 1'),
    ],

    # ─── Arrays, searching, sorting ───
    'Lab Work/Array_Insertion_crt_array.cpp': [
        (28, 'j<=n', 'j<n', 'was j<=n, which read arr[n] and wrote crr[n+1]'),
        (32, 'arr[pos] = val;', 'if(pos < n) arr[pos] = val;', 'arr has no slot n'),
    ],
    'Lab Work/Array_Deletion_Val.cpp': [
        (20, 'int delete_idx;', 'int delete_idx = -1;', 'was uninitialised when the value is missing'),
        (27, 'for(int i = delete_idx; i<n-1; i++){', 'for(int i = delete_idx; delete_idx != -1 && i<n-1; i++){', 'nothing to shift when the value is missing'),
        (33, 'i<n-1', 'i<(delete_idx == -1 ? n : n-1)', 'nothing was deleted, so print all n'),
    ],
    'Lab Work/Linear_Search_replace.cpp': [
        (31, 'flag = 1;', 'flag = 1;\n            count++;', 'count was never increased, so "Index :" was printed before every match'),
    ],
    'Lab Work/adaptive_sort.cpp': [
        (10, 'int max_elem', 'if(n == 0){ cout << "Sorted Array: " << endl; return; }\n    int max_elem', 'an empty array has no max_element'),
        (21, 'vector<int> freq(max_elem + 1, 0);', 'vector<int> freq(r, 0);', 'one slot per value in [min, max]'),
        (23, 'freq[vec[i]]++;', 'freq[vec[i] - min_elem]++;', 'indexed by the value, so a negative value wrote outside freq'),
        (26, 'i <= max_elem', 'i < r', 'freq has r slots'),
        (32, 'ans[--freq[vec[i]]] = vec[i];', 'ans[--freq[vec[i] - min_elem]] = vec[i];', 'offset by min, as above'),
        (42, '<< max_elem <<', '<< r <<', 'freq now has r slots'),
    ],
    'Searching/binary_search_extend.cpp': [
        (48, 'arr[i] > key', 'arr[mid] > key', 'compared arr[i], so the loop never ended for a key in the left half'),
    ],
    'Searching/ternary_search.cpp': [
        (40, '{10,22,33,64,46}', '{10,22,33,46,64}', 'the sample was not sorted'),
    ],
}
