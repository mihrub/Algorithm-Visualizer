export const FALLBACK_ALGORITHMS: any[] = [
  {
    "id": "linear-search",
    "name": "Linear Search",
    "category": "Searching",
    "time_complexity": {
      "best": "O(1)",
      "avg": "O(N)",
      "worst": "O(N)"
    },
    "space_complexity": "O(1)",
    "code": "\ndef execute(params):\n    if isinstance(params, list):\n        arr = params\n        target = arr[len(arr)//2] if arr else 30\n    elif isinstance(params, dict):\n        arr = params.get(\"arr\", [10, 20, 30, 40, 50])\n        target = params.get(\"target\", 30)\n    else:\n        arr = [10, 20, 30, 40, 50]\n        target = 30\n\n    for i in range(len(arr)):\n        if arr[i] == target:\n            return i\n    return -1\n",
    "cpp_code": "\nint linearSearch(int arr[], int n, int target) {\n    for (int i = 0; i < n; i++) {\n        if (arr[i] == target)\n            return i;\n    }\n    return -1;\n}\n",
    "pseudocode": "\nprocedure linearSearch(A, target)\n    for i = 0 to length(A) - 1 do\n        if A[i] == target then\n            return i\n        end if\n    end for\n    return -1\nend procedure\n",
    "algorithm_desc": [
      "1. Start at the first element of the array.",
      "2. Compare the current element with the target.",
      "3. If current element equals target, return its index.",
      "4. If not equal, move to the next element and repeat.",
      "5. If end of array is reached without finding target, return -1."
    ]
  },
  {
    "id": "binary-search",
    "name": "Binary Search",
    "category": "Searching",
    "time_complexity": {
      "best": "O(1)",
      "avg": "O(log N)",
      "worst": "O(log N)"
    },
    "space_complexity": "O(1)",
    "code": "\ndef execute(params):\n    if isinstance(params, list):\n        arr = sorted(params)\n        target = arr[len(arr)//2] if arr else 30\n    elif isinstance(params, dict):\n        arr = params.get(\"arr\", [10, 20, 30, 40, 50])\n        target = params.get(\"target\", 30)\n    else:\n        arr = [10, 20, 30, 40, 50]\n        target = 30\n\n    low = 0\n    high = len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n",
    "cpp_code": "\nint binarySearch(int arr[], int n, int target) {\n    int low = 0, high = n - 1;\n    while (low <= high) {\n        int mid = low + (high - low) / 2;\n        if (arr[mid] == target)\n            return mid;\n        else if (arr[mid] < target)\n            low = mid + 1;\n        else\n            high = mid - 1;\n    }\n    return -1;\n}\n",
    "pseudocode": "\nprocedure binarySearch(A, target)\n    low = 0, high = length(A) - 1\n    while low <= high do\n        mid = floor((low + high) / 2)\n        if A[mid] == target then\n            return mid\n        else if A[mid] < target then\n            low = mid + 1\n        else\n            high = mid - 1\n        end if\n    end while\n    return -1\nend procedure\n",
    "algorithm_desc": [
      "1. Find the middle element of the sorted array.",
      "2. Compare the middle element with the target value.",
      "3. If mid equals target, search is successful.",
      "4. If target is less than mid, search left half.",
      "5. If target is greater than mid, search right half.",
      "6. Repeat until target is found or search range is empty."
    ]
  },
  {
    "id": "lcs",
    "name": "Longest Common Subsequence",
    "category": "Dynamic Programming",
    "time_complexity": {
      "best": "O(m*n)",
      "avg": "O(m*n)",
      "worst": "O(m*n)"
    },
    "space_complexity": "O(m*n)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    s1 = params.get(\"s1\", \"AGGTAB\")\n    s2 = params.get(\"s2\", \"GXTXAYB\")\n    m = len(s1)\n    n = len(s2)\n    dp = [[0] * (n + 1) for _ in range(m + 1)]\n    for i in range(1, m + 1):\n        for j in range(1, n + 1):\n            if s1[i-1] == s2[j-1]:\n                dp[i][j] = dp[i-1][j-1] + 1\n            else:\n                dp[i][j] = max(dp[i-1][j], dp[i][j-1])\n",
    "cpp_code": "\n#include <string>\n#include <vector>\n#include <algorithm>\nusing namespace std;\nvoid execute(string s1, string s2) {\n    int m = s1.length();\n    int n = s2.length();\n    vector<vector<int>> dp(m+1, vector<int>(n+1, 0));\n    for(int i=1; i<=m; i++) {\n        for(int j=1; j<=n; j++) {\n            if(s1[i-1] == s2[j-1]) dp[i][j] = dp[i-1][j-1] + 1;\n            else dp[i][j] = max(dp[i-1][j], dp[i][j-1]);\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure LCS(s1, s2)\n    m = length(s1)\n    n = length(s2)\n    create table dp[m+1][n+1]\n    for i = 1 to m do\n        for j = 1 to n do\n            if s1[i-1] == s2[j-1] then\n                dp[i][j] = dp[i-1][j-1] + 1\n            else\n                dp[i][j] = max(dp[i-1][j], dp[i][j-1])\n            end if\n        end for\n    end for\nend procedure\n",
    "algorithm_desc": [
      "1. Create a DP table of size (m+1) x (n+1) where m and n are the lengths of the two strings.",
      "2. If characters match (s1[i-1] == s2[j-1]), add 1 to the diagonal value dp[i-1][j-1].",
      "3. If they don't match, take the maximum of the top cell (dp[i-1][j]) and left cell (dp[i][j-1]).",
      "4. The value in dp[m][n] is the length of the Longest Common Subsequence."
    ]
  },
  {
    "id": "0-1-knapsack",
    "name": "0-1 Knapsack",
    "category": "Dynamic Programming",
    "time_complexity": {
      "best": "O(n*W)",
      "avg": "O(n*W)",
      "worst": "O(n*W)"
    },
    "space_complexity": "O(n*W)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    W = params.get(\"W\", 50)\n    wt = params.get(\"wt\", [10, 20, 30])\n    val = params.get(\"val\", [60, 100, 120])\n    n = len(val)\n    dp = [[0] * (W + 1) for _ in range(n + 1)]\n    for i in range(1, n + 1):\n        for w in range(1, W + 1):\n            if wt[i-1] <= w:\n                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])\n            else:\n                dp[i][w] = dp[i-1][w]\n",
    "cpp_code": "#include <iostream>\n#include <vector>\n#include <algorithm>\n\nusing namespace std;\n\n// 0-1 Knapsack using Dynamic Programming O(N * W)\nint knapsack(int W, const vector<int>& wt, const vector<int>& val) {\n    int n = val.size();\n    // dp[i][w] = maximum value achievable with first i items and capacity w\n    vector<vector<int>> dp(n + 1, vector<int>(W + 1, 0));\n\n    for (int i = 1; i <= n; i++) {\n        for (int w = 1; w <= W; w++) {\n            if (wt[i - 1] <= w) {\n                dp[i][w] = max(val[i - 1] + dp[i - 1][w - wt[i - 1]], dp[i - 1][w]);\n            } else {\n                dp[i][w] = dp[i - 1][w];\n            }\n        }\n    }\n    return dp[n][W];\n}\n",
    "pseudocode": "\nprocedure knapsack(W, wt, val)\n    n = length(val)\n    create table dp[n+1][W+1]\n    for i = 1 to n do\n        for w = 1 to W do\n            if wt[i-1] <= w then\n                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])\n            else\n                dp[i][w] = dp[i-1][w]\n            end if\n        end for\n    end for\nend procedure\n",
    "algorithm_desc": [
      "1. Create a DP table of size (n+1) x (W+1) where n is the number of items and W is the capacity.",
      "2. For each item and weight, check if the item's weight is less than or equal to the current capacity.",
      "3. If yes, take the max of including the item (val + dp[i-1][w-wt]) or excluding it (dp[i-1][w]).",
      "4. If no, the item cannot be included, so just exclude it."
    ]
  },
  {
    "id": "kruskal",
    "name": "Kruskal's MST",
    "category": "Greedy Algorithms",
    "time_complexity": {
      "best": "O(E log V)",
      "avg": "O(E log V)",
      "worst": "O(E log V)"
    },
    "space_complexity": "O(V + E)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    nodes = params.get(\"nodes\", [\"0\", \"1\", \"2\", \"3\"])\n    edges = params.get(\"edges\", [{\"u\": \"0\", \"v\": \"1\", \"w\": 10}, {\"u\": \"0\", \"v\": \"2\", \"w\": 6}, {\"u\": \"0\", \"v\": \"3\", \"w\": 5}])\n    edges = sorted(edges, key=lambda e: e['w'])\n    \n    parent = {n: n for n in nodes}\n    def find(i):\n        if parent[i] == i: return i\n        parent[i] = find(parent[i])\n        return parent[i]\n        \n    def union(i, j):\n        root_i = find(i)\n        root_j = find(j)\n        parent[root_i] = root_j\n        \n    mst = []\n    graph = {u: {} for u in nodes}\n    for e in edges:\n        graph[e['u']][e['v']] = e['w']\n        graph[e['v']][e['u']] = e['w']\n    \n    for edge in edges:\n        u = edge['u']\n        v = edge['v']\n        w = edge['w']\n        if find(u) != find(v):\n            union(u, v)\n            mst.append((u, v, w))\n",
    "cpp_code": "\n#include <vector>\n#include <algorithm>\nusing namespace std;\nstruct Edge { int u, v, w; };\nbool compare(Edge a, Edge b) { return a.w < b.w; }\nint find(int i, vector<int>& parent) {\n    if (parent[i] == i) return i;\n    return parent[i] = find(parent[i], parent);\n}\nvoid execute(int V, vector<Edge> edges) {\n    sort(edges.begin(), edges.end(), compare);\n    vector<int> parent(V);\n    for(int i=0; i<V; i++) parent[i] = i;\n    vector<Edge> mst;\n    for (Edge e : edges) {\n        if (find(e.u, parent) != find(e.v, parent)) {\n            parent[find(e.u, parent)] = find(e.v, parent);\n            mst.push_back(e);\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure Kruskal(G)\n    sort edges of G by weight ascending\n    for each vertex v in G do\n        Make-Set(v)\n    for each edge (u, v) in sorted edges do\n        if Find(u) != Find(v) then\n            Union(u, v)\n            add (u, v) to MST\n        end if\n    end for\nend procedure\n",
    "algorithm_desc": [
      "1. Sort all the edges in non-decreasing order of their weight.",
      "2. Pick the smallest edge. Check if it forms a cycle with the spanning tree formed so far. If cycle is not formed, include this edge.",
      "3. Repeat step 2 until there are (V-1) edges in the spanning tree."
    ]
  },
  {
    "id": "prim",
    "name": "Prim's MST",
    "category": "Greedy Algorithms",
    "time_complexity": {
      "best": "O(E log V)",
      "avg": "O(E log V)",
      "worst": "O(E log V)"
    },
    "space_complexity": "O(V)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    graph = params.get(\"graph\") if (isinstance(params, dict) and isinstance(params.get(\"graph\"), dict)) else {\"0\": {\"1\": 10, \"2\": 3}, \"1\": {\"2\": 1}, \"2\": {}}\n    start = params.get(\"start\") if (isinstance(params, dict) and isinstance(params.get(\"start\"), str)) else \"0\"\n    nodes = list(graph.keys())\n    \n    visited = set([start])\n    mst = []\n    \n    while len(visited) < len(nodes):\n        min_w = float('inf')\n        min_u = min_v = None\n        for u in visited:\n            for v, w in graph[u].items():\n                if v not in visited and w < min_w:\n                    min_w = w\n                    min_u = u\n                    min_v = v\n                    \n        if min_u is not None and min_v is not None:\n            visited.add(min_v)\n            mst.append((min_u, min_v, min_w))\n        else:\n            break\n",
    "cpp_code": "\n#include <vector>\n#include <queue>\nusing namespace std;\nvoid execute(int V, vector<vector<pair<int,int>>> graph) {\n    vector<bool> visited(V, false);\n    priority_queue<pair<int,pair<int,int>>, vector<pair<int,pair<int,int>>>, greater<pair<int,pair<int,int>>>> pq;\n    pq.push({0, {0, -1}}); // weight, node, parent\n    vector<pair<int,int>> mst;\n    while(!pq.empty()) {\n        auto top = pq.top(); pq.pop();\n        int w = top.first, u = top.second.first, p = top.second.second;\n        if(visited[u]) continue;\n        visited[u] = true;\n        if(p != -1) mst.push_back({p, u});\n        for(auto edge : graph[u]) {\n            if(!visited[edge.first]) pq.push({edge.second, {edge.first, u}});\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure Prim(G, start)\n    Initialize visited set with start node\n    while visited does not contain all nodes do\n        Find minimum weight edge (u, v) where u in visited and v not in visited\n        add v to visited\n        add (u, v) to MST\n    end while\nend procedure\n",
    "algorithm_desc": [
      "1. Initialize a tree with a single vertex, chosen arbitrarily from the graph.",
      "2. Grow the tree by one edge: of the edges that connect the tree to vertices not yet in the tree, find the minimum-weight edge, and transfer it to the tree.",
      "3. Repeat step 2 (until all vertices are in the tree)."
    ]
  },
  {
    "id": "dijkstra",
    "name": "Dijkstra's Shortest Path",
    "category": "Greedy Algorithms",
    "time_complexity": {
      "best": "O(E log V)",
      "avg": "O(E log V)",
      "worst": "O(E log V)"
    },
    "space_complexity": "O(V)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    graph = params.get(\"graph\") if (isinstance(params, dict) and isinstance(params.get(\"graph\"), dict)) else {\"0\": {\"1\": 10, \"2\": 3}, \"1\": {\"2\": 1}, \"2\": {}}\n    start = params.get(\"start\") if (isinstance(params, dict) and isinstance(params.get(\"start\"), str)) else \"0\"\n    nodes = list(graph.keys())\n    \n    dist = {n: float('inf') for n in nodes}\n    dist[start] = 0\n    visited = set()\n    path = []\n    parent = {start: None}\n    \n    while len(visited) < len(nodes):\n        min_d = float('inf')\n        u = None\n        for n in nodes:\n            if n not in visited and dist[n] < min_d:\n                min_d = dist[n]\n                u = n\n        \n        if u is None: break\n            \n        visited.add(u)\n        if parent.get(u) is not None:\n            path.append((parent[u], u))\n            \n        for v, w in graph[u].items():\n            if v not in visited and dist[u] + w < dist[v]:\n                dist[v] = dist[u] + w\n                parent[v] = u\n",
    "cpp_code": "\n#include <vector>\n#include <queue>\nusing namespace std;\nvoid execute(int V, int start, vector<vector<pair<int,int>>> graph) {\n    vector<int> dist(V, 1e9);\n    dist[start] = 0;\n    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;\n    pq.push({0, start});\n    while(!pq.empty()) {\n        int d = pq.top().first, u = pq.top().second;\n        pq.pop();\n        if (d > dist[u]) continue;\n        for(auto edge : graph[u]) {\n            int v = edge.first, w = edge.second;\n            if (dist[u] + w < dist[v]) {\n                dist[v] = dist[u] + w;\n                pq.push({dist[v], v});\n            }\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure Dijkstra(G, start)\n    Initialize dist[v] = infinity for all v\n    dist[start] = 0\n    while there are unvisited nodes do\n        u = unvisited node with minimum dist\n        mark u as visited\n        for each neighbor v of u do\n            if dist[u] + weight(u, v) < dist[v] then\n                dist[v] = dist[u] + weight(u, v)\n            end if\n        end for\n    end while\nend procedure\n",
    "algorithm_desc": [
      "1. Mark all nodes unvisited. Create a set of all the unvisited nodes called the unvisited set.",
      "2. Assign to every node a tentative distance value: set it to zero for our initial node and to infinity for all other nodes. Set the initial node as current.",
      "3. For the current node, consider all of its unvisited neighbors and calculate their tentative distances through the current node. Compare the newly calculated tentative distance to the current assigned value and assign the smaller one.",
      "4. When we are done considering all of the unvisited neighbors of the current node, mark the current node as visited and remove it from the unvisited set. A visited node will never be checked again.",
      "5. If the destination node has been marked visited or if the smallest tentative distance among the nodes in the unvisited set is infinity, then stop. The algorithm has finished.",
      "6. Otherwise, select the unvisited node that is marked with the smallest tentative distance, set it as the new 'current node', and go back to step 3."
    ]
  },
  {
    "id": "bubble-sort",
    "name": "Bubble Sort",
    "category": "Sorting",
    "time_complexity": {
      "best": "O(n)",
      "avg": "O(n^2)",
      "worst": "O(n^2)"
    },
    "space_complexity": "O(1)",
    "code": "\ndef execute(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(0, n-i-1):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n",
    "cpp_code": "\nvoid execute(int arr[], int n) {\n    for (int i = 0; i < n; i++) {\n        for (int j = 0; j < n - i - 1; j++) {\n            if (arr[j] > arr[j+1]) {\n                int temp = arr[j];\n                arr[j] = arr[j+1];\n                arr[j+1] = temp;\n            }\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure bubbleSort(A : list of sortable items)\n    n = length(A)\n    repeat\n        swapped = false\n        for i = 1 to n-1 inclusive do\n            if A[i-1] > A[i] then\n                swap(A[i-1], A[i])\n                swapped = true\n            end if\n        end for\n        n = n - 1\n    until not swapped\nend procedure\n",
    "algorithm_desc": [
      "1. Start at the beginning of the array.",
      "2. Compare the first two elements. If the first is greater than the second, swap them.",
      "3. Move to the next pair and repeat step 2 until the end of the array. (The largest element 'bubbles' to the end).",
      "4. Repeat steps 1-3 for the remaining unsorted elements until no more swaps are needed."
    ]
  },
  {
    "id": "counting-sort",
    "name": "Counting Sort",
    "category": "Linear-Time Sorting",
    "time_complexity": {
      "best": "O(n+k)",
      "avg": "O(n+k)",
      "worst": "O(n+k)"
    },
    "space_complexity": "O(n+k)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    arr = (params.get(\"arr\") if isinstance(params, dict) else params) or [4, 2, 2, 8, 3, 3, 1]\n    if not arr: return\n    max_val = max(arr)\n    count = [0] * (max_val + 1)\n    \n    for i in range(len(arr)):\n        val = arr[i]\n        count[val] += 1\n        \n    for i in range(1, len(count)):\n        count[i] += count[i-1]\n        \n    output = [0] * len(arr)\n    for i in range(len(arr) - 1, -1, -1):\n        val = arr[i]\n        output[count[val] - 1] = val\n        count[val] -= 1\n        \n    for i in range(len(arr)):\n        arr[i] = output[i]\n",
    "cpp_code": "\n#include <vector>\n#include <algorithm>\nusing namespace std;\nvoid execute(int arr[], int n) {\n    if (n == 0) return;\n    int max_val = arr[0];\n    for (int i = 1; i < n; i++) max_val = max(max_val, arr[i]);\n    vector<int> count(max_val + 1, 0);\n    for (int i = 0; i < n; i++) count[arr[i]]++;\n    for (int i = 1; i <= max_val; i++) count[i] += count[i - 1];\n    vector<int> output(n);\n    for (int i = n - 1; i >= 0; i--) {\n        output[count[arr[i]] - 1] = arr[i];\n        count[arr[i]]--;\n    }\n    for (int i = 0; i < n; i++) arr[i] = output[i];\n}\n",
    "pseudocode": "\nprocedure countingSort(A, k)\n    create array C of size k+1 and fill with 0\n    create array B of size length(A)\n    for j = 0 to length(A)-1 do\n        C[A[j]] = C[A[j]] + 1\n    end for\n    for i = 1 to k do\n        C[i] = C[i] + C[i-1]\n    end for\n    for j = length(A)-1 down to 0 do\n        B[C[A[j]]-1] = A[j]\n        C[A[j]] = C[A[j]] - 1\n    end for\n    copy B to A\nend procedure\n",
    "algorithm_desc": [
      "1. Find the maximum element in the array.",
      "2. Initialize an array of length max+1 with all elements 0 to store the count of every element.",
      "3. Store the count of each element at their respective index in count array.",
      "4. Store cumulative sum of the elements of the count array.",
      "5. Find the index of each element of the original array in count array, and place the elements in output array."
    ]
  },
  {
    "id": "radix-sort",
    "name": "Radix Sort",
    "category": "Linear-Time Sorting",
    "time_complexity": {
      "best": "O(nk)",
      "avg": "O(nk)",
      "worst": "O(nk)"
    },
    "space_complexity": "O(n+k)",
    "code": "\ndef counting_sort_for_radix(arr, exp):\n    n = len(arr)\n    output = [0] * n\n    count = [0] * 10\n    \n    for i in range(0, n):\n        index = arr[i] // exp\n        count[index % 10] += 1\n        \n    for i in range(1, 10):\n        count[i] += count[i - 1]\n        \n    i = n - 1\n    while i >= 0:\n        index = arr[i] // exp\n        output[count[index % 10] - 1] = arr[i]\n        count[index % 10] -= 1\n        i -= 1\n        \n    for i in range(0, n):\n        arr[i] = output[i]\n\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    arr = (params.get(\"arr\") if isinstance(params, dict) else params) or [170, 45, 75, 90, 802, 24, 2, 66]\n    if not arr: return\n    max1 = max(arr)\n    exp = 1\n    while max1 // exp > 0:\n        counting_sort_for_radix(arr, exp)\n        exp *= 10\n",
    "cpp_code": "\n#include <vector>\n#include <algorithm>\nusing namespace std;\nvoid countSort(int arr[], int n, int exp) {\n    vector<int> output(n);\n    vector<int> count(10, 0);\n    for (int i = 0; i < n; i++) count[(arr[i] / exp) % 10]++;\n    for (int i = 1; i < 10; i++) count[i] += count[i - 1];\n    for (int i = n - 1; i >= 0; i--) {\n        output[count[(arr[i] / exp) % 10] - 1] = arr[i];\n        count[(arr[i] / exp) % 10]--;\n    }\n    for (int i = 0; i < n; i++) arr[i] = output[i];\n}\nvoid execute(int arr[], int n) {\n    if (n == 0) return;\n    int max_val = arr[0];\n    for (int i = 1; i < n; i++) max_val = max(max_val, arr[i]);\n    for (int exp = 1; max_val / exp > 0; exp *= 10)\n        countSort(arr, n, exp);\n}\n",
    "pseudocode": "\nprocedure radixSort(A, d)\n    for i = 1 to d do\n        use a stable sort to sort array A on digit i\n    end for\nend procedure\n",
    "algorithm_desc": [
      "1. Find the maximum element in the array to know the number of digits.",
      "2. For each digit (from least significant to most significant), sort the array using a stable sort like Counting Sort."
    ]
  },
  {
    "id": "n-queens",
    "name": "N-Queens",
    "category": "Backtracking",
    "time_complexity": {
      "best": "O(N!)",
      "avg": "O(N!)",
      "worst": "O(N!)"
    },
    "space_complexity": "O(N^2)",
    "code": "\ndef is_safe(board, row, col, n):\n    for i in range(n):\n        if board[i][col] == 1:\n            return False\n    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):\n        if board[i][j] == 1:\n            return False\n    for i, j in zip(range(row, -1, -1), range(col, n)):\n        if board[i][j] == 1:\n            return False\n    return True\n\ndef nQueens(board, row, n):\n    if row == n:\n        return True\n    for col in range(n):\n        if is_safe(board, row, col, n):\n            board[row][col] = 1\n            if nQueens(board, row + 1, n):\n                return True\n            board[row][col] = 0\n    return False\n\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    n = params.get(\"n\", 4) if isinstance(params, dict) else 4\n    board = [[0]*n for _ in range(n)]\n    nQueens(board, 0, n)\n",
    "cpp_code": "\n#include <iostream>\n#include <vector>\nusing namespace std;\n\nbool isSafe(const vector<vector<int>>& board, int row, int col, int n) {\n    // Check column\n    for (int i = 0; i < n; i++) {\n        if (board[i][col] == 1) return false;\n    }\n    // Check upper-left diagonal\n    for (int i = row, j = col; i >= 0 && j >= 0; i--, j--) {\n        if (board[i][j] == 1) return false;\n    }\n    // Check upper-right diagonal\n    for (int i = row, j = col; i >= 0 && j < n; i--, j++) {\n        if (board[i][j] == 1) return false;\n    }\n    return true;\n}\n\nbool nQueens(vector<vector<int>>& board, int row, int n) {\n    if (row == n) {\n        return true;\n    }\n    for (int col = 0; col < n; col++) {\n        if (isSafe(board, row, col, n)) {\n            board[row][col] = 1;\n            if (nQueens(board, row + 1, n)) return true;\n            board[row][col] = 0;\n        }\n    }\n    return false;\n}\n",
    "pseudocode": "\nprocedure SolveNQueens(board, col)\n    if col >= N then\n        return true\n    end if\n    for i = 0 to N-1 do\n        if isSafe(board, i, col) then\n            board[i][col] = 1\n            if SolveNQueens(board, col + 1) then\n                return true\n            end if\n            board[i][col] = 0\n        end if\n    end for\n    return false\nend procedure\n",
    "algorithm_desc": [
      "1. Start in the leftmost column.",
      "2. If all queens are placed, return true.",
      "3. Try all rows in the current column. Do following for every tried row:",
      "  a. If the queen can be placed safely in this row, mark this [row, column] as part of the solution and recursively check if placing queen here leads to a solution.",
      "  b. If placing the queen in [row, column] leads to a solution, return true.",
      "  c. If placing queen doesn't lead to a solution, unmark this [row, column] (Backtrack) and go to step (a) to try other rows.",
      "4. If all rows have been tried and nothing worked, return false to trigger backtracking."
    ]
  },
  {
    "id": "sudoku",
    "name": "Sudoku Solver",
    "category": "Backtracking",
    "time_complexity": {
      "best": "O(9^(n*n))",
      "avg": "O(9^(n*n))",
      "worst": "O(9^(n*n))"
    },
    "space_complexity": "O(N^2)",
    "code": "\ndef is_safe(grid, row, col, num):\n    for x in range(9):\n        if grid[row][x] == num:\n            return False\n            \n    for x in range(9):\n        if grid[x][col] == num:\n            return False\n            \n    start_row = row - row % 3\n    start_col = col - col % 3\n    for i in range(3):\n        for j in range(3):\n            if grid[i + start_row][j + start_col] == num:\n                return False\n                \n    return True\n\ndef solve(grid):\n    empty = False\n    for i in range(9):\n        for j in range(9):\n            if grid[i][j] == 0:\n                row = i\n                col = j\n                empty = True\n                break\n        if empty:\n            break\n            \n    if not empty:\n        return True\n        \n    for num in range(1, 10):\n        if is_safe(grid, row, col, num):\n            grid[row][col] = num\n            if solve(grid):\n                return True\n            grid[row][col] = 0\n            \n    return False\n\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    grid = (params.get(\"grid\") if (isinstance(params, dict) and isinstance(params.get(\"grid\"), list)) else None) or [\n        [5,3,4,6,7,8,9,1,2],\n        [6,7,2,1,9,5,3,4,8],\n        [1,9,8,3,4,2,5,6,7],\n        [8,5,9,7,6,1,4,2,3],\n        [4,2,6,8,5,3,7,9,1],\n        [7,1,3,9,2,4,8,5,6],\n        [9,6,1,5,3,7,2,8,4],\n        [2,8,7,4,1,9,6,3,5],\n        [3,4,5,2,8,6,1,7,0]\n    ]\n    solve(grid)\n",
    "cpp_code": "\n#include <vector>\nusing namespace std;\nbool isSafe(vector<vector<int>>& grid, int row, int col, int num) {\n    for (int x = 0; x <= 8; x++)\n        if (grid[row][x] == num) return false;\n    for (int x = 0; x <= 8; x++)\n        if (grid[x][col] == num) return false;\n    int startRow = row - row % 3, startCol = col - col % 3;\n    for (int i = 0; i < 3; i++)\n        for (int j = 0; j < 3; j++)\n            if (grid[i + startRow][j + startCol] == num) return false;\n    return true;\n}\nbool solve(vector<vector<int>>& grid) {\n    int row = -1, col = -1;\n    bool empty = false;\n    for (int i = 0; i < 9; i++) {\n        for (int j = 0; j < 9; j++) {\n            if (grid[i][j] == 0) {\n                row = i; col = j;\n                empty = true;\n                break;\n            }\n        }\n        if (empty) break;\n    }\n    if (!empty) return true;\n    for (int num = 1; num <= 9; num++) {\n        if (isSafe(grid, row, col, num)) {\n            grid[row][col] = num;\n            if (solve(grid)) return true;\n            grid[row][col] = 0;\n        }\n    }\n    return false;\n}\n",
    "pseudocode": "\nprocedure SolveSudoku(grid)\n    if no unassigned cells exist then\n        return true\n    end if\n    row, col = unassigned cell\n    for num = 1 to 9 do\n        if isSafe(grid, row, col, num) then\n            grid[row][col] = num\n            if SolveSudoku(grid) then\n                return true\n            end if\n            grid[row][col] = unassigned\n        end if\n    end for\n    return false\nend procedure\n",
    "algorithm_desc": [
      "1. Find an unassigned cell in the Sudoku grid.",
      "2. If there are no unassigned cells, the puzzle is solved.",
      "3. For the unassigned cell, try all numbers from 1 to 9.",
      "  a. If the number is safe (not present in the same row, column, or 3x3 subgrid), assign it to the cell.",
      "  b. Recursively try to fill the rest of the grid.",
      "  c. If the recursive call succeeds, return true.",
      "  d. If the recursive call fails, unassign the cell (Backtrack) and try the next number.",
      "4. If all numbers from 1 to 9 have been tried and none worked, return false to trigger backtracking."
    ]
  },
  {
    "id": "fractional-knapsack",
    "name": "Fractional Knapsack",
    "category": "Greedy Algorithms",
    "time_complexity": {
      "best": "O(N log N)",
      "avg": "O(N log N)",
      "worst": "O(N log N)"
    },
    "space_complexity": "O(N)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    W = params.get(\"W\", 50)\n    wt = params.get(\"wt\", [10, 20, 30])\n    val = params.get(\"val\", [60, 100, 120])\n    n = len(val)\n    \n    items = []\n    for i in range(n):\n        items.append((val[i] / wt[i], wt[i], val[i], i))\n        \n    items.sort(reverse=True, key=lambda x: x[0])\n    \n    total_val = 0.0\n    arr = [0.0] * n\n    \n    for i in range(n):\n        ratio, weight, value, original_idx = items[i]\n        if W >= weight:\n            W -= weight\n            total_val += value\n            arr[original_idx] = 1.0\n        else:\n            fraction = W / weight\n            total_val += value * fraction\n            arr[original_idx] = fraction\n            W = 0\n            break\n",
    "cpp_code": "\n#include <vector>\n#include <algorithm>\nusing namespace std;\nstruct Item { double ratio; int weight; int value; int id; };\nbool compare(Item a, Item b) { return a.ratio > b.ratio; }\nvoid execute(int W, vector<int> wt, vector<int> val, int n) {\n    vector<Item> items(n);\n    for(int i=0; i<n; i++) items[i] = {(double)val[i]/wt[i], wt[i], val[i], i};\n    sort(items.begin(), items.end(), compare);\n    vector<double> arr(n, 0.0);\n    double total_val = 0.0;\n    for (int i=0; i<n; i++) {\n        if (W >= items[i].weight) {\n            W -= items[i].weight;\n            total_val += items[i].value;\n            arr[items[i].id] = 1.0;\n        } else {\n            arr[items[i].id] = (double)W / items[i].weight;\n            total_val += items[i].value * arr[items[i].id];\n            break;\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure FractionalKnapsack(W, wt, val)\n    sort items by val/wt ratio in descending order\n    total_val = 0\n    for each item in sorted_items do\n        if W >= item.wt then\n            W = W - item.wt\n            total_val = total_val + item.val\n        else\n            total_val = total_val + item.val * (W / item.wt)\n            break\n        end if\n    end for\n    return total_val\nend procedure\n",
    "algorithm_desc": [
      "1. Calculate the ratio (value/weight) for each item.",
      "2. Sort the items in decreasing order of the ratio.",
      "3. Iterate through the sorted items and add them to the knapsack.",
      "  a. If the item fits entirely, add its full value and subtract its weight from the capacity.",
      "  b. If the item doesn't fit entirely, add a fractional part of its value and set capacity to 0.",
      "4. The greedy choice is always picking the item with the highest value-to-weight ratio."
    ]
  },
  {
    "id": "huffman",
    "name": "Huffman Codes",
    "category": "Greedy Algorithms",
    "time_complexity": {
      "best": "O(N log N)",
      "avg": "O(N log N)",
      "worst": "O(N log N)"
    },
    "space_complexity": "O(N)",
    "code": "\nimport heapq\n\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    chars = params.get(\"chars\", [\"a\", \"b\", \"c\", \"d\"])\n    freqs = params.get(\"freqs\", [5, 9, 12, 13])\n    \n    nodes = []\n    graph = {c: {} for c in chars}\n    \n    for i in range(len(chars)):\n        heapq.heappush(nodes, (freqs[i], i, chars[i]))\n        \n    internal_id = len(chars)\n    while len(nodes) > 1:\n        left = heapq.heappop(nodes)\n        right = heapq.heappop(nodes)\n        \n        new_freq = left[0] + right[0]\n        new_id = f\"N{internal_id}\"\n        internal_id += 1\n        \n        graph[new_id] = {left[2]: left[0], right[2]: right[0]}\n        \n        heapq.heappush(nodes, (new_freq, internal_id, new_id))\n",
    "cpp_code": "\n#include <queue>\n#include <vector>\n#include <string>\nusing namespace std;\nstruct Node { int freq; string id; };\nstruct compare { bool operator()(Node a, Node b) { return a.freq > b.freq; } };\nvoid execute(vector<string> chars, vector<int> freqs) {\n    priority_queue<Node, vector<Node>, compare> pq;\n    for(int i=0; i<chars.size(); i++) pq.push({freqs[i], chars[i]});\n    int internal_id = chars.size();\n    while (pq.size() > 1) {\n        Node left = pq.top(); pq.pop();\n        Node right = pq.top(); pq.pop();\n        string new_id = \"N\" + to_string(internal_id++);\n        pq.push({left.freq + right.freq, new_id});\n    }\n}\n",
    "pseudocode": "\nprocedure Huffman(C)\n    n = |C|\n    Q = C\n    for i = 1 to n - 1 do\n        allocate a new node z\n        z.left = x = Extract-Min(Q)\n        z.right = y = Extract-Min(Q)\n        z.freq = x.freq + y.freq\n        Insert(Q, z)\n    end for\n    return Extract-Min(Q)\nend procedure\n",
    "algorithm_desc": [
      "1. Create a leaf node for each unique character and build a min heap of all leaf nodes.",
      "2. Extract two nodes with the minimum frequency from the min heap.",
      "3. Create a new internal node with a frequency equal to the sum of the two nodes' frequencies.",
      "4. Make the first extracted node as its left child and the other extracted node as its right child.",
      "5. Add this node to the min heap.",
      "6. Repeat steps 2-5 until the heap contains only one node. The remaining node is the root node."
    ]
  },
  {
    "id": "bellman-ford",
    "name": "Bellman-Ford",
    "category": "Dynamic Programming",
    "time_complexity": {
      "best": "O(VE)",
      "avg": "O(VE)",
      "worst": "O(VE)"
    },
    "space_complexity": "O(V)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    graph = params.get(\"graph\") if (isinstance(params, dict) and isinstance(params.get(\"graph\"), dict)) else {\"0\": {\"1\": 10, \"2\": 3}, \"1\": {\"2\": 1}, \"2\": {}}\n    start = params.get(\"start\") if (isinstance(params, dict) and isinstance(params.get(\"start\"), str)) else \"0\"\n    nodes = list(graph.keys())\n    \n    dist = {n: float('inf') for n in nodes}\n    dist[start] = 0\n    path = []\n    parent = {start: None}\n    \n    for _ in range(len(nodes) - 1):\n        for u in nodes:\n            for v, w in graph[u].items():\n                if dist[u] != float('inf') and dist[u] + w < dist[v]:\n                    dist[v] = dist[u] + w\n                    parent[v] = u\n                    \n    for u in nodes:\n        for v, w in graph[u].items():\n            if dist[u] != float('inf') and dist[u] + w < dist[v]:\n                pass\n                \n    for n in nodes:\n        if parent.get(n) is not None:\n            path.append((parent[n], n))\n",
    "cpp_code": "\n#include <vector>\n#include <map>\nusing namespace std;\nvoid execute(int V, int start, vector<vector<pair<int,int>>> graph) {\n    vector<int> dist(V, 1e9);\n    dist[start] = 0;\n    for (int i = 0; i < V - 1; i++) {\n        for (int u = 0; u < V; u++) {\n            for (auto edge : graph[u]) {\n                int v = edge.first, w = edge.second;\n                if (dist[u] != 1e9 && dist[u] + w < dist[v])\n                    dist[v] = dist[u] + w;\n            }\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure BellmanFord(G, w, s)\n    Initialize-Single-Source(G, s)\n    for i = 1 to |G.V| - 1 do\n        for each edge (u, v) in G.E do\n            Relax(u, v, w)\n        end for\n    end for\n    for each edge (u, v) in G.E do\n        if v.d > u.d + w(u, v) then\n            return false\n        end if\n    end for\n    return true\nend procedure\n",
    "algorithm_desc": [
      "1. Initialize distance to source as 0 and to all other vertices as infinity.",
      "2. Relax all edges |V| - 1 times. A simple shortest path from src to any other vertex can have at-most |V| - 1 edges.",
      "  a. For every edge u-v with weight w, if dist[v] > dist[u] + w, update dist[v] = dist[u] + w.",
      "3. Check for negative weight cycles.",
      "  a. For every edge u-v with weight w, if dist[v] > dist[u] + w, then a negative weight cycle exists.",
      "  b. If a negative cycle exists, shortest paths are not well-defined."
    ]
  },
  {
    "id": "floyd-warshall",
    "name": "Floyd-Warshall",
    "category": "Dynamic Programming",
    "time_complexity": {
      "best": "O(V^3)",
      "avg": "O(V^3)",
      "worst": "O(V^3)"
    },
    "space_complexity": "O(V^2)",
    "code": "\ndef execute(params):\n    if not isinstance(params, dict): params = {}\n    graph = params.get(\"graph\") if (isinstance(params, dict) and isinstance(params.get(\"graph\"), dict)) else {\"0\": {\"1\": 10, \"2\": 3}, \"1\": {\"2\": 1}, \"2\": {}}\n    nodes = list(graph.keys())\n    n = len(nodes)\n    \n    dist_matrix = [[float('inf')] * n for _ in range(n)]\n    \n    for i in range(n):\n        dist_matrix[i][i] = 0\n        \n    for i in range(n):\n        u = nodes[i]\n        for v, w in graph[u].items():\n            j = nodes.index(v)\n            dist_matrix[i][j] = w\n            \n    for k in range(n):\n        for i in range(n):\n            for j in range(n):\n                if dist_matrix[i][k] != float('inf') and dist_matrix[k][j] != float('inf'):\n                    if dist_matrix[i][k] + dist_matrix[k][j] < dist_matrix[i][j]:\n                        dist_matrix[i][j] = dist_matrix[i][k] + dist_matrix[k][j]\n",
    "cpp_code": "\n#include <vector>\n#include <algorithm>\nusing namespace std;\nvoid execute(int V, vector<vector<int>>& graph) {\n    vector<vector<int>> dist = graph;\n    for (int i = 0; i < V; i++)\n        dist[i][i] = 0;\n        \n    for (int k = 0; k < V; k++) {\n        for (int i = 0; i < V; i++) {\n            for (int j = 0; j < V; j++) {\n                if (dist[i][k] != 1e9 && dist[k][j] != 1e9) {\n                    if (dist[i][k] + dist[k][j] < dist[i][j]) {\n                        dist[i][j] = dist[i][k] + dist[k][j];\n                    }\n                }\n            }\n        }\n    }\n}\n",
    "pseudocode": "\nprocedure FloydWarshall(W)\n    n = W.rows\n    D = W\n    for k = 1 to n do\n        for i = 1 to n do\n            for j = 1 to n do\n                D[i][j] = min(D[i][j], D[i][k] + D[k][j])\n            end for\n        end for\n    end for\n    return D\nend procedure\n",
    "algorithm_desc": [
      "1. Create a 2D matrix representing distances between all pairs of vertices.",
      "2. Initialize the matrix with edge weights for connected vertices and infinity for unconnected vertices.",
      "3. For each vertex k, consider it as an intermediate vertex in the path from i to j.",
      "4. For every pair (i, j), if dist[i][k] + dist[k][j] < dist[i][j], update dist[i][j].",
      "5. After considering all vertices as intermediate vertices, the matrix contains all-pairs shortest paths."
    ]
  },
  {
    "id": "quick-sort",
    "name": "Quick Sort",
    "category": "Divide & Conquer",
    "time_complexity": {
      "best": "O(n log n)",
      "avg": "O(n log n)",
      "worst": "O(n^2)"
    },
    "space_complexity": "O(log N)",
    "code": "\ndef partition(arr, low, high):\n    pivot = arr[high]\n    i = low - 1\n    for j in range(low, high):\n        if arr[j] < pivot:\n            i += 1\n            arr[i], arr[j] = arr[j], arr[i]\n    arr[i+1], arr[high] = arr[high], arr[i+1]\n    return i + 1\n\ndef execute(arr):\n    def quick_sort(arr, low, high):\n        if low < high:\n            pi = partition(arr, low, high)\n            quick_sort(arr, low, pi - 1)\n            quick_sort(arr, pi + 1, high)\n    \n    quick_sort(arr, 0, len(arr) - 1)\n",
    "cpp_code": "\nint partition(int arr[], int low, int high) {\n    int pivot = arr[high];\n    int i = (low - 1);\n    for (int j = low; j <= high - 1; j++) {\n        if (arr[j] < pivot) {\n            i++;\n            int temp = arr[i];\n            arr[i] = arr[j];\n            arr[j] = temp;\n        }\n    }\n    int temp = arr[i + 1];\n    arr[i + 1] = arr[high];\n    arr[high] = temp;\n    return (i + 1);\n}\n\nvoid quickSort(int arr[], int low, int high) {\n    if (low < high) {\n        int pi = partition(arr, low, high);\n        quickSort(arr, low, pi - 1);\n        quickSort(arr, pi + 1, high);\n    }\n}\n\nvoid execute(int arr[], int n) {\n    quickSort(arr, 0, n - 1);\n}\n",
    "pseudocode": "\nprocedure quickSort(A, lo, hi)\n    if lo < hi then\n        p = partition(A, lo, hi)\n        quickSort(A, lo, p - 1)\n        quickSort(A, p + 1, hi)\n    end if\nend procedure\n\nprocedure partition(A, lo, hi)\n    pivot = A[hi]\n    i = lo - 1\n    for j = lo to hi - 1 do\n        if A[j] < pivot then\n            i = i + 1\n            swap A[i] with A[j]\n        end if\n    end for\n    swap A[i + 1] with A[hi]\n    return i + 1\nend procedure\n",
    "algorithm_desc": [
      "1. Pick an element from the array to be the 'pivot' (often the last element).",
      "2. Partition the array: reorder it so that all elements smaller than the pivot come before it, and all elements larger come after it.",
      "3. Recursively apply the above steps to the sub-array of smaller elements and the sub-array of larger elements.",
      "4. The base case of the recursion is arrays of size zero or one, which are always sorted."
    ]
  },
  {
    "id": "merge-sort",
    "name": "Merge Sort",
    "category": "Divide & Conquer",
    "time_complexity": {
      "best": "O(n log n)",
      "avg": "O(n log n)",
      "worst": "O(n log n)"
    },
    "space_complexity": "O(N)",
    "code": "\ndef merge(arr, l, m, r):\n    n1 = m - l + 1\n    n2 = r - m\n    L = [0] * (n1)\n    R = [0] * (n2)\n    for i in range(0, n1):\n        L[i] = arr[l + i]\n    for j in range(0, n2):\n        R[j] = arr[m + 1 + j]\n    i = 0\n    j = 0\n    k = l\n    while i < n1 and j < n2:\n        if L[i] <= R[j]:\n            arr[k] = L[i]\n            i += 1\n        else:\n            arr[k] = R[j]\n            j += 1\n        k += 1\n    while i < n1:\n        arr[k] = L[i]\n        i += 1\n        k += 1\n    while j < n2:\n        arr[k] = R[j]\n        j += 1\n        k += 1\n\ndef execute(arr):\n    def merge_sort(arr, l, r):\n        if l < r:\n            m = l + (r - l) // 2\n            merge_sort(arr, l, m)\n            merge_sort(arr, m + 1, r)\n            merge(arr, l, m, r)\n    \n    merge_sort(arr, 0, len(arr) - 1)\n",
    "cpp_code": "\nvoid merge(int arr[], int l, int m, int r) {\n    int n1 = m - l + 1;\n    int n2 = r - m;\n    int L[n1], R[n2];\n    for (int i = 0; i < n1; i++) L[i] = arr[l + i];\n    for (int j = 0; j < n2; j++) R[j] = arr[m + 1 + j];\n    int i = 0, j = 0, k = l;\n    while (i < n1 && j < n2) {\n        if (L[i] <= R[j]) {\n            arr[k] = L[i];\n            i++;\n        } else {\n            arr[k] = R[j];\n            j++;\n        }\n        k++;\n    }\n    while (i < n1) { arr[k] = L[i]; i++; k++; }\n    while (j < n2) { arr[k] = R[j]; j++; k++; }\n}\n\nvoid mergeSort(int arr[], int l, int r) {\n    if (l < r) {\n        int m = l + (r - l) / 2;\n        mergeSort(arr, l, m);\n        mergeSort(arr, m + 1, r);\n        merge(arr, l, m, r);\n    }\n}\n\nvoid execute(int arr[], int n) {\n    mergeSort(arr, 0, n - 1);\n}\n",
    "pseudocode": "\nprocedure mergeSort(A, lo, hi)\n    if lo < hi then\n        mid = lo + (hi - lo) / 2\n        mergeSort(A, lo, mid)\n        mergeSort(A, mid + 1, hi)\n        merge(A, lo, mid, hi)\n    end if\nend procedure\n\nprocedure merge(A, lo, mid, hi)\n    // Create L and R subarrays\n    // Copy data to L and R\n    // Merge L and R back into A\nend procedure\n",
    "algorithm_desc": [
      "1. Divide the unsorted array into n sub-arrays, each containing one element.",
      "2. Repeatedly merge sub-arrays to produce new sorted sub-arrays.",
      "3. During the merge, compare the elements of the two sub-arrays one by one and place them in sorted order.",
      "4. Continue merging until there is only one sorted array remaining."
    ]
  },
  {
    "id": "insertion-sort",
    "name": "Insertion Sort",
    "category": "Sorting",
    "time_complexity": "O(N^2)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "void insertionSort(vector<int>& arr) {\n    for (int i = 1; i < arr.size(); i++) {\n        int key = arr[i];\n        int j = i - 1;\n        while (j >= 0 && arr[j] > key) {\n            arr[j + 1] = arr[j];\n            j--;\n        }\n        arr[j + 1] = key;\n    }\n}",
    "pseudocode": "for i = 1 to n-1:\n    key = A[i]\n    j = i - 1\n    while j >= 0 and A[j] > key:\n        A[j+1] = A[j]\n        j = j - 1\n    A[j+1] = key",
    "algorithm_desc": [
      "1. Start from the second element (index 1). The first element is trivially sorted.",
      "2. Pick the current element as the 'key'.",
      "3. Compare the key with elements to its left, shifting larger elements one position right.",
      "4. Insert the key into its correct sorted position.",
      "5. Repeat for all remaining elements.",
      "Key Property: In-place, stable, O(n) best case on nearly sorted arrays."
    ]
  },
  {
    "id": "selection-sort",
    "name": "Selection Sort",
    "category": "Sorting",
    "time_complexity": "O(N^2)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "void selectionSort(vector<int>& arr) {\n    for (int i = 0; i < arr.size(); i++) {\n        int min_idx = i;\n        for (int j = i+1; j < arr.size(); j++) {\n            if (arr[j] < arr[min_idx])\n                min_idx = j;\n        }\n        swap(arr[min_idx], arr[i]);\n    }\n}",
    "pseudocode": "for i = 0 to n-1:\n    min_idx = i\n    for j = i+1 to n-1:\n        if A[j] < A[min_idx]:\n            min_idx = j\n    swap A[min_idx] and A[i]",
    "algorithm_desc": [
      "1. Divide the array into a sorted portion (left) and unsorted portion (right).",
      "2. Find the minimum element in the unsorted portion.",
      "3. Swap it with the first element of the unsorted portion.",
      "4. Move the boundary of the sorted portion one element to the right.",
      "5. Repeat until the entire array is sorted.",
      "Key Property: Always makes O(n\u00b2) comparisons regardless of input order. Not stable."
    ]
  },
  {
    "id": "bfs",
    "name": "Breadth-First Search (BFS)",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void BFS(map<string, vector<string>>& graph, string start) {\n    set<string> visited;\n    queue<string> q;\n    visited.insert(start);\n    q.push(start);\n    while (!q.empty()) {\n        string u = q.front();\n        q.pop();\n        for (string v : graph[u]) {\n            if (!visited.count(v)) {\n                visited.insert(v);\n                q.push(v);\n            }\n        }\n    }\n}",
    "pseudocode": "Q = new Queue()\nQ.enqueue(start)\nvisited.add(start)\nwhile Q is not empty:\n    u = Q.dequeue()\n    for each neighbor v of u:\n        if v is not in visited:\n            visited.add(v)\n            Q.enqueue(v)",
    "algorithm_desc": [
      "1. Start from a source node. Mark it as visited and enqueue it.",
      "2. While the queue is not empty:",
      "  a. Dequeue a node u from the front of the queue.",
      "  b. For each neighbor v of u that has not been visited:",
      "    - Mark v as visited and enqueue v.",
      "3. BFS explores all nodes at distance d before distance d+1 (level-order traversal).",
      "Key Property: Finds the shortest path in unweighted graphs. O(V + E) time."
    ]
  },
  {
    "id": "dfs",
    "name": "Depth-First Search (DFS)",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void DFSVisit(map<string, vector<string>>& graph, string u, set<string>& visited) {\n    visited.insert(u);\n    for (string v : graph[u]) {\n        if (!visited.count(v)) {\n            DFSVisit(graph, v, visited);\n        }\n    }\n}\n\nvoid DFS(map<string, vector<string>>& graph, string start) {\n    set<string> visited;\n    DFSVisit(graph, start, visited);\n}",
    "pseudocode": "DFS_Visit(u):\n    visited.add(u)\n    for each neighbor v of u:\n        if v is not in visited:\n            DFS_Visit(v)\n\nDFS(start):\n    DFS_Visit(start)",
    "algorithm_desc": [
      "1. Start from a source node. Mark it as visited.",
      "2. Recursively visit each unvisited neighbor of the current node.",
      "3. Backtrack when a node has no unvisited neighbors.",
      "4. DFS goes as deep as possible before exploring siblings.",
      "Key Property: Useful for cycle detection, topological sorting, and connected components. O(V + E) time."
    ]
  },
  {
    "id": "pre-order-traversal",
    "name": "Pre-Order Traversal",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void PreOrderVisit(map<string, vector<string>>& graph, string u, set<string>& visited, vector<string>& path) {\n    visited.insert(u);\n    path.push_back(u); // Visit Root first\n    for (string v : graph[u]) {\n        if (!visited.count(v)) {\n            PreOrderVisit(graph, v, visited, path);\n        }\n    }\n}\n\nvoid PreOrder(map<string, vector<string>>& graph, string start) {\n    set<string> visited;\n    vector<string> path;\n    PreOrderVisit(graph, start, visited, path);\n}",
    "pseudocode": "PreOrder_Visit(u):\n    visited.add(u)\n    path.append(u)    // Visit root first\n    for each neighbor v of u:\n        if v is not in visited:\n            PreOrder_Visit(v)\n\nPreOrder(start):\n    PreOrder_Visit(start)",
    "algorithm_desc": [
      "1. Start at the root/source node. Mark it as visited and process it first (Root).",
      "2. For each unvisited neighbor/child, recursively perform Pre-Order traversal.",
      "3. Order of execution: Root -> Left Subtree -> Right Subtree.",
      "4. Used for tree cloning, prefix expression evaluation, and hierarchical tree serialization.",
      "Key Property: Node u is processed BEFORE exploring any of its children. O(V + E) time."
    ]
  },
  {
    "id": "in-order-traversal",
    "name": "In-Order Traversal",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void InOrderVisit(map<string, vector<string>>& graph, string u, set<string>& visited, vector<string>& path) {\n    visited.insert(u);\n    vector<string> neighbors;\n    for (string v : graph[u]) {\n        if (!visited.count(v)) neighbors.push_back(v);\n    }\n    int mid = neighbors.size() / 2;\n    for (int i = 0; i < mid; i++) {\n        InOrderVisit(graph, neighbors[i], visited, path);\n    }\n    path.push_back(u); // Visit current node in between left and right children\n    for (int i = mid; i < neighbors.size(); i++) {\n        InOrderVisit(graph, neighbors[i], visited, path);\n    }\n}\n\nvoid InOrder(map<string, vector<string>>& graph, string start) {\n    set<string> visited;\n    vector<string> path;\n    InOrderVisit(graph, start, visited, path);\n}",
    "pseudocode": "InOrder_Visit(u):\n    visited.add(u)\n    children = unvisited neighbors of u\n    mid = length(children) / 2\n    for i = 0 to mid - 1:\n        InOrder_Visit(children[i])\n    path.append(u)     // Visit current node in between\n    for i = mid to length(children) - 1:\n        InOrder_Visit(children[i])\n\nInOrder(start):\n    InOrder_Visit(start)",
    "algorithm_desc": [
      "1. Recursively visit the left subtree / first half of child branches.",
      "2. Process / visit the current node u (Root).",
      "3. Recursively visit the right subtree / second half of child branches.",
      "4. Order of execution: Left Subtree -> Root -> Right Subtree.",
      "Key Property: On Binary Search Trees (BST), visits nodes in sorted non-decreasing order. O(V + E) time."
    ]
  },
  {
    "id": "post-order-traversal",
    "name": "Post-Order Traversal",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void PostOrderVisit(map<string, vector<string>>& graph, string u, set<string>& visited, vector<string>& path) {\n    visited.insert(u);\n    for (string v : graph[u]) {\n        if (!visited.count(v)) {\n            PostOrderVisit(graph, v, visited, path);\n        }\n    }\n    path.push_back(u); // Visit current node AFTER all children are explored\n}\n\nvoid PostOrder(map<string, vector<string>>& graph, string start) {\n    set<string> visited;\n    vector<string> path;\n    PostOrderVisit(graph, start, visited, path);\n}",
    "pseudocode": "PostOrder_Visit(u):\n    visited.add(u)\n    for each neighbor v of u:\n        if v is not in visited:\n            PostOrder_Visit(v)\n    path.append(u)    // Visit root AFTER exploring all children\n\nPostOrder(start):\n    PostOrder_Visit(start)",
    "algorithm_desc": [
      "1. Recursively visit all child subtrees (left to right) first.",
      "2. Process / visit current node u ONLY AFTER all descendants have been explored.",
      "3. Order of execution: Left Subtree -> Right Subtree -> Root.",
      "4. Used for bottom-up operations like tree deletion, postfix math expression evaluation, and directory size calculations.",
      "Key Property: Bottom-up processing guarantees children are evaluated before parents. O(V + E) time."
    ]
  },
  {
    "id": "naive-string-matching",
    "name": "Naive String Matching",
    "category": "String Matching",
    "time_complexity": "O(N * M)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "int naiveMatch(string text, string pattern) {\n    int n = text.length(), m = pattern.length();\n    for (int i = 0; i <= n - m; i++) {\n        bool match = true;\n        for (int j = 0; j < m; j++) {\n            if (text[i + j] != pattern[j]) {\n                match = false; break;\n            }\n        }\n        if (match) return i;\n    }\n    return -1;\n}",
    "pseudocode": "for i = 0 to n - m:\n    match = true\n    for j = 0 to m - 1:\n        if text[i+j] != pattern[j]:\n            match = false\n            break\n    if match: return i\nreturn -1",
    "algorithm_desc": [
      "1. Slide the pattern over the text one position at a time.",
      "2. For each position i in the text (from 0 to n-m):",
      "  a. Compare the pattern with the substring text[i..i+m-1] character by character.",
      "  b. If all characters match, report a match at position i.",
      "  c. If any character mismatches, move to the next position.",
      "3. Time Complexity: O((n-m+1) * m) in the worst case."
    ]
  },
  {
    "id": "topological-sort",
    "name": "Topological Sort",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void dfs(string u, map<string, vector<string>>& graph, set<string>& visited, vector<string>& stack) {\n    visited.insert(u);\n    for (string v : graph[u]) {\n        if (!visited.count(v)) dfs(v, graph, visited, stack);\n    }\n    stack.push_back(u);\n}\n\nvector<string> topSort(map<string, vector<string>> graph) {\n    set<string> visited;\n    vector<string> stack;\n    for (auto const& [node, edges] : graph) {\n        if (!visited.count(node)) dfs(node, graph, visited, stack);\n    }\n    reverse(stack.begin(), stack.end());\n    return stack;\n}",
    "pseudocode": "dfs(u):\n    visited.add(u)\n    for each neighbor v of u:\n        if v not in visited: dfs(v)\n    stack.push(u)\n\ntopSort():\n    for each vertex v:\n        if v not in visited: dfs(v)\n    return stack.reverse()",
    "algorithm_desc": [
      "1. Only applicable to Directed Acyclic Graphs (DAGs).",
      "2. Perform DFS from each unvisited vertex.",
      "3. After all descendants of a vertex are fully explored (DFS post-order), push it onto a stack.",
      "4. Pop all vertices from the stack to get the topological order.",
      "Key Property: For every directed edge u \u2192 v, u appears before v in the ordering. O(V + E) time."
    ]
  },
  {
    "id": "coin-change",
    "name": "Coin Change",
    "category": "Dynamic Programming",
    "time_complexity": "O(amount * coins)",
    "space_complexity": "O(amount)",
    "code": "",
    "cpp_code": "int coinChange(vector<int>& coins, int amount) {\n    vector<int> dp(amount + 1, INT_MAX);\n    dp[0] = 0;\n    for (int i = 1; i <= amount; i++) {\n        for (int coin : coins) {\n            if (i - coin >= 0 && dp[i - coin] != INT_MAX) {\n                dp[i] = min(dp[i], dp[i - coin] + 1);\n            }\n        }\n    }\n    return dp[amount] == INT_MAX ? -1 : dp[amount];\n}",
    "pseudocode": "dp = array of size (amount + 1) filled with Infinity\ndp[0] = 0\nfor i = 1 to amount:\n    for each coin in coins:\n        if i - coin >= 0:\n            dp[i] = min(dp[i], dp[i - coin] + 1)\nreturn dp[amount]",
    "algorithm_desc": [
      "1. Create a DP table dp[0..amount] where dp[i] = minimum coins needed to make amount i.",
      "2. Initialize dp[0] = 0 (zero coins needed for amount 0), all others = infinity.",
      "3. For each amount i from 1 to target:",
      "  a. For each coin denomination c:",
      "    - If c <= i, then dp[i] = min(dp[i], dp[i - c] + 1).",
      "4. dp[amount] gives the answer. If dp[amount] = infinity, no solution exists.",
      "Key Property: Bottom-up DP. O(amount \u00d7 number_of_coins) time."
    ]
  },
  {
    "id": "heap-sort",
    "name": "Heap Sort",
    "category": "Sorting",
    "time_complexity": "O(N log N)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "void heapify(vector<int>& arr, int n, int i) {\n    int largest = i, l = 2*i+1, r = 2*i+2;\n    if (l < n && arr[l] > arr[largest]) largest = l;\n    if (r < n && arr[r] > arr[largest]) largest = r;\n    if (largest != i) {\n        swap(arr[i], arr[largest]);\n        heapify(arr, n, largest);\n    }\n}\nvoid heapSort(vector<int>& arr) {\n    int n = arr.size();\n    for (int i = n/2 - 1; i >= 0; i--) heapify(arr, n, i);\n    for (int i = n-1; i > 0; i--) {\n        swap(arr[0], arr[i]);\n        heapify(arr, i, 0);\n    }\n}",
    "pseudocode": "function heapify(A, n, i):\n    largest = i\n    left = 2*i + 1\n    right = 2*i + 2\n    if left < n and A[left] > A[largest]: largest = left\n    if right < n and A[right] > A[largest]: largest = right\n    if largest != i:\n        swap(A[i], A[largest])\n        heapify(A, n, largest)\n\nfor i = n/2 - 1 down to 0: heapify(A, n, i)\nfor i = n-1 down to 1:\n    swap(A[0], A[i])\n    heapify(A, i, 0)",
    "algorithm_desc": [
      "1. Build a max-heap from the input array (heapify all non-leaf nodes bottom-up).",
      "2. The root of the heap is the maximum element.",
      "3. Swap the root with the last element of the heap, reducing heap size by 1.",
      "4. Restore the max-heap property by calling heapify on the root.",
      "5. Repeat steps 3-4 until the heap size is 1.",
      "Key Property: In-place, O(n log n) in all cases, but not stable."
    ]
  },
  {
    "id": "edit-distance",
    "name": "Edit Distance",
    "category": "Dynamic Programming",
    "time_complexity": "O(N * M)",
    "space_complexity": "O(N * M)",
    "code": "",
    "cpp_code": "int minDistance(string word1, string word2) {\n    int m = word1.size(), n = word2.size();\n    vector<vector<int>> dp(m + 1, vector<int>(n + 1));\n    for (int i = 0; i <= m; i++) {\n        for (int j = 0; j <= n; j++) {\n            if (i == 0) dp[i][j] = j;\n            else if (j == 0) dp[i][j] = i;\n            else if (word1[i-1] == word2[j-1]) dp[i][j] = dp[i-1][j-1];\n            else dp[i][j] = 1 + min({dp[i][j-1], dp[i-1][j], dp[i-1][j-1]});\n        }\n    }\n    return dp[m][n];\n}",
    "pseudocode": "for i = 0 to m:\n    for j = 0 to n:\n        if i == 0: dp[i][j] = j\n        else if j == 0: dp[i][j] = i\n        else if word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1]\n        else: dp[i][j] = 1 + min(dp[i][j-1], dp[i-1][j], dp[i-1][j-1])\nreturn dp[m][n]",
    "algorithm_desc": [
      "1. Create a DP table dp[i][j] = minimum edits to convert word1[0..i-1] to word2[0..j-1].",
      "2. Base cases: dp[i][0] = i (delete all), dp[0][j] = j (insert all).",
      "3. For each cell dp[i][j]:",
      "  a. If word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1] (no edit needed).",
      "  b. Otherwise: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) \u2014 choose the cheapest among delete, insert, or replace.",
      "Key Property: Classic DP problem. O(m \u00d7 n) time and space."
    ]
  },
  {
    "id": "longest-increasing-subsequence",
    "name": "Longest Increasing Subsequence",
    "category": "Dynamic Programming",
    "time_complexity": "O(N^2)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "int lengthOfLIS(vector<int>& arr) {\n    if (arr.empty()) return 0;\n    vector<int> dp(arr.size(), 1);\n    int res = 1;\n    for (int i = 1; i < arr.size(); i++) {\n        for (int j = 0; j < i; j++) {\n            if (arr[i] > arr[j]) dp[i] = max(dp[i], dp[j] + 1);\n        }\n        res = max(res, dp[i]);\n    }\n    return res;\n}",
    "pseudocode": "dp = array of ones of size n\nfor i = 1 to n-1:\n    for j = 0 to i-1:\n        if arr[i] > arr[j]:\n            dp[i] = max(dp[i], dp[j] + 1)\nreturn max(dp)",
    "algorithm_desc": [
      "1. Create a DP array dp[i] = length of the longest increasing subsequence ending at index i.",
      "2. Initialize all dp[i] = 1 (each element is a subsequence of length 1).",
      "3. For each element i, check all previous elements j < i:",
      "  a. If arr[j] < arr[i], then dp[i] = max(dp[i], dp[j] + 1).",
      "4. The answer is max(dp[0..n-1]).",
      "Key Property: O(n\u00b2) DP approach. Can be optimized to O(n log n) using binary search with patience sorting."
    ]
  },
  {
    "id": "activity-selection",
    "name": "Activity Selection",
    "category": "Greedy Algorithms",
    "time_complexity": "O(N log N)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "int activitySelection(vector<int> start, vector<int> finish) {\n    vector<pair<int, int>> activities;\n    for(int i=0; i<start.size(); i++) activities.push_back({finish[i], start[i]});\n    sort(activities.begin(), activities.end());\n    int count = 1, last_finish = activities[0].first;\n    for (int i = 1; i < activities.size(); i++) {\n        if (activities[i].second >= last_finish) {\n            count++;\n            last_finish = activities[i].first;\n        }\n    }\n    return count;\n}",
    "pseudocode": "Sort activities by finish time\ncount = 1, last_finish = finish[0]\nfor i = 1 to n-1:\n    if start[i] >= last_finish:\n        count++\n        last_finish = finish[i]\nreturn count",
    "algorithm_desc": [
      "1. Sort activities by their finish times in ascending order.",
      "2. Select the first activity (earliest finish time).",
      "3. For each remaining activity:",
      "  a. If its start time >= the finish time of the last selected activity, select it.",
      "  b. Otherwise, skip it.",
      "4. The greedy choice of earliest finish time guarantees the maximum number of non-overlapping activities.",
      "Key Property: O(n log n) time (dominated by sorting). Classic greedy algorithm."
    ]
  },
  {
    "id": "kmp-string-matching",
    "name": "KMP String Matching",
    "category": "String Matching",
    "time_complexity": "O(N + M)",
    "space_complexity": "O(M)",
    "code": "",
    "cpp_code": "int kmpMatch(string text, string pattern) {\n    int n = text.length(), m = pattern.length();\n    vector<int> lps(m, 0);\n    for (int i = 1, len = 0; i < m; ) {\n        if (pattern[i] == pattern[len]) lps[i++] = ++len;\n        else if (len > 0) len = lps[len - 1];\n        else lps[i++] = 0;\n    }\n    for (int i = 0, j = 0; i < n; ) {\n        if (pattern[j] == text[i]) { i++; j++; }\n        if (j == m) return i - j;\n        else if (i < n && pattern[j] != text[i]) {\n            if (j > 0) j = lps[j - 1];\n            else i++;\n        }\n    }\n    return -1;\n}",
    "pseudocode": "Compute LPS array for pattern\nj = 0\nfor i = 0 to n-1:\n    while j > 0 and text[i] != pattern[j]: j = LPS[j-1]\n    if text[i] == pattern[j]: j++\n    if j == m: return i - m + 1\nreturn -1",
    "algorithm_desc": [
      "1. Preprocess the pattern to build a failure function (LPS array) that tracks the longest proper prefix which is also a suffix.",
      "2. Use the LPS array to skip redundant comparisons when a mismatch occurs.",
      "3. Traverse the text with pointer i and pattern with pointer j:",
      "  a. If text[i] == pattern[j], advance both pointers.",
      "  b. If j == m (full match), record the match and set j = LPS[j-1].",
      "  c. If mismatch and j > 0, set j = LPS[j-1] (skip ahead using failure function).",
      "  d. If mismatch and j == 0, advance i only.",
      "Key Property: O(n + m) time \u2014 never re-examines text characters."
    ]
  },
  {
    "id": "subset-sum",
    "name": "Subset Sum",
    "category": "Dynamic Programming",
    "time_complexity": "O(N * sum)",
    "space_complexity": "O(N * sum)",
    "code": "",
    "cpp_code": "bool isSubsetSum(vector<int> arr, int n, int sum) {\n    vector<vector<bool>> dp(n + 1, vector<bool>(sum + 1, false));\n    for (int i = 0; i <= n; i++) dp[i][0] = true;\n    for (int i = 1; i <= n; i++) {\n        for (int j = 1; j <= sum; j++) {\n            if (j < arr[i - 1]) dp[i][j] = dp[i - 1][j];\n            else dp[i][j] = dp[i - 1][j] || dp[i - 1][j - arr[i - 1]];\n        }\n    }\n    return dp[n][sum];\n}",
    "pseudocode": "dp[i][j] = true if sum j can be formed using first i elements\nfor i = 0 to n: dp[i][0] = true\nfor i = 1 to n:\n    for j = 1 to target_sum:\n        if j < arr[i-1]: dp[i][j] = dp[i-1][j]\n        else: dp[i][j] = dp[i-1][j] or dp[i-1][j - arr[i-1]]\nreturn dp[n][target_sum]",
    "algorithm_desc": [
      "1. Create a DP table dp[i][j] = true if a subset of the first i elements sums to j.",
      "2. Base case: dp[i][0] = true (empty subset sums to 0).",
      "3. For each element i and each sum j:",
      "  a. Exclude element i: dp[i][j] = dp[i-1][j].",
      "  b. Include element i (if arr[i-1] <= j): dp[i][j] = dp[i][j] OR dp[i-1][j - arr[i-1]].",
      "4. dp[n][target_sum] gives the answer.",
      "Key Property: Pseudo-polynomial O(n \u00d7 target_sum) time. NP-complete in general."
    ]
  },
  {
    "id": "rabin-karp",
    "name": "Rabin-Karp String Matching",
    "category": "String Matching",
    "time_complexity": "O(N + M)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "int rabinKarp(string text, string pattern) {\n    int n = text.length(), m = pattern.length();\n    int d = 256, q = 101, h = 1, p = 0, t = 0;\n    for (int i = 0; i < m - 1; i++) h = (h * d) % q;\n    for (int i = 0; i < m; i++) {\n        p = (d * p + pattern[i]) % q;\n        t = (d * t + text[i]) % q;\n    }\n    for (int i = 0; i <= n - m; i++) {\n        if (p == t) {\n            bool match = true;\n            for (int j = 0; j < m; j++) {\n                if (text[i+j] != pattern[j]) { match = false; break; }\n            }\n            if (match) return i;\n        }\n        if (i < n - m) {\n            t = (d * (t - text[i] * h) + text[i + m]) % q;\n            if (t < 0) t += q;\n        }\n    }\n    return -1;\n}",
    "pseudocode": "Compute hash for pattern and first window of text\nfor i = 0 to n - m:\n    if pattern_hash == text_hash:\n        if text[i..i+m-1] == pattern: return i\n    if i < n - m:\n        update text_hash to next window\nreturn -1",
    "algorithm_desc": [
      "1. Compute the hash value of the pattern and the first window of the text.",
      "2. Slide the window over the text one character at a time:",
      "  a. If the hash values match, verify by comparing characters one by one (to handle hash collisions).",
      "  b. If confirmed, report a match.",
      "3. Compute the hash of the next window using a rolling hash to avoid recomputation: O(1) per slide.",
      "Key Property: O(n + m) average time, O(nm) worst case due to hash collisions. Excellent for multi-pattern search."
    ]
  },
  {
    "id": "disjoint-set",
    "name": "Disjoint Set (Union-Find)",
    "category": "Advanced Data Structures",
    "time_complexity": "O(\u03b1(N))",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "int find(int i, vector<int>& parent) {\n    if (parent[i] == i) return i;\n    return parent[i] = find(parent[i], parent);\n}\nvoid unionSet(int i, int j, vector<int>& parent, vector<int>& rank) {\n    int root_i = find(i, parent), root_j = find(j, parent);\n    if (root_i != root_j) {\n        if (rank[root_i] < rank[root_j]) parent[root_i] = root_j;\n        else if (rank[root_i] > rank[root_j]) parent[root_j] = root_i;\n        else { parent[root_j] = root_i; rank[root_i]++; }\n    }\n}",
    "pseudocode": "Find(i):\n    if parent[i] == i: return i\n    parent[i] = Find(parent[i])\n    return parent[i]\n\nUnion(i, j):\n    root_i = Find(i)\n    root_j = Find(j)\n    if rank[root_i] < rank[root_j]: parent[root_i] = root_j\n    else if rank[root_i] > rank[root_j]: parent[root_j] = root_i\n    else: parent[root_j] = root_i; rank[root_i]++",
    "algorithm_desc": [
      "1. Union-Find data structure. Each element starts as its own set (parent[i] = i).",
      "2. Find(x): Follow parent pointers to the root. Apply path compression: make every node point directly to the root.",
      "3. Union(x, y): Merge the sets containing x and y. Use union by rank: attach the shorter tree under the taller tree.",
      "4. With both optimizations, amortized time per operation is nearly O(1) \u2014 specifically O(\u03b1(n)), the inverse Ackermann function.",
      "Key Property: Essential for Kruskal's MST and connectivity queries."
    ]
  },
  {
    "id": "graph-coloring",
    "name": "M-Coloring Problem",
    "category": "Backtracking",
    "time_complexity": "O(M^V)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "bool isSafe(int v, vector<vector<int>>& graph, vector<int>& color, int c) {\n    for (int neighbor : graph[v]) {\n        if (color[neighbor] == c) return false;\n    }\n    return true;\n}\nbool graphColoringUtil(vector<vector<int>>& graph, int m, vector<int>& color, int v) {\n    if (v == graph.size()) return true;\n    for (int c = 1; c <= m; c++) {\n        if (isSafe(v, graph, color, c)) {\n            color[v] = c;\n            if (graphColoringUtil(graph, m, color, v + 1)) return true;\n            color[v] = 0;\n        }\n    }\n    return false;\n}",
    "pseudocode": "is_safe(v, c):\n    for each neighbor of v:\n        if color[neighbor] == c: return false\n    return true\n\nsolve(v_idx):\n    if v_idx == V: return true\n    v = nodes[v_idx]\n    for c = 1 to m:\n        if is_safe(v, c):\n            color[v] = c\n            if solve(v_idx + 1): return true\n            color[v] = 0\n    return false",
    "algorithm_desc": [
      "1. Try to color each vertex with one of m colors such that no two adjacent vertices share the same color.",
      "2. For each uncolored vertex, try colors 1 through m:",
      "  a. Check if the color is safe (no adjacent vertex has the same color).",
      "  b. If safe, assign the color and recursively color the next vertex.",
      "  c. If the recursive call fails, backtrack and try the next color.",
      "3. If no color works for a vertex, backtrack to the previous vertex.",
      "Key Property: NP-complete for general graphs. Backtracking explores all possibilities."
    ]
  },
  {
    "id": "strongly-connected-components",
    "name": "Strongly Connected Components",
    "category": "Graphs",
    "time_complexity": "O(V+E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void dfs(int v, vector<vector<int>>& graph, vector<bool>& visited, stack<int>& Stack) {\n    visited[v] = true;\n    for (int neighbor : graph[v]) {\n        if (!visited[neighbor]) dfs(neighbor, graph, visited, Stack);\n    }\n    Stack.push(v);\n}\n\nvoid dfsRev(int v, vector<vector<int>>& rev_graph, vector<bool>& visited) {\n    visited[v] = true;\n    for (int neighbor : rev_graph[v]) {\n        if (!visited[neighbor]) dfsRev(neighbor, rev_graph, visited);\n    }\n}\n\nint kosarajuSCC(int V, vector<vector<int>>& graph) {\n    stack<int> Stack;\n    vector<bool> visited(V, false);\n    for (int i = 0; i < V; i++) {\n        if (!visited[i]) dfs(i, graph, visited, Stack);\n    }\n    vector<vector<int>> rev_graph(V);\n    for (int v = 0; v < V; v++) {\n        for (int neighbor : graph[v]) rev_graph[neighbor].push_back(v);\n    }\n    fill(visited.begin(), visited.end(), false);\n    int count = 0;\n    while (!Stack.empty()) {\n        int v = Stack.top(); Stack.pop();\n        if (!visited[v]) {\n            dfsRev(v, rev_graph, visited);\n            count++;\n        }\n    }\n    return count;\n}",
    "pseudocode": "1. Perform DFS on graph and push nodes to stack by finish time\n2. Reverse all edges in the graph\n3. While stack is not empty:\n    v = stack.pop()\n    if v not visited:\n        DFS on reversed graph starting from v\n        Output all reachable nodes as one SCC",
    "algorithm_desc": [
      "1. Kosaraju's Algorithm: Perform DFS on the original graph, recording finish times.",
      "2. Create the transpose (reversed) graph.",
      "3. Process vertices in decreasing order of finish time, performing DFS on the transpose graph.",
      "4. Each DFS tree in step 3 forms one Strongly Connected Component (SCC).",
      "Key Property: A maximal set of vertices where every vertex is reachable from every other vertex. O(V + E) time."
    ]
  },
  {
    "id": "fenwick-tree",
    "name": "Fenwick Tree (Binary Indexed Tree)",
    "category": "Advanced Data Structures",
    "time_complexity": "O(log N)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "void update(int i, int delta, vector<int>& bit, int n) {\n    for (i++; i <= n; i += i & (-i)) bit[i] += delta;\n}\nint query(int i, vector<int>& bit) {\n    int sum = 0;\n    for (i++; i > 0; i -= i & (-i)) sum += bit[i];\n    return sum;\n}",
    "pseudocode": "Update(i, delta):\n    while i <= n:\n        bit[i] += delta\n        i += i & (-i)\nQuery(i):\n    sum = 0\n    while i > 0:\n        sum += bit[i]\n        i -= i & (-i)\n    return sum",
    "algorithm_desc": [
      "1. Also known as Binary Indexed Tree (BIT). Supports prefix sum queries and point updates in O(log n).",
      "2. Build: For each index i, store the sum of a specific range of elements determined by the lowest set bit of i.",
      "3. Update(i, delta): Add delta to index i, then propagate to all ancestors: i += i & (-i).",
      "4. Query(i): Compute prefix sum from 1 to i by accumulating: sum += tree[i], i -= i & (-i).",
      "5. Range query [l, r] = Query(r) - Query(l-1).",
      "Key Property: O(n) build time, O(log n) per query/update. Simpler than segment trees."
    ]
  },
  {
    "id": "segment-tree",
    "name": "Segment Tree",
    "category": "Advanced Data Structures",
    "time_complexity": "O(log N)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "void build(vector<int>& arr, vector<int>& tree, int n) {\n    for (int i=0; i<n; i++) tree[n+i] = arr[i];\n    for (int i=n-1; i>0; --i) tree[i] = tree[i<<1] + tree[i<<1 | 1];\n}\nvoid update(int p, int value, vector<int>& tree, int n) {\n    for (tree[p += n] = value; p > 1; p >>= 1) tree[p>>1] = tree[p] + tree[p^1];\n}\nint query(int l, int r, vector<int>& tree, int n) {\n    int res = 0;\n    for (l += n, r += n; l < r; l >>= 1, r >>= 1) {\n        if (l&1) res += tree[l++];\n        if (r&1) res += tree[--r];\n    }\n    return res;\n}",
    "pseudocode": "Build(arr, tree, n):\n    for i=0 to n-1: tree[n+i] = arr[i]\n    for i=n-1 down to 1: tree[i] = tree[2*i] + tree[2*i+1]\nUpdate(p, value):\n    tree[p+n] = value\n    p = p + n\n    while p > 1:\n        tree[p/2] = tree[p] + tree[p^1]\n        p = p/2",
    "algorithm_desc": [
      "1. A binary tree where each leaf represents an array element, and internal nodes store aggregate values (sum, min, max).",
      "2. Build: Recursively divide the array into halves; each node stores the aggregate of its range.",
      "3. Query(l, r): Traverse the tree, combining results from nodes whose ranges overlap [l, r].",
      "4. Update(i, val): Update the leaf node, then propagate changes up to the root.",
      "Key Property: O(n) build, O(log n) query and update. Supports range queries and point/range updates."
    ]
  },
  {
    "id": "ford-fulkerson",
    "name": "Ford-Fulkerson (Max Flow)",
    "category": "Maximum Flow",
    "time_complexity": "O(E * max_flow)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "int dfs(int u, int min_cap, int sink, vector<vector<int>>& residual, vector<bool>& visited) {\n    if (u == sink) return min_cap;\n    visited[u] = true;\n    for (int v = 0; v < residual.size(); v++) {\n        if (residual[u][v] > 0 && !visited[v]) {\n            int flow = dfs(v, min(min_cap, residual[u][v]), sink, residual, visited);\n            if (flow > 0) {\n                residual[u][v] -= flow;\n                residual[v][u] += flow;\n                return flow;\n            }\n        }\n    }\n    return 0;\n}\nint fordFulkerson(vector<vector<int>>& graph, int source, int sink) {\n    vector<vector<int>> residual = graph;\n    int max_flow = 0;\n    while (true) {\n        vector<bool> visited(graph.size(), false);\n        int flow = dfs(source, INT_MAX, sink, residual, visited);\n        if (flow == 0) break;\n        max_flow += flow;\n    }\n    return max_flow;\n}",
    "pseudocode": "MaxFlow = 0\nWhile there is an augmenting path from source to sink in residual graph:\n    Find bottleneck capacity along path\n    MaxFlow += bottleneck\n    For each edge (u,v) in path:\n        residual[u][v] -= bottleneck\n        residual[v][u] += bottleneck\nReturn MaxFlow",
    "algorithm_desc": [
      "1. Initialize residual graph as a copy of the original capacity graph. Set max_flow = 0.",
      "2. While there exists an augmenting path from source to sink in the residual graph (found via BFS or DFS):",
      "  a. Find the bottleneck (minimum residual capacity) along the path.",
      "  b. For each edge (u, v) on the path: decrease residual[u][v] by bottleneck, increase residual[v][u] by bottleneck.",
      "  c. Add the bottleneck to max_flow.",
      "3. When no augmenting path exists, max_flow is the maximum flow.",
      "Key Property: O(E \u00d7 max_flow) time. Terminates for integer capacities."
    ]
  },
  {
    "id": "edmonds-karp",
    "name": "Edmonds-Karp (Max Flow)",
    "category": "Maximum Flow",
    "time_complexity": "O(V * E^2)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "bool bfs(vector<vector<int>>& residual, int source, int sink, vector<int>& parent) {\n    fill(parent.begin(), parent.end(), -1);\n    parent[source] = -2;\n    queue<pair<int, int>> q;\n    q.push({source, INT_MAX});\n    while (!q.empty()) {\n        int u = q.front().first; int flow = q.front().second; q.pop();\n        for (int v = 0; v < residual.size(); v++) {\n            if (parent[v] == -1 && residual[u][v] > 0) {\n                parent[v] = u;\n                int new_flow = min(flow, residual[u][v]);\n                if (v == sink) return true;\n                q.push({v, new_flow});\n            }\n        }\n    }\n    return false;\n}\nint edmondsKarp(vector<vector<int>>& graph, int source, int sink) {\n    vector<vector<int>> residual = graph;\n    int max_flow = 0;\n    vector<int> parent(graph.size());\n    while (bfs(residual, source, sink, parent)) {\n        int path_flow = INT_MAX;\n        for (int v = sink; v != source; v = parent[v]) path_flow = min(path_flow, residual[parent[v]][v]);\n        for (int v = sink; v != source; v = parent[v]) {\n            int u = parent[v];\n            residual[u][v] -= path_flow;\n            residual[v][u] += path_flow;\n        }\n        max_flow += path_flow;\n    }\n    return max_flow;\n}",
    "pseudocode": "MaxFlow = 0\nWhile BFS finds an augmenting path from source to sink in residual graph:\n    path_flow = bottleneck capacity along path\n    MaxFlow += path_flow\n    For each edge (u,v) in path:\n        residual[u][v] -= path_flow\n        residual[v][u] += path_flow\nReturn MaxFlow",
    "algorithm_desc": [
      "1. An implementation of Ford-Fulkerson that always uses BFS to find the shortest augmenting path.",
      "2. Initialize residual graph. Set max_flow = 0.",
      "3. While BFS finds a path from source to sink in the residual graph:",
      "  a. Find bottleneck capacity along the BFS path.",
      "  b. Update residual capacities along the path.",
      "  c. Add bottleneck to max_flow.",
      "Key Property: O(V \u00d7 E\u00b2) time \u2014 polynomial regardless of capacity values. BFS guarantees shortest augmenting paths."
    ]
  },
  {
    "id": "trie",
    "name": "Trie (Prefix Tree)",
    "category": "Advanced Data Structures",
    "time_complexity": "O(L)",
    "space_complexity": "O(N * L)",
    "code": "",
    "cpp_code": "struct TrieNode {\n    unordered_map<char, TrieNode*> children;\n    bool isEndOfWord;\n    TrieNode() { isEndOfWord = false; }\n};\nvoid insert(TrieNode* root, string word) {\n    TrieNode* node = root;\n    for (char c : word) {\n        if (!node->children.count(c)) node->children[c] = new TrieNode();\n        node = node->children[c];\n    }\n    node->isEndOfWord = true;\n}\nbool search(TrieNode* root, string word) {\n    TrieNode* node = root;\n    for (char c : word) {\n        if (!node->children.count(c)) return false;\n        node = node->children[c];\n    }\n    return node->isEndOfWord;\n}",
    "pseudocode": "Insert(word):\n    node = root\n    for char in word:\n        if char not in node.children:\n            node.children[char] = new Node()\n        node = node.children[char]\n    node.is_end_of_word = true\n\nSearch(word):\n    node = root\n    for char in word:\n        if char not in node.children: return false\n        node = node.children[char]\n    return node.is_end_of_word",
    "algorithm_desc": [
      "1. A tree-like data structure where each node represents a character, and paths from root to leaves represent words.",
      "2. Insert(word): For each character, create a child node if it doesn't exist, then traverse to it. Mark the last node as end-of-word.",
      "3. Search(word): Traverse the trie character by character. Return true only if the traversal ends at a node marked as end-of-word.",
      "4. Prefix search: Same as search, but return true if the traversal completes (word need not end there).",
      "Key Property: O(L) per operation where L is word length. Efficient for autocomplete and spell-checking."
    ]
  },
  {
    "id": "graham-scan",
    "name": "Graham Scan (Convex Hull)",
    "category": "Computational Geometry",
    "time_complexity": "O(N log N)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "int orientation(Point p, Point q, Point r) {\n    int val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y);\n    if (val == 0) return 0; \n    return (val > 0) ? 1 : 2; \n}\nvoid grahamScan(vector<Point>& points) {\n    int n = points.size();\n    if (n < 3) return;\n    int ymin = points[0].y, min = 0;\n    for (int i = 1; i < n; i++) {\n        int y = points[i].y;\n        if ((y < ymin) || (ymin == y && points[i].x < points[min].x)) ymin = points[i].y, min = i;\n    }\n    swap(points[0], points[min]);\n    p0 = points[0];\n    sort(points.begin()+1, points.end(), compare);\n    vector<Point> hull;\n    hull.push_back(points[0]);\n    hull.push_back(points[1]);\n    hull.push_back(points[2]);\n    for (int i = 3; i < m; i++) {\n        while (hull.size()>1 && orientation(nextToTop(hull), hull.top(), points[i]) != 2) hull.pop_back();\n        hull.push_back(points[i]);\n    }\n}",
    "pseudocode": "p0 = point with lowest y-coordinate\nSort points by polar angle with p0\nInitialize empty stack hull\nhull.push(p0)\nhull.push(p1)\nfor i = 2 to n-1:\n    while ccw(hull.next_to_top, hull.top, points[i]) <= 0:\n        hull.pop()\n    hull.push(points[i])\nreturn hull",
    "algorithm_desc": [
      "1. Find the point with the lowest y-coordinate (and leftmost if tied) as the anchor.",
      "2. Sort all other points by polar angle with respect to the anchor.",
      "3. Initialize a stack with the anchor and the first sorted point.",
      "4. For each remaining point p:",
      "  a. While the top two points on the stack and p do not make a counter-clockwise turn, pop the stack.",
      "  b. Push p onto the stack.",
      "5. The stack contains the convex hull vertices.",
      "Key Property: O(n log n) time (dominated by sorting). Produces the hull in counter-clockwise order."
    ]
  },
  {
    "id": "jarvis-march",
    "name": "Jarvis March (Convex Hull)",
    "category": "Computational Geometry",
    "time_complexity": "O(N * H)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "void jarvisMarch(vector<Point>& points) {\n    int n = points.size();\n    if (n < 3) return;\n    vector<Point> hull;\n    int l = 0;\n    for (int i = 1; i < n; i++) if (points[i].x < points[l].x) l = i;\n    int p = l, q;\n    do {\n        hull.push_back(points[p]);\n        q = (p + 1) % n;\n        for (int i = 0; i < n; i++) {\n           if (orientation(points[p], points[i], points[q]) == 2) q = i;\n        }\n        p = q;\n    } while (p != l);\n}",
    "pseudocode": "leftmost = point with smallest x-coordinate\np = leftmost\ndo:\n    hull.add(p)\n    q = (p + 1) % n\n    for each point i:\n        if i is more counter-clockwise than q from p:\n            q = i\n    p = q\nwhile p != leftmost",
    "algorithm_desc": [
      "1. Also known as the Gift Wrapping algorithm.",
      "2. Start from the leftmost point.",
      "3. From the current point, find the point that makes the smallest counter-clockwise angle (i.e., the most clockwise turn).",
      "4. Add that point to the hull and make it the current point.",
      "5. Repeat until we return to the starting point.",
      "Key Property: O(nh) time where h is the number of hull points. Efficient when h is small."
    ]
  },
  {
    "id": "line-intersection",
    "name": "Line Intersection",
    "category": "Computational Geometry",
    "time_complexity": "O(1)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "bool doIntersect(Point p1, Point q1, Point p2, Point q2) {\n    int o1 = orientation(p1, q1, p2);\n    int o2 = orientation(p1, q1, q2);\n    int o3 = orientation(p2, q2, p1);\n    int o4 = orientation(p2, q2, q1);\n    if (o1 != o2 && o3 != o4) return true;\n    if (o1 == 0 && onSegment(p1, p2, q1)) return true;\n    if (o2 == 0 && onSegment(p1, q2, q1)) return true;\n    if (o3 == 0 && onSegment(p2, p1, q2)) return true;\n    if (o4 == 0 && onSegment(p2, q1, q2)) return true;\n    return false;\n}",
    "pseudocode": "Compute orientation of 4 combinations of points\nIf orientations differ, segments intersect\nAlso check for collinear overlap cases",
    "algorithm_desc": [
      "1. Given two line segments (p1,q1) and (p2,q2), determine if they intersect.",
      "2. Compute orientations: o1 = orientation(p1, q1, p2), o2 = orientation(p1, q1, q2), o3 = orientation(p2, q2, p1), o4 = orientation(p2, q2, q1).",
      "3. General case: segments intersect if o1 \u2260 o2 AND o3 \u2260 o4.",
      "4. Special cases: collinear points \u2014 check if one point lies on the other segment.",
      "Key Property: O(1) per pair using cross-product orientation tests."
    ]
  },
  {
    "id": "point-in-polygon",
    "name": "Point in Polygon",
    "category": "Computational Geometry",
    "time_complexity": "O(N)",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "bool isInside(Point polygon[], int n, Point p) {\n    if (n < 3) return false;\n    Point extreme = {INF, p.y};\n    int count = 0, i = 0;\n    do {\n        int next = (i+1)%n;\n        if (doIntersect(polygon[i], polygon[next], p, extreme)) {\n            if (orientation(polygon[i], p, polygon[next]) == 0)\n                return onSegment(polygon[i], p, polygon[next]);\n            count++;\n        }\n        i = next;\n    } while (i != 0);\n    return count&1;\n}",
    "pseudocode": "Draw a horizontal ray to infinity from the point\nCount intersections with polygon edges\nIf count is odd, point is inside; if even, outside",
    "algorithm_desc": [
      "1. Cast a horizontal ray from the point to the right.",
      "2. Count the number of times the ray intersects the edges of the polygon.",
      "3. If the count is odd, the point is inside the polygon.",
      "4. If the count is even, the point is outside.",
      "5. Handle edge cases: point on an edge, ray passing through a vertex.",
      "Key Property: O(n) where n is the number of polygon edges. Based on the Jordan Curve Theorem."
    ]
  },
  {
    "id": "vertex-cover",
    "name": "Vertex Cover (Approx)",
    "category": "NP-Hard Algorithms",
    "time_complexity": "O(V + E)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void printVertexCover(vector<vector<int>>& graph, int V) {\n    vector<bool> visited(V, false);\n    for (int u = 0; u < V; u++) {\n        if (!visited[u]) {\n            for (int v : graph[u]) {\n                if (!visited[v]) {\n                    visited[v] = true;\n                    visited[u] = true;\n                    break;\n                }\n            }\n        }\n    }\n}",
    "pseudocode": "Initialize all vertices as not visited\nFor each edge (u, v):\n    If neither u nor v is visited:\n        Add both u and v to cover\n        Mark u and v as visited\nReturn cover",
    "algorithm_desc": [
      "1. A vertex cover is a set of vertices such that every edge has at least one endpoint in the set.",
      "2. Minimum vertex cover is NP-hard. Approximation: for each uncovered edge (u, v), add both u and v to the cover.",
      "3. Exact backtracking approach: for each edge (u, v), branch on including u or v in the cover.",
      "  a. Remove covered edges and recurse on the remaining graph.",
      "  b. Return the smaller cover found.",
      "Key Property: 2-approximation in O(V + E). Exact solution is O(2^k \u00d7 (V + E)) where k is cover size."
    ]
  },
  {
    "id": "tsp",
    "name": "Traveling Salesman Problem (DP)",
    "category": "NP-Hard Algorithms",
    "time_complexity": "O(N^2 * 2^N)",
    "space_complexity": "O(N * 2^N)",
    "code": "",
    "cpp_code": "int tsp(vector<vector<int>>& dist) {\n    int n = dist.size();\n    int VISITED_ALL = (1 << n) - 1;\n    vector<vector<int>> dp(1 << n, vector<int>(n, INT_MAX));\n    dp[1][0] = 0;\n    for (int mask = 1; mask < (1 << n); mask++) {\n        for (int i = 0; i < n; i++) {\n            if ((mask & (1 << i)) == 0) continue;\n            for (int j = 0; j < n; j++) {\n                if ((mask & (1 << j)) != 0 && i != j && dp[mask ^ (1 << i)][j] != INT_MAX)\n                    dp[mask][i] = min(dp[mask][i], dp[mask ^ (1 << i)][j] + dist[j][i]);\n            }\n        }\n    }\n    int ans = INT_MAX;\n    for (int i = 1; i < n; i++) {\n        if (dp[VISITED_ALL][i] != INT_MAX && dist[i][0] != INT_MAX)\n            ans = min(ans, dp[VISITED_ALL][i] + dist[i][0]);\n    }\n    return ans;\n}",
    "pseudocode": "dp[mask][i] = min cost to visit nodes in mask, ending at i\nBase case: dp[1][0] = 0\nFor mask = 1 to 2^N - 1:\n    For i = 0 to N - 1:\n        If i is in mask:\n            For j = 0 to N - 1:\n                If j is in mask and j != i:\n                    dp[mask][i] = min(dp[mask][i], dp[mask - i][j] + dist[j][i])\nReturn min(dp[all_visited][i] + dist[i][0])",
    "algorithm_desc": [
      "1. The Travelling Salesman Problem: find the shortest route visiting all cities exactly once and returning to the start.",
      "2. Backtracking approach: try all permutations of cities.",
      "3. From the current city, try visiting each unvisited city:",
      "  a. Add the edge cost and recurse.",
      "  b. If all cities are visited, add the return cost to the start.",
      "  c. Track the minimum total cost.",
      "  d. Backtrack and try the next city.",
      "Key Property: NP-hard. O(n!) brute force. Can be pruned with branch-and-bound."
    ]
  },
  {
    "id": "bucket-sort",
    "name": "Bucket Sort",
    "category": "Linear-Time Sorting",
    "time_complexity": "O(N + K)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "void bucketSort(vector<float>& arr) {\n    int n = arr.size();\n    vector<vector<float>> b(n);\n    for (int i = 0; i < n; i++) {\n        int bi = n * arr[i];\n        b[bi].push_back(arr[i]);\n    }\n    for (int i = 0; i < n; i++) sort(b[i].begin(), b[i].end());\n    int index = 0;\n    for (int i = 0; i < n; i++) {\n        for (int j = 0; j < b[i].size(); j++) arr[index++] = b[i][j];\n    }\n}",
    "pseudocode": "Create n empty buckets\nFor each element x in arr:\n    insert arr[i] into bucket[n * arr[i]]\nFor each bucket b:\n    sort b\nConcatenate all buckets into arr",
    "algorithm_desc": [
      "1. Create n empty buckets (lists) for values in range [0, 1).",
      "2. Distribute each element into the appropriate bucket based on its value: bucket index = floor(n * element).",
      "3. Sort each individual bucket (typically using insertion sort).",
      "4. Concatenate all sorted buckets in order to produce the final sorted array.",
      "Key Property: O(n + k) average time when input is uniformly distributed. Not comparison-based."
    ]
  },
  {
    "id": "min-max-finding",
    "name": "Min-Max Finding (D&C)",
    "category": "Divide & Conquer",
    "time_complexity": "O(N)",
    "space_complexity": "O(log N)",
    "code": "",
    "cpp_code": "pair<int, int> getMinMax(vector<int>& arr, int low, int high) {\n    if (low == high) return {arr[low], arr[low]};\n    if (high == low + 1) {\n        if (arr[low] < arr[high]) return {arr[low], arr[high]};\n        else return {arr[high], arr[low]};\n    }\n    int mid = (low + high) / 2;\n    auto p1 = getMinMax(arr, low, mid);\n    auto p2 = getMinMax(arr, mid + 1, high);\n    return {min(p1.first, p2.first), max(p1.second, p2.second)};\n}",
    "pseudocode": "getMinMax(low, high):\n    if low == high: return (arr[low], arr[low])\n    if high == low + 1: return (min(arr[low], arr[high]), max(arr[low], arr[high]))\n    mid = (low + high) / 2\n    (min1, max1) = getMinMax(low, mid)\n    (min2, max2) = getMinMax(mid + 1, high)\n    return (min(min1, min2), max(max1, max2))",
    "algorithm_desc": [
      "1. Divide-and-conquer approach to find both the minimum and maximum of an array.",
      "2. Divide the array into two halves.",
      "3. Recursively find min and max of each half.",
      "4. Return the overall min (minimum of the two halves' minima) and max (maximum of the two halves' maxima).",
      "5. Base case: 1 element \u2192 it is both min and max. 2 elements \u2192 one comparison.",
      "Key Property: Uses only 3\u230an/2\u230b - 2 comparisons, better than the naive 2n - 3 comparisons."
    ]
  },
  {
    "id": "median-finding",
    "name": "Median Finding (QuickSelect)",
    "category": "Divide & Conquer",
    "time_complexity": "O(N) avg",
    "space_complexity": "O(1)",
    "code": "",
    "cpp_code": "int quickselect(vector<int>& arr, int l, int r, int k) {\n    if (l == r) return arr[l];\n    int pivot = arr[r], p_idx = l;\n    for (int i = l; i < r; i++) {\n        if (arr[i] <= pivot) swap(arr[i], arr[p_idx++]);\n    }\n    swap(arr[p_idx], arr[r]);\n    if (p_idx == k) return arr[p_idx];\n    else if (p_idx < k) return quickselect(arr, p_idx + 1, r, k);\n    else return quickselect(arr, l, p_idx - 1, k);\n}",
    "pseudocode": "QuickSelect(l, r, k):\n    if l == r: return arr[l]\n    p_idx = Partition(arr, l, r)\n    if p_idx == k: return arr[p_idx]\n    else if p_idx < k: return QuickSelect(p_idx + 1, r, k)\n    else: return QuickSelect(l, p_idx - 1, k)",
    "algorithm_desc": [
      "1. Selection problem: find the k-th smallest element.",
      "2. Use the QuickSelect algorithm (partition-based like QuickSort):",
      "  a. Choose a pivot and partition the array.",
      "  b. If the pivot's position equals k, return the pivot.",
      "  c. If k is smaller, recurse on the left partition.",
      "  d. If k is larger, recurse on the right partition.",
      "3. Average case: O(n). Worst case: O(n\u00b2) with bad pivots.",
      "Key Property: Median of Medians guarantees O(n) worst case by choosing a good pivot."
    ]
  },
  {
    "id": "karatsuba",
    "name": "Karatsuba Multiplication",
    "category": "Divide & Conquer",
    "time_complexity": "O(N^1.585)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "long long karatsuba(long long x, long long y) {\n    if (x < 10 || y < 10) return x * y;\n    int n = max(to_string(x).length(), to_string(y).length());\n    int m = n / 2;\n    long long p = pow(10, m);\n    long long high1 = x / p, low1 = x % p;\n    long long high2 = y / p, low2 = y % p;\n    long long z0 = karatsuba(low1, low2);\n    long long z1 = karatsuba(low1 + high1, low2 + high2);\n    long long z2 = karatsuba(high1, high2);\n    return (z2 * pow(10, 2*m)) + ((z1 - z2 - z0) * p) + z0;\n}",
    "pseudocode": "Karatsuba(x, y):\n    if x < 10 or y < 10: return x * y\n    m = max_length(x, y) / 2\n    high1, low1 = split(x, m)\n    high2, low2 = split(y, m)\n    z0 = Karatsuba(low1, low2)\n    z1 = Karatsuba(low1 + high1, low2 + high2)\n    z2 = Karatsuba(high1, high2)\n    return z2 * 10^(2*m) + (z1 - z2 - z0) * 10^m + z0",
    "algorithm_desc": [
      "1. Karatsuba multiplication: multiply two n-digit numbers faster than the schoolbook O(n\u00b2) method.",
      "2. Split each number into two halves: x = x1 * B + x0, y = y1 * B + y0 (where B = 10^(n/2)).",
      "3. Compute three products instead of four:",
      "  a. z0 = x0 * y0",
      "  b. z2 = x1 * y1",
      "  c. z1 = (x0 + x1) * (y0 + y1) - z0 - z2",
      "4. Result = z2 * B\u00b2 + z1 * B + z0.",
      "Key Property: O(n^1.585) \u2014 reduces 4 recursive calls to 3 using the Gauss trick."
    ]
  },
  {
    "id": "strassen-matrix",
    "name": "Strassen's Matrix Multiplication",
    "category": "Divide & Conquer",
    "time_complexity": "O(N^2.807)",
    "space_complexity": "O(N^2)",
    "code": "",
    "cpp_code": "// 2 x 2 Strassen Base Case\nvector<vector<int>> strassen2_2(vector<vector<int>>& A, vector<vector<int>>& B) {\n    int a=A[0][0], b=A[0][1], c=A[1][0], d=A[1][1];\n    int e=B[0][0], f=B[0][1], g=B[1][0], h=B[1][1];\n    int p1 = a*(f-h), p2 = (a+b)*h, p3 = (c+d)*e, p4 = d*(g-e);\n    int p5 = (a+d)*(e+h), p6 = (b-d)*(g+h), p7 = (a-c)*(e+f);\n    return {{\n        {p5 + p4 - p2 + p6, p1 + p2},\n        {p3 + p4, p1 + p5 - p3 - p7}\n    }};\n}",
    "pseudocode": "Compute 7 products p1..p7 using matrix sub-blocks\nCombine products to form C11, C12, C21, C22\nReturn composite matrix C",
    "algorithm_desc": [
      "1. Strassen's algorithm multiplies two n\u00d7n matrices faster than the O(n\u00b3) standard method.",
      "2. Divide each matrix into four n/2 \u00d7 n/2 submatrices.",
      "3. Compute 7 products (instead of 8) using clever additions/subtractions of submatrices.",
      "4. Combine the 7 products to form the four quadrants of the result matrix.",
      "Key Property: O(n^2.807) time. The reduction from 8 to 7 multiplications is the key insight."
    ]
  },
  {
    "id": "quick-hull",
    "name": "Quick Hull",
    "category": "Divide & Conquer",
    "time_complexity": "O(N log N) avg",
    "space_complexity": "O(N)",
    "code": "def execute(params):\n    if not isinstance(params, dict): params = {}\n    pts = params.get(\"points\") or params.get(\"pts\") or [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]]\n    if len(pts) < 3: return pts\n    hull = []\n    def side(A, B, P):\n        return (B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0])\n    def distanceFromLine(A, B, P):\n        return abs(side(A, B, P))\n    def findHull(points, A, B):\n        if not points: return\n        farthest = 0\n        for i in range(1, len(points)):\n            if distanceFromLine(A, B, points[i]) > distanceFromLine(A, B, points[farthest]):\n                farthest = i\n        C = points[farthest]\n        if C not in hull: hull.append(C)\n        set1, set2 = [], []\n        for P in points:\n            if P[0] == C[0] and P[1] == C[1]: continue\n            if side(A, C, P) > 0: set1.append(P)\n            elif side(C, B, P) > 0: set2.append(P)\n        findHull(set1, A, C)\n        findHull(set2, C, B)\n    left = min(pts, key=lambda p: p[0])\n    right = max(pts, key=lambda p: p[0])\n    if left not in hull: hull.append(left)\n    if right not in hull: hull.append(right)\n    upper, lower = [], []\n    for P in pts:\n        val = side(left, right, P)\n        if val > 0: upper.append(P)\n        elif val < 0: lower.append(P)\n    findHull(upper, left, right)\n    findHull(lower, right, left)\n    return hull\n",
    "cpp_code": "#include <iostream>\n#include <vector>\n#include <cmath>\n#include <algorithm>\nusing namespace std;\n\nstruct Point { int x; int y; };\n\nint side(Point A, Point B, Point P) {\n    return (B.x - A.x) * (P.y - A.y) - (B.y - A.y) * (P.x - A.x);\n}\n\nint distanceFromLine(Point A, Point B, Point P) {\n    return abs(side(A, B, P));\n}\n\nvoid findHull(vector<Point> points, Point A, Point B) {\n    if (points.empty()) return;\n    int farthest = 0;\n    for (int i = 1; i < points.size(); i++) {\n        if (distanceFromLine(A, B, points[i]) > distanceFromLine(A, B, points[farthest])) {\n            farthest = i;\n        }\n    }\n    Point C = points[farthest];\n    cout << \"( \" << C.x << \", \" << C.y << \" )\" << endl;\n\n    vector<Point> set1, set2;\n    for (Point P : points) {\n        if (P.x == C.x && P.y == C.y) continue;\n        if (side(A, C, P) > 0) set1.push_back(P);\n        else if (side(C, B, P) > 0) set2.push_back(P);\n    }\n    findHull(set1, A, C);\n    findHull(set2, C, B);\n}\n\nvoid quickHull(vector<Point> points) {\n    int n = points.size();\n    if (n < 3) return;\n    Point left = points[0], right = points[0];\n    for (Point P : points) {\n        if (P.x < left.x) left = P;\n        if (P.x > right.x) right = P;\n    }\n    vector<Point> upper, lower;\n    for (Point P : points) {\n        int value = side(left, right, P);\n        if (value > 0) upper.push_back(P);\n        else if (value < 0) lower.push_back(P);\n    }\n    findHull(upper, left, right);\n    findHull(lower, right, left);\n}",
    "pseudocode": "side(A, B, P) = (B.x - A.x)*(P.y - A.y) - (B.y - A.y)*(P.x - A.x)\nfindHull(points, A, B):\n    if points is empty: return\n    find point C in points with max distanceFromLine(A, B, C)\n    add C to hull\n    set1 = points where side(A, C, P) > 0\n    set2 = points where side(C, B, P) > 0\n    findHull(set1, A, C)\n    findHull(set2, C, B)\n\nquickHull(points):\n    left = min x point, right = max x point\n    upper = points where side(left, right, P) > 0\n    lower = points where side(left, right, P) < 0\n    findHull(upper, left, right)\n    findHull(lower, right, left)",
    "algorithm_desc": [
      "1. Find the points with minimum and maximum x-coordinates (leftmost and rightmost) as initial hull points.",
      "2. Divide the point set into upper and lower sets relative to the line segment connecting left and right.",
      "3. For each subset, find the point C farthest from line AB.",
      "4. Add point C to the convex hull and recursively solve for points to the left of AC and CB.",
      "5. Combine the hull points to form the full convex polygon."
    ]
  },
  {
    "id": "job-sequencing",
    "name": "Job Sequencing with Deadlines",
    "category": "Greedy Algorithms",
    "time_complexity": "O(N^2)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "void printJobScheduling(vector<Job>& arr) {\n    sort(arr.begin(), arr.end(), [](Job a, Job b){ return a.profit > b.profit; });\n    int n = arr.size();\n    vector<int> result(n, -1);\n    for (int i = 0; i < n; i++) {\n        for (int j = min(n, arr[i].dead) - 1; j >= 0; j--) {\n            if (result[j] == -1) {\n                result[j] = i;\n                break;\n            }\n        }\n    }\n}",
    "pseudocode": "Sort all jobs in decreasing order of profit\nInitialize result array slot with free time slots\nFor each job:\n    Find a free time slot before its deadline\n    If found, schedule job and mark slot as taken",
    "algorithm_desc": [
      "1. Sort jobs in decreasing order of profit.",
      "2. Find the maximum deadline to determine the time slot array size.",
      "3. For each job (in sorted order):",
      "  a. Find the latest available time slot before or at its deadline.",
      "  b. If an empty slot is found, assign the job to that slot and add its profit.",
      "  c. If no slot is available, skip the job.",
      "Key Property: Greedy by profit. O(n\u00b2) with simple slot search, O(n log n) with disjoint set."
    ]
  },
  {
    "id": "unbounded-knapsack",
    "name": "Unbounded Knapsack",
    "category": "Dynamic Programming",
    "time_complexity": "O(W * N)",
    "space_complexity": "O(W)",
    "code": "",
    "cpp_code": "int unboundedKnapsack(int W, vector<int>& val, vector<int>& wt) {\n    vector<int> dp(W + 1, 0);\n    for (int i = 1; i <= W; i++) {\n        for (int j = 0; j < val.size(); j++) {\n            if (wt[j] <= i) dp[i] = max(dp[i], dp[i - wt[j]] + val[j]);\n        }\n    }\n    return dp[W];\n}",
    "pseudocode": "dp[i] = max value for weight i\nfor i = 1 to W:\n    for j = 0 to n-1:\n        if wt[j] <= i:\n            dp[i] = max(dp[i], dp[i - wt[j]] + val[j])\nreturn dp[W]",
    "algorithm_desc": [
      "1. Unlike 0-1 knapsack, each item can be chosen multiple times.",
      "2. Create a 1D DP array dp[0..W] where dp[w] = maximum value achievable with capacity w.",
      "3. Initialize dp[0] = 0.",
      "4. For each capacity w from 1 to W:",
      "  a. For each item i: if wt[i] <= w, then dp[w] = max(dp[w], dp[w - wt[i]] + val[i]).",
      "Key Property: O(n \u00d7 W) time. The 1D array works because items are reusable."
    ]
  },
  {
    "id": "max-sum-non-adjacent",
    "name": "Max Sum Without Adjacent (House Robber)",
    "category": "Dynamic Programming",
    "time_complexity": "O(N)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "int findMaxSum(vector<int>& arr) {\n    int n = arr.size();\n    if (n == 0) return 0;\n    if (n == 1) return arr[0];\n    vector<int> dp(n);\n    dp[0] = arr[0];\n    dp[1] = max(arr[0], arr[1]);\n    for (int i = 2; i < n; i++) {\n        dp[i] = max(dp[i-1], dp[i-2] + arr[i]);\n    }\n    return dp[n-1];\n}",
    "pseudocode": "dp[0] = arr[0]\ndp[1] = max(arr[0], arr[1])\nfor i = 2 to n-1:\n    dp[i] = max(dp[i-1], dp[i-2] + arr[i])\nreturn dp[n-1]",
    "algorithm_desc": [
      "1. Find the maximum sum of elements such that no two selected elements are adjacent.",
      "2. Use two variables: incl (max sum including current) and excl (max sum excluding current).",
      "3. For each element arr[i]:",
      "  a. new_excl = max(incl, excl).",
      "  b. incl = excl + arr[i].",
      "  c. excl = new_excl.",
      "4. Answer is max(incl, excl).",
      "Key Property: O(n) time, O(1) space. Also known as the House Robber problem."
    ]
  },
  {
    "id": "matrix-chain-multiplication",
    "name": "Matrix Chain Multiplication (MCM)",
    "category": "Dynamic Programming",
    "time_complexity": "O(N^3)",
    "space_complexity": "O(N^2)",
    "code": "",
    "cpp_code": "int matrixChainOrder(vector<int>& p) {\n    int n = p.size() - 1;\n    vector<vector<int>> dp(n + 1, vector<int>(n + 1, 0));\n    for (int L = 2; L <= n; L++) {\n        for (int i = 1; i <= n - L + 1; i++) {\n            int j = i + L - 1;\n            dp[i][j] = INT_MAX;\n            for (int k = i; k <= j - 1; k++) {\n                int q = dp[i][k] + dp[k+1][j] + p[i-1]*p[k]*p[j];\n                if (q < dp[i][j]) dp[i][j] = q;\n            }\n        }\n    }\n    return dp[1][n];\n}",
    "pseudocode": "for L = 2 to n:\n    for i = 1 to n - L + 1:\n        j = i + L - 1\n        dp[i][j] = infinity\n        for k = i to j - 1:\n            cost = dp[i][k] + dp[k+1][j] + p[i-1]*p[k]*p[j]\n            dp[i][j] = min(dp[i][j], cost)\nreturn dp[1][n]",
    "algorithm_desc": [
      "1. Given dimensions p[0..n], matrix i has dimensions p[i-1] \u00d7 p[i].",
      "2. Create a DP table m[i][j] = minimum scalar multiplications to compute the product of matrices i through j.",
      "3. Base case: m[i][i] = 0 (single matrix, no multiplication needed).",
      "4. For chain lengths L = 2 to n, for each i, j = i + L - 1:",
      "  a. Try every split point k from i to j-1: m[i][j] = min(m[i][k] + m[k+1][j] + p[i-1]*p[k]*p[j]).",
      "Key Property: O(n\u00b3) time. Determines optimal parenthesization, not the actual product."
    ]
  },
  {
    "id": "rat-in-a-maze",
    "name": "Rat in a Maze",
    "category": "Backtracking",
    "time_complexity": "O(2^(N^2))",
    "space_complexity": "O(N^2)",
    "code": "",
    "cpp_code": "bool solveMazeUtil(vector<vector<int>>& maze, int x, int y, vector<vector<int>>& sol) {\n    int n = maze.size();\n    if (x == n - 1 && y == n - 1 && maze[x][y] == 1) {\n        sol[x][y] = 1; return true;\n    }\n    if (x>=0 && x<n && y>=0 && y<n && maze[x][y] == 1) {\n        if (sol[x][y] == 1) return false;\n        sol[x][y] = 1;\n        if (solveMazeUtil(maze, x + 1, y, sol)) return true;\n        if (solveMazeUtil(maze, x, y + 1, sol)) return true;\n        sol[x][y] = 0; return false;\n    }\n    return false;\n}",
    "pseudocode": "solve(x, y):\n    if (x, y) is destination: mark sol[x][y]=1, return true\n    if (x, y) is valid:\n        mark sol[x][y] = 1\n        if solve(x+1, y) == true: return true\n        if solve(x, y+1) == true: return true\n        unmark sol[x][y] = 0\n    return false",
    "algorithm_desc": [
      "1. Start from the top-left cell (0, 0). Goal is to reach the bottom-right cell (n-1, n-1).",
      "2. From the current cell, try moving in each direction (right, down, left, up).",
      "3. If the move is valid (within bounds, cell value is 1, not already visited):",
      "  a. Mark the cell as part of the solution path.",
      "  b. Recursively try to solve from the new cell.",
      "  c. If the recursion fails, unmark the cell (backtrack).",
      "4. If the destination is reached, the path is found.",
      "Key Property: Backtracking algorithm. Explores all possible paths. O(4^(n\u00b2)) worst case."
    ]
  },
  {
    "id": "hamiltonian-cycle",
    "name": "Hamiltonian Cycle",
    "category": "Backtracking",
    "time_complexity": "O(N!)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "bool hamCycleUtil(vector<vector<int>>& graph, vector<int>& path, int pos) {\n    int V = graph.size();\n    if (pos == V) return graph[path[pos - 1]][path[0]] == 1;\n    for (int v = 1; v < V; v++) {\n        if (isSafe(v, graph, path, pos)) {\n            path[pos] = v;\n            if (hamCycleUtil(graph, path, pos + 1)) return true;\n            path[pos] = -1;\n        }\n    }\n    return false;\n}",
    "pseudocode": "path[0] = 0\nhamCycle(pos):\n    if pos == V: return true if edge(path[pos-1], path[0]) exists\n    for v = 1 to V-1:\n        if isSafe(v, pos):\n            path[pos] = v\n            if hamCycle(pos+1): return true\n            path[pos] = -1\n    return false",
    "algorithm_desc": [
      "1. A Hamiltonian cycle visits every vertex exactly once and returns to the starting vertex.",
      "2. Start from vertex 0. Maintain a path array.",
      "3. Try adding each unvisited adjacent vertex to the path:",
      "  a. If the vertex is valid (adjacent to the last vertex in path, not yet visited), add it.",
      "  b. Recursively try to extend the path.",
      "  c. If all vertices are included and the last vertex is adjacent to the first, a cycle is found.",
      "  d. If recursion fails, remove the vertex (backtrack).",
      "Key Property: NP-complete. Backtracking with O(n!) worst-case exploration."
    ]
  },
  {
    "id": "branch-and-bound-knapsack",
    "name": "0-1 Knapsack (Branch & Bound)",
    "category": "Branch and Bound",
    "time_complexity": "O(2^N)",
    "space_complexity": "O(N)",
    "code": "",
    "cpp_code": "struct Node {\n    int level, profit, weight;\n    float bound;\n};\nint knapsackBranchAndBound(int W, vector<Item>& arr, int n) {\n    sort(arr.begin(), arr.end(), cmp);\n    queue<Node> Q;\n    Node u, v;\n    u.level = -1; u.profit = u.weight = 0;\n    Q.push(u);\n    int maxProfit = 0;\n    while (!Q.empty()) {\n        u = Q.front(); Q.pop();\n        if (u.level == n - 1) continue;\n        v.level = u.level + 1;\n        v.weight = u.weight + arr[v.level].weight;\n        v.profit = u.profit + arr[v.level].value;\n        if (v.weight <= W && v.profit > maxProfit) maxProfit = v.profit;\n        v.bound = bound(v, n, W, arr);\n        if (v.bound > maxProfit) Q.push(v);\n        v.weight = u.weight; v.profit = u.profit;\n        v.bound = bound(v, n, W, arr);\n        if (v.bound > maxProfit) Q.push(v);\n    }\n    return maxProfit;\n}",
    "pseudocode": "Queue Q; push root node with 0 profit and 0 weight\nWhile Q is not empty:\n    Pop node u\n    For each child v (include/exclude next item):\n        Calculate v.weight, v.profit, v.bound\n        If v.weight <= W and v.profit > max_profit: max_profit = v.profit\n        If v.bound > max_profit: Q.push(v)",
    "algorithm_desc": [
      "1. Branch and Bound is an optimization of backtracking for maximization/minimization problems.",
      "2. Sort items by value-to-weight ratio in descending order.",
      "3. Use a priority queue (or DFS) to explore nodes of the decision tree:",
      "  a. At each node, decide to include or exclude the current item.",
      "  b. Compute an upper bound (using fractional knapsack greedy) for the remaining items.",
      "  c. If the upper bound is less than the current best solution, prune the branch.",
      "4. Track the maximum profit found across all explored branches.",
      "Key Property: Pruning dramatically reduces search space. Practical for medium-sized inputs."
    ]
  },
  {
    "id": "minimum-cut",
    "name": "Minimum Cut Problem",
    "category": "Maximum Flow",
    "time_complexity": "O(V * E^2)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void minCut(vector<vector<int>>& graph, int s, int t) {\n    int u, v;\n    vector<vector<int>> rGraph = graph;\n    int parent[V];\n    while (bfs(rGraph, s, t, parent)) {\n        int path_flow = INT_MAX;\n        for (v = t; v != s; v = parent[v]) {\n            u = parent[v]; path_flow = min(path_flow, rGraph[u][v]);\n        }\n        for (v = t; v != s; v = parent[v]) {\n            u = parent[v]; rGraph[u][v] -= path_flow; rGraph[v][u] += path_flow;\n        }\n    }\n    bool visited[V]; memset(visited, false, sizeof(visited));\n    dfs(rGraph, s, visited);\n    for (int i = 0; i < V; i++) {\n        for (int j = 0; j < V; j++) {\n            if (visited[i] && !visited[j] && graph[i][j]) cout << i << \" - \" << j << endl;\n        }\n    }\n}",
    "pseudocode": "Run Edmonds-Karp to compute max flow residual graph\nFind all nodes reachable from source in residual graph (Set S)\nMinimum cut edges are (u, v) where u in S and v not in S",
    "algorithm_desc": [
      "1. A minimum cut partitions the graph into two sets S and T (source in S, sink in T) minimizing the total capacity of edges crossing the cut.",
      "2. By the Max-Flow Min-Cut Theorem: the value of the maximum flow equals the capacity of the minimum cut.",
      "3. Compute the max flow using Ford-Fulkerson/Edmonds-Karp.",
      "4. In the final residual graph, perform BFS/DFS from the source. Reachable vertices form S, the rest form T.",
      "5. Edges from S to T in the original graph constitute the minimum cut.",
      "Key Property: Direct consequence of max-flow computation. Same time complexity as the flow algorithm used."
    ]
  },
  {
    "id": "clique-problem",
    "name": "Maximum Clique (Branch & Bound)",
    "category": "NP-Hard Algorithms",
    "time_complexity": "O(3^(V/3))",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "void bronKerbosch(set<int>& R, set<int>& P, set<int>& X, vector<set<int>>& graph) {\n    if (P.empty() && X.empty()) {\n        // R is a maximal clique\n        return;\n    }\n    set<int> P_copy = P;\n    for (int v : P_copy) {\n        set<int> R_new = R; R_new.insert(v);\n        set<int> P_new, X_new;\n        set_intersection(P.begin(), P.end(), graph[v].begin(), graph[v].end(), inserter(P_new, P_new.begin()));\n        set_intersection(X.begin(), X.end(), graph[v].begin(), graph[v].end(), inserter(X_new, X_new.begin()));\n        bronKerbosch(R_new, P_new, X_new, graph);\n        P.erase(v); X.insert(v);\n    }\n}",
    "pseudocode": "BronKerbosch(R, P, X):\n    if P and X are empty: report R as a maximal clique\n    for each vertex v in P:\n        BronKerbosch(R + {v}, P intersect N(v), X intersect N(v))\n        P = P - {v}\n        X = X + {v}",
    "algorithm_desc": [
      "1. A clique is a subset of vertices where every pair is connected by an edge.",
      "2. Finding the maximum clique is NP-hard.",
      "3. Backtracking approach: try adding each vertex to the current clique:",
      "  a. Check if the vertex is adjacent to all vertices already in the clique.",
      "  b. If yes, add it and recurse to try extending the clique.",
      "  c. Track the largest clique found.",
      "  d. Backtrack and try the next vertex.",
      "Key Property: NP-complete (decision version). Exponential worst case."
    ]
  },
  {
    "id": "independent-set",
    "name": "Maximum Independent Set",
    "category": "NP-Hard Algorithms",
    "time_complexity": "O(2^V)",
    "space_complexity": "O(V)",
    "code": "",
    "cpp_code": "vector<int> maxIndependentSet(map<string, vector<string>>& graph) {\n    // Complement of Maximum Clique in Complement Graph\n    // Or brute force bitmask search for max independent set\n    return {};\n}",
    "pseudocode": "For each subset of vertices in G:\n    If no two vertices in subset share an edge:\n        If size(subset) > max_size:\n            max_size = size(subset)\nReturn largest independent set\n",
    "algorithm_desc": [
      "1. An independent set is a set of vertices where no two are adjacent.",
      "2. Maximum independent set is NP-hard (complement of minimum vertex cover).",
      "3. Backtracking approach: for each vertex, decide to include or exclude it.",
      "  a. If included, remove all its neighbors from consideration.",
      "  b. Recurse on the remaining graph.",
      "  c. Track the largest set found.",
      "Key Property: On a graph with n vertices, |Max Independent Set| + |Min Vertex Cover| = n."
    ]
  }
];
