BUBBLE_SORT_CODE = """
def execute(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
"""

QUICK_SORT_CODE = """
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1

def execute(arr):
    def quick_sort(arr, low, high):
        if low < high:
            pi = partition(arr, low, high)
            quick_sort(arr, low, pi - 1)
            quick_sort(arr, pi + 1, high)
    
    quick_sort(arr, 0, len(arr) - 1)
"""

MERGE_SORT_CODE = """
def merge(arr, l, m, r):
    n1 = m - l + 1
    n2 = r - m
    L = [0] * (n1)
    R = [0] * (n2)
    for i in range(0, n1):
        L[i] = arr[l + i]
    for j in range(0, n2):
        R[j] = arr[m + 1 + j]
    i = 0
    j = 0
    k = l
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

def execute(arr):
    def merge_sort(arr, l, r):
        if l < r:
            m = l + (r - l) // 2
            merge_sort(arr, l, m)
            merge_sort(arr, m + 1, r)
            merge(arr, l, m, r)
    
    merge_sort(arr, 0, len(arr) - 1)
"""

BUBBLE_SORT_CPP = """
void execute(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j+1]) {
                int temp = arr[j];
                arr[j] = arr[j+1];
                arr[j+1] = temp;
            }
        }
    }
}
"""

QUICK_SORT_CPP = """
int partition(int arr[], int low, int high) {
    int pivot = arr[high];
    int i = (low - 1);
    for (int j = low; j <= high - 1; j++) {
        if (arr[j] < pivot) {
            i++;
            int temp = arr[i];
            arr[i] = arr[j];
            arr[j] = temp;
        }
    }
    int temp = arr[i + 1];
    arr[i + 1] = arr[high];
    arr[high] = temp;
    return (i + 1);
}

void quickSort(int arr[], int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}

void execute(int arr[], int n) {
    quickSort(arr, 0, n - 1);
}
"""

MERGE_SORT_CPP = """
void merge(int arr[], int l, int m, int r) {
    int n1 = m - l + 1;
    int n2 = r - m;
    int L[n1], R[n2];
    for (int i = 0; i < n1; i++) L[i] = arr[l + i];
    for (int j = 0; j < n2; j++) R[j] = arr[m + 1 + j];
    int i = 0, j = 0, k = l;
    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) {
            arr[k] = L[i];
            i++;
        } else {
            arr[k] = R[j];
            j++;
        }
        k++;
    }
    while (i < n1) { arr[k] = L[i]; i++; k++; }
    while (j < n2) { arr[k] = R[j]; j++; k++; }
}

void mergeSort(int arr[], int l, int r) {
    if (l < r) {
        int m = l + (r - l) / 2;
        mergeSort(arr, l, m);
        mergeSort(arr, m + 1, r);
        merge(arr, l, m, r);
    }
}

void execute(int arr[], int n) {
    mergeSort(arr, 0, n - 1);
}
"""

# Line maps: Python line_no -> C++ line_no
# These map the Python source line numbers (from sys.settrace) to the equivalent C++ line.
# Python code strings start with a blank line 1, so "def execute(arr):" is line 2, etc.
BUBBLE_SORT_LINE_MAP = {
    2: 2,   # def execute(arr) -> void execute(int arr[], int n)
    3: 3,   # n = len(arr) -> (implicit in C++)
    4: 3,   # for i in range(n) -> for (int i = 0; ...)
    5: 4,   # for j in range(0, n-i-1) -> for (int j = 0; ...)
    6: 5,   # if arr[j] > arr[j+1] -> if (arr[j] > arr[j+1])
    7: 6,   # arr[j], arr[j+1] = arr[j+1], arr[j] -> int temp = arr[j];
}

QUICK_SORT_LINE_MAP = {
    2: 2,   # def partition(arr, low, high) -> int partition(...)
    3: 3,   # pivot = arr[high] -> int pivot = arr[high];
    4: 4,   # i = low - 1 -> int i = (low - 1);
    5: 5,   # for j in range(low, high) -> for (int j = low; ...)
    6: 6,   # if arr[j] < pivot -> if (arr[j] < pivot)
    7: 7,   # i += 1 -> i++;
    8: 8,   # arr[i], arr[j] = arr[j], arr[i] -> int temp = arr[i];
    9: 13,  # arr[i+1], arr[high] = ... -> int temp = arr[i + 1];
    10: 16, # return i + 1 -> return (i + 1);
    12: 19, # def execute(arr) -> void execute(...)
    13: 20, # def quick_sort -> void quickSort(...)
    14: 20, # if low < high -> if (low < high)
    15: 21, # pi = partition -> int pi = partition(...)
    16: 22, # quick_sort(arr, low, pi-1) -> quickSort(arr, low, pi-1)
    17: 23, # quick_sort(arr, pi+1, high) -> quickSort(arr, pi+1, high)
    19: 28, # quick_sort(arr, 0, len(arr)-1) -> quickSort(arr, 0, n-1)
}

MERGE_SORT_LINE_MAP = {
    2: 2,   # def merge(arr, l, m, r) -> void merge(...)
    3: 3,   # n1 = m - l + 1 -> int n1 = ...
    4: 4,   # n2 = r - m -> int n2 = ...
    5: 5,   # L = [0] * (n1) -> int L[n1], ...
    6: 5,   # R = [0] * (n2)
    7: 6,   # for i in range(0, n1) -> for (int i = 0; ...)
    8: 6,   # L[i] = arr[l + i]
    9: 7,   # for j in range(0, n2) -> for (int j = 0; ...)
    10: 7,  # R[j] = arr[m + 1 + j]
    11: 8,  # i = 0
    12: 8,  # j = 0
    13: 8,  # k = l
    14: 9,  # while i < n1 and j < n2 -> while (i < n1 && j < n2)
    15: 10, # if L[i] <= R[j]
    16: 11, # arr[k] = L[i]
    17: 12, # i += 1
    18: 13, # else
    19: 14, # arr[k] = R[j]
    20: 15, # j += 1
    21: 17, # k += 1
    22: 19, # while i < n1
    23: 19, # arr[k] = L[i]
    24: 19, # i += 1
    25: 19, # k += 1
    26: 20, # while j < n2
    27: 20, # arr[k] = R[j]
    28: 20, # j += 1
    29: 20, # k += 1
    32: 23, # def execute(arr)
    33: 24, # def merge_sort -> void mergeSort(...)
    34: 24, # if l < r
    35: 25, # m = l + (r - l) // 2
    36: 26, # merge_sort(arr, l, m)
    37: 27, # merge_sort(arr, m+1, r)
    38: 28, # merge(arr, l, m, r)
    40: 32, # merge_sort(arr, 0, len(arr)-1)
}

BUBBLE_SORT_PSEUDO = """
procedure bubbleSort(A : list of sortable items)
    n = length(A)
    repeat
        swapped = false
        for i = 1 to n-1 inclusive do
            if A[i-1] > A[i] then
                swap(A[i-1], A[i])
                swapped = true
            end if
        end for
        n = n - 1
    until not swapped
end procedure
"""

QUICK_SORT_PSEUDO = """
procedure quickSort(A, lo, hi)
    if lo < hi then
        p = partition(A, lo, hi)
        quickSort(A, lo, p - 1)
        quickSort(A, p + 1, hi)
    end if
end procedure

procedure partition(A, lo, hi)
    pivot = A[hi]
    i = lo - 1
    for j = lo to hi - 1 do
        if A[j] < pivot then
            i = i + 1
            swap A[i] with A[j]
        end if
    end for
    swap A[i + 1] with A[hi]
    return i + 1
end procedure
"""

MERGE_SORT_PSEUDO = """
procedure mergeSort(A, lo, hi)
    if lo < hi then
        mid = lo + (hi - lo) / 2
        mergeSort(A, lo, mid)
        mergeSort(A, mid + 1, hi)
        merge(A, lo, mid, hi)
    end if
end procedure

procedure merge(A, lo, mid, hi)
    // Create L and R subarrays
    // Copy data to L and R
    // Merge L and R back into A
end procedure
"""

LCS_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    s1 = params.get("s1", "AGGTAB")
    s2 = params.get("s2", "GXTXAYB")
    m = len(s1)
    n = len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
"""

KNAPSACK_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    W = params.get("W", 50)
    wt = params.get("wt", [10, 20, 30])
    val = params.get("val", [60, 100, 120])
    n = len(val)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if wt[i-1] <= w:
                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
"""

LCS_CPP = """
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
void execute(string s1, string s2) {
    int m = s1.length();
    int n = s2.length();
    vector<vector<int>> dp(m+1, vector<int>(n+1, 0));
    for(int i=1; i<=m; i++) {
        for(int j=1; j<=n; j++) {
            if(s1[i-1] == s2[j-1]) dp[i][j] = dp[i-1][j-1] + 1;
            else dp[i][j] = max(dp[i-1][j], dp[i][j-1]);
        }
    }
}
"""

KNAPSACK_CPP = """#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// 0-1 Knapsack using Dynamic Programming O(N * W)
int knapsack(int W, const vector<int>& wt, const vector<int>& val) {
    int n = val.size();
    // dp[i][w] = maximum value achievable with first i items and capacity w
    vector<vector<int>> dp(n + 1, vector<int>(W + 1, 0));

    for (int i = 1; i <= n; i++) {
        for (int w = 1; w <= W; w++) {
            if (wt[i - 1] <= w) {
                dp[i][w] = max(val[i - 1] + dp[i - 1][w - wt[i - 1]], dp[i - 1][w]);
            } else {
                dp[i][w] = dp[i - 1][w];
            }
        }
    }
    return dp[n][W];
}
"""

LCS_LINE_MAP = {
    8: 10,
    9: 11,
    10: 12,
    11: 12,
    13: 13
}

KNAPSACK_LINE_MAP = {
    8: 8,
    9: 9,
    10: 10,
    11: 10,
    13: 11
}

LCS_PSEUDO = """
procedure LCS(s1, s2)
    m = length(s1)
    n = length(s2)
    create table dp[m+1][n+1]
    for i = 1 to m do
        for j = 1 to n do
            if s1[i-1] == s2[j-1] then
                dp[i][j] = dp[i-1][j-1] + 1
            else
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
            end if
        end for
    end for
end procedure
"""

KNAPSACK_PSEUDO = """
procedure knapsack(W, wt, val)
    n = length(val)
    create table dp[n+1][W+1]
    for i = 1 to n do
        for w = 1 to W do
            if wt[i-1] <= w then
                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])
            else
                dp[i][w] = dp[i-1][w]
            end if
        end for
    end for
end procedure
"""

KRUSKAL_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    nodes = params.get("nodes", ["0", "1", "2", "3"])
    edges = params.get("edges", [{"u": "0", "v": "1", "w": 10}, {"u": "0", "v": "2", "w": 6}, {"u": "0", "v": "3", "w": 5}])
    edges = sorted(edges, key=lambda e: e['w'])
    
    parent = {n: n for n in nodes}
    def find(i):
        if parent[i] == i: return i
        parent[i] = find(parent[i])
        return parent[i]
        
    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        parent[root_i] = root_j
        
    mst = []
    graph = {u: {} for u in nodes}
    for e in edges:
        graph[e['u']][e['v']] = e['w']
        graph[e['v']][e['u']] = e['w']
    
    for edge in edges:
        u = edge['u']
        v = edge['v']
        w = edge['w']
        if find(u) != find(v):
            union(u, v)
            mst.append((u, v, w))
"""

PRIM_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    start = params.get("start") if (isinstance(params, dict) and isinstance(params.get("start"), str)) else "0"
    nodes = list(graph.keys())
    
    visited = set([start])
    mst = []
    
    while len(visited) < len(nodes):
        min_w = float('inf')
        min_u = min_v = None
        for u in visited:
            for v, w in graph[u].items():
                if v not in visited and w < min_w:
                    min_w = w
                    min_u = u
                    min_v = v
                    
        if min_u is not None and min_v is not None:
            visited.add(min_v)
            mst.append((min_u, min_v, min_w))
        else:
            break
"""

DIJKSTRA_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    start = params.get("start") if (isinstance(params, dict) and isinstance(params.get("start"), str)) else "0"
    nodes = list(graph.keys())
    
    dist = {n: float('inf') for n in nodes}
    dist[start] = 0
    visited = set()
    path = []
    parent = {start: None}
    
    while len(visited) < len(nodes):
        min_d = float('inf')
        u = None
        for n in nodes:
            if n not in visited and dist[n] < min_d:
                min_d = dist[n]
                u = n
        
        if u is None: break
            
        visited.add(u)
        if parent.get(u) is not None:
            path.append((parent[u], u))
            
        for v, w in graph[u].items():
            if v not in visited and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
"""

KRUSKAL_CPP = """
#include <vector>
#include <algorithm>
using namespace std;
struct Edge { int u, v, w; };
bool compare(Edge a, Edge b) { return a.w < b.w; }
int find(int i, vector<int>& parent) {
    if (parent[i] == i) return i;
    return parent[i] = find(parent[i], parent);
}
void execute(int V, vector<Edge> edges) {
    sort(edges.begin(), edges.end(), compare);
    vector<int> parent(V);
    for(int i=0; i<V; i++) parent[i] = i;
    vector<Edge> mst;
    for (Edge e : edges) {
        if (find(e.u, parent) != find(e.v, parent)) {
            parent[find(e.u, parent)] = find(e.v, parent);
            mst.push_back(e);
        }
    }
}
"""

PRIM_CPP = """
#include <vector>
#include <queue>
using namespace std;
void execute(int V, vector<vector<pair<int,int>>> graph) {
    vector<bool> visited(V, false);
    priority_queue<pair<int,pair<int,int>>, vector<pair<int,pair<int,int>>>, greater<pair<int,pair<int,int>>>> pq;
    pq.push({0, {0, -1}}); // weight, node, parent
    vector<pair<int,int>> mst;
    while(!pq.empty()) {
        auto top = pq.top(); pq.pop();
        int w = top.first, u = top.second.first, p = top.second.second;
        if(visited[u]) continue;
        visited[u] = true;
        if(p != -1) mst.push_back({p, u});
        for(auto edge : graph[u]) {
            if(!visited[edge.first]) pq.push({edge.second, {edge.first, u}});
        }
    }
}
"""

DIJKSTRA_CPP = """
#include <vector>
#include <queue>
using namespace std;
void execute(int V, int start, vector<vector<pair<int,int>>> graph) {
    vector<int> dist(V, 1e9);
    dist[start] = 0;
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;
    pq.push({0, start});
    while(!pq.empty()) {
        int d = pq.top().first, u = pq.top().second;
        pq.pop();
        if (d > dist[u]) continue;
        for(auto edge : graph[u]) {
            int v = edge.first, w = edge.second;
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                pq.push({dist[v], v});
            }
        }
    }
}
"""

KRUSKAL_LINE_MAP = { 26: 15, 27: 15, 28: 15, 29: 16, 30: 17 }
PRIM_LINE_MAP = { 9: 8, 14: 12, 18: 13, 19: 14 }
DIJKSTRA_LINE_MAP = { 13: 11, 25: 14, 26: 15, 27: 16 }

KRUSKAL_PSEUDO = """
procedure Kruskal(G)
    sort edges of G by weight ascending
    for each vertex v in G do
        Make-Set(v)
    for each edge (u, v) in sorted edges do
        if Find(u) != Find(v) then
            Union(u, v)
            add (u, v) to MST
        end if
    end for
end procedure
"""

PRIM_PSEUDO = """
procedure Prim(G, start)
    Initialize visited set with start node
    while visited does not contain all nodes do
        Find minimum weight edge (u, v) where u in visited and v not in visited
        add v to visited
        add (u, v) to MST
    end while
end procedure
"""

DIJKSTRA_PSEUDO = """
procedure Dijkstra(G, start)
    Initialize dist[v] = infinity for all v
    dist[start] = 0
    while there are unvisited nodes do
        u = unvisited node with minimum dist
        mark u as visited
        for each neighbor v of u do
            if dist[u] + weight(u, v) < dist[v] then
                dist[v] = dist[u] + weight(u, v)
            end if
        end for
    end while
end procedure
"""

COUNTING_SORT_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [4, 2, 2, 8, 3, 3, 1]
    if not arr: return
    max_val = max(arr)
    count = [0] * (max_val + 1)
    
    for i in range(len(arr)):
        val = arr[i]
        count[val] += 1
        
    for i in range(1, len(count)):
        count[i] += count[i-1]
        
    output = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        val = arr[i]
        output[count[val] - 1] = val
        count[val] -= 1
        
    for i in range(len(arr)):
        arr[i] = output[i]
"""

RADIX_SORT_CODE = """
def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    for i in range(0, n):
        index = arr[i] // exp
        count[index % 10] += 1
        
    for i in range(1, 10):
        count[i] += count[i - 1]
        
    i = n - 1
    while i >= 0:
        index = arr[i] // exp
        output[count[index % 10] - 1] = arr[i]
        count[index % 10] -= 1
        i -= 1
        
    for i in range(0, n):
        arr[i] = output[i]

def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [170, 45, 75, 90, 802, 24, 2, 66]
    if not arr: return
    max1 = max(arr)
    exp = 1
    while max1 // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10
"""

COUNTING_SORT_CPP = """
#include <vector>
#include <algorithm>
using namespace std;
void execute(int arr[], int n) {
    if (n == 0) return;
    int max_val = arr[0];
    for (int i = 1; i < n; i++) max_val = max(max_val, arr[i]);
    vector<int> count(max_val + 1, 0);
    for (int i = 0; i < n; i++) count[arr[i]]++;
    for (int i = 1; i <= max_val; i++) count[i] += count[i - 1];
    vector<int> output(n);
    for (int i = n - 1; i >= 0; i--) {
        output[count[arr[i]] - 1] = arr[i];
        count[arr[i]]--;
    }
    for (int i = 0; i < n; i++) arr[i] = output[i];
}
"""

RADIX_SORT_CPP = """
#include <vector>
#include <algorithm>
using namespace std;
void countSort(int arr[], int n, int exp) {
    vector<int> output(n);
    vector<int> count(10, 0);
    for (int i = 0; i < n; i++) count[(arr[i] / exp) % 10]++;
    for (int i = 1; i < 10; i++) count[i] += count[i - 1];
    for (int i = n - 1; i >= 0; i--) {
        output[count[(arr[i] / exp) % 10] - 1] = arr[i];
        count[(arr[i] / exp) % 10]--;
    }
    for (int i = 0; i < n; i++) arr[i] = output[i];
}
void execute(int arr[], int n) {
    if (n == 0) return;
    int max_val = arr[0];
    for (int i = 1; i < n; i++) max_val = max(max_val, arr[i]);
    for (int exp = 1; max_val / exp > 0; exp *= 10)
        countSort(arr, n, exp);
}
"""

COUNTING_SORT_PSEUDO = """
procedure countingSort(A, k)
    create array C of size k+1 and fill with 0
    create array B of size length(A)
    for j = 0 to length(A)-1 do
        C[A[j]] = C[A[j]] + 1
    end for
    for i = 1 to k do
        C[i] = C[i] + C[i-1]
    end for
    for j = length(A)-1 down to 0 do
        B[C[A[j]]-1] = A[j]
        C[A[j]] = C[A[j]] - 1
    end for
    copy B to A
end procedure
"""

RADIX_SORT_PSEUDO = """
procedure radixSort(A, d)
    for i = 1 to d do
        use a stable sort to sort array A on digit i
    end for
end procedure
"""

COUNTING_SORT_LINE_MAP = { 2: 2, 4: 5, 5: 7, 7: 8, 10: 10, 13: 11, 14: 12, 19: 16 }
RADIX_SORT_LINE_MAP = { 2: 2, 24: 15, 25: 16, 27: 19, 28: 19, 29: 20 }

N_QUEENS_CODE = """
def is_safe(board, row, col, n):
    for i in range(n):
        if board[i][col] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, n)):
        if board[i][j] == 1:
            return False
    return True

def nQueens(board, row, n):
    if row == n:
        return True
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if nQueens(board, row + 1, n):
                return True
            board[row][col] = 0
    return False

def execute(params):
    if not isinstance(params, dict): params = {}
    n = params.get("n", 4) if isinstance(params, dict) else 4
    board = [[0]*n for _ in range(n)]
    nQueens(board, 0, n)
"""

SUDOKU_CODE = """
def is_safe(grid, row, col, num):
    for x in range(9):
        if grid[row][x] == num:
            return False
            
    for x in range(9):
        if grid[x][col] == num:
            return False
            
    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if grid[i + start_row][j + start_col] == num:
                return False
                
    return True

def solve(grid):
    empty = False
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                row = i
                col = j
                empty = True
                break
        if empty:
            break
            
    if not empty:
        return True
        
    for num in range(1, 10):
        if is_safe(grid, row, col, num):
            grid[row][col] = num
            if solve(grid):
                return True
            grid[row][col] = 0
            
    return False

def execute(params):
    if not isinstance(params, dict): params = {}
    grid = (params.get("grid") if (isinstance(params, dict) and isinstance(params.get("grid"), list)) else None) or [
        [5,3,4,6,7,8,9,1,2],
        [6,7,2,1,9,5,3,4,8],
        [1,9,8,3,4,2,5,6,7],
        [8,5,9,7,6,1,4,2,3],
        [4,2,6,8,5,3,7,9,1],
        [7,1,3,9,2,4,8,5,6],
        [9,6,1,5,3,7,2,8,4],
        [2,8,7,4,1,9,6,3,5],
        [3,4,5,2,8,6,1,7,0]
    ]
    solve(grid)
"""

N_QUEENS_CPP = """
#include <iostream>
#include <vector>
using namespace std;

bool isSafe(const vector<vector<int>>& board, int row, int col, int n) {
    // Check column
    for (int i = 0; i < n; i++) {
        if (board[i][col] == 1) return false;
    }
    // Check upper-left diagonal
    for (int i = row, j = col; i >= 0 && j >= 0; i--, j--) {
        if (board[i][j] == 1) return false;
    }
    // Check upper-right diagonal
    for (int i = row, j = col; i >= 0 && j < n; i--, j++) {
        if (board[i][j] == 1) return false;
    }
    return true;
}

bool nQueens(vector<vector<int>>& board, int row, int n) {
    if (row == n) {
        return true;
    }
    for (int col = 0; col < n; col++) {
        if (isSafe(board, row, col, n)) {
            board[row][col] = 1;
            if (nQueens(board, row + 1, n)) return true;
            board[row][col] = 0;
        }
    }
    return false;
}
"""

SUDOKU_CPP = """
#include <vector>
using namespace std;
bool isSafe(vector<vector<int>>& grid, int row, int col, int num) {
    for (int x = 0; x <= 8; x++)
        if (grid[row][x] == num) return false;
    for (int x = 0; x <= 8; x++)
        if (grid[x][col] == num) return false;
    int startRow = row - row % 3, startCol = col - col % 3;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            if (grid[i + startRow][j + startCol] == num) return false;
    return true;
}
bool solve(vector<vector<int>>& grid) {
    int row = -1, col = -1;
    bool empty = false;
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) {
            if (grid[i][j] == 0) {
                row = i; col = j;
                empty = true;
                break;
            }
        }
        if (empty) break;
    }
    if (!empty) return true;
    for (int num = 1; num <= 9; num++) {
        if (isSafe(grid, row, col, num)) {
            grid[row][col] = num;
            if (solve(grid)) return true;
            grid[row][col] = 0;
        }
    }
    return false;
}
"""

N_QUEENS_PSEUDO = """
procedure SolveNQueens(board, col)
    if col >= N then
        return true
    end if
    for i = 0 to N-1 do
        if isSafe(board, i, col) then
            board[i][col] = 1
            if SolveNQueens(board, col + 1) then
                return true
            end if
            board[i][col] = 0
        end if
    end for
    return false
end procedure
"""

SUDOKU_PSEUDO = """
procedure SolveSudoku(grid)
    if no unassigned cells exist then
        return true
    end if
    row, col = unassigned cell
    for num = 1 to 9 do
        if isSafe(grid, row, col, num) then
            grid[row][col] = num
            if SolveSudoku(grid) then
                return true
            end if
            grid[row][col] = unassigned
        end if
    end for
    return false
end procedure
"""

N_QUEENS_LINE_MAP = { 1: 5, 2: 7, 3: 8, 4: 8, 5: 11, 6: 12, 7: 12, 8: 15, 9: 16, 10: 16, 11: 18, 13: 21, 14: 22, 15: 23, 16: 25, 17: 26, 18: 27, 19: 28, 20: 28, 21: 29, 22: 31, 24: 21, 25: 21, 26: 21, 27: 21 }
SUDOKU_LINE_MAP = { 20: 16, 32: 27, 33: 28, 34: 29, 35: 30, 36: 30, 37: 31 }

FRACTIONAL_KNAPSACK_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    W = params.get("W", 50)
    wt = params.get("wt", [10, 20, 30])
    val = params.get("val", [60, 100, 120])
    n = len(val)
    
    items = []
    for i in range(n):
        items.append((val[i] / wt[i], wt[i], val[i], i))
        
    items.sort(reverse=True, key=lambda x: x[0])
    
    total_val = 0.0
    arr = [0.0] * n
    
    for i in range(n):
        ratio, weight, value, original_idx = items[i]
        if W >= weight:
            W -= weight
            total_val += value
            arr[original_idx] = 1.0
        else:
            fraction = W / weight
            total_val += value * fraction
            arr[original_idx] = fraction
            W = 0
            break
"""

HUFFMAN_CODE = """
import heapq

def execute(params):
    if not isinstance(params, dict): params = {}
    chars = params.get("chars", ["a", "b", "c", "d"])
    freqs = params.get("freqs", [5, 9, 12, 13])
    
    nodes = []
    graph = {c: {} for c in chars}
    
    for i in range(len(chars)):
        heapq.heappush(nodes, (freqs[i], i, chars[i]))
        
    internal_id = len(chars)
    while len(nodes) > 1:
        left = heapq.heappop(nodes)
        right = heapq.heappop(nodes)
        
        new_freq = left[0] + right[0]
        new_id = f"N{internal_id}"
        internal_id += 1
        
        graph[new_id] = {left[2]: left[0], right[2]: right[0]}
        
        heapq.heappush(nodes, (new_freq, internal_id, new_id))
"""

BELLMAN_FORD_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    start = params.get("start") if (isinstance(params, dict) and isinstance(params.get("start"), str)) else "0"
    nodes = list(graph.keys())
    
    dist = {n: float('inf') for n in nodes}
    dist[start] = 0
    path = []
    parent = {start: None}
    
    for _ in range(len(nodes) - 1):
        for u in nodes:
            for v, w in graph[u].items():
                if dist[u] != float('inf') and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u
                    
    for u in nodes:
        for v, w in graph[u].items():
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                pass
                
    for n in nodes:
        if parent.get(n) is not None:
            path.append((parent[n], n))
"""

FRACTIONAL_KNAPSACK_CPP = """
#include <vector>
#include <algorithm>
using namespace std;
struct Item { double ratio; int weight; int value; int id; };
bool compare(Item a, Item b) { return a.ratio > b.ratio; }
void execute(int W, vector<int> wt, vector<int> val, int n) {
    vector<Item> items(n);
    for(int i=0; i<n; i++) items[i] = {(double)val[i]/wt[i], wt[i], val[i], i};
    sort(items.begin(), items.end(), compare);
    vector<double> arr(n, 0.0);
    double total_val = 0.0;
    for (int i=0; i<n; i++) {
        if (W >= items[i].weight) {
            W -= items[i].weight;
            total_val += items[i].value;
            arr[items[i].id] = 1.0;
        } else {
            arr[items[i].id] = (double)W / items[i].weight;
            total_val += items[i].value * arr[items[i].id];
            break;
        }
    }
}
"""

HUFFMAN_CPP = """
#include <queue>
#include <vector>
#include <string>
using namespace std;
struct Node { int freq; string id; };
struct compare { bool operator()(Node a, Node b) { return a.freq > b.freq; } };
void execute(vector<string> chars, vector<int> freqs) {
    priority_queue<Node, vector<Node>, compare> pq;
    for(int i=0; i<chars.size(); i++) pq.push({freqs[i], chars[i]});
    int internal_id = chars.size();
    while (pq.size() > 1) {
        Node left = pq.top(); pq.pop();
        Node right = pq.top(); pq.pop();
        string new_id = "N" + to_string(internal_id++);
        pq.push({left.freq + right.freq, new_id});
    }
}
"""

BELLMAN_FORD_CPP = """
#include <vector>
#include <map>
using namespace std;
void execute(int V, int start, vector<vector<pair<int,int>>> graph) {
    vector<int> dist(V, 1e9);
    dist[start] = 0;
    for (int i = 0; i < V - 1; i++) {
        for (int u = 0; u < V; u++) {
            for (auto edge : graph[u]) {
                int v = edge.first, w = edge.second;
                if (dist[u] != 1e9 && dist[u] + w < dist[v])
                    dist[v] = dist[u] + w;
            }
        }
    }
}
"""

FRACTIONAL_KNAPSACK_PSEUDO = """
procedure FractionalKnapsack(W, wt, val)
    sort items by val/wt ratio in descending order
    total_val = 0
    for each item in sorted_items do
        if W >= item.wt then
            W = W - item.wt
            total_val = total_val + item.val
        else
            total_val = total_val + item.val * (W / item.wt)
            break
        end if
    end for
    return total_val
end procedure
"""

HUFFMAN_PSEUDO = """
procedure Huffman(C)
    n = |C|
    Q = C
    for i = 1 to n - 1 do
        allocate a new node z
        z.left = x = Extract-Min(Q)
        z.right = y = Extract-Min(Q)
        z.freq = x.freq + y.freq
        Insert(Q, z)
    end for
    return Extract-Min(Q)
end procedure
"""

BELLMAN_FORD_PSEUDO = """
procedure BellmanFord(G, w, s)
    Initialize-Single-Source(G, s)
    for i = 1 to |G.V| - 1 do
        for each edge (u, v) in G.E do
            Relax(u, v, w)
        end for
    end for
    for each edge (u, v) in G.E do
        if v.d > u.d + w(u, v) then
            return false
        end if
    end for
    return true
end procedure
"""

FRACTIONAL_KNAPSACK_LINE_MAP = { 18: 13, 19: 14, 20: 15, 21: 16, 23: 18, 24: 19, 25: 20 }
HUFFMAN_LINE_MAP = { 16: 12, 17: 13, 18: 14, 21: 15 }
BELLMAN_FORD_LINE_MAP = { 14: 11, 15: 12, 16: 13 }

FLOYD_WARSHALL_CODE = """
def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    nodes = list(graph.keys())
    n = len(nodes)
    
    dist_matrix = [[float('inf')] * n for _ in range(n)]
    
    for i in range(n):
        dist_matrix[i][i] = 0
        
    for i in range(n):
        u = nodes[i]
        for v, w in graph[u].items():
            j = nodes.index(v)
            dist_matrix[i][j] = w
            
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist_matrix[i][k] != float('inf') and dist_matrix[k][j] != float('inf'):
                    if dist_matrix[i][k] + dist_matrix[k][j] < dist_matrix[i][j]:
                        dist_matrix[i][j] = dist_matrix[i][k] + dist_matrix[k][j]
"""

FLOYD_WARSHALL_CPP = """
#include <vector>
#include <algorithm>
using namespace std;
void execute(int V, vector<vector<int>>& graph) {
    vector<vector<int>> dist = graph;
    for (int i = 0; i < V; i++)
        dist[i][i] = 0;
        
    for (int k = 0; k < V; k++) {
        for (int i = 0; i < V; i++) {
            for (int j = 0; j < V; j++) {
                if (dist[i][k] != 1e9 && dist[k][j] != 1e9) {
                    if (dist[i][k] + dist[k][j] < dist[i][j]) {
                        dist[i][j] = dist[i][k] + dist[k][j];
                    }
                }
            }
        }
    }
}
"""

FLOYD_WARSHALL_PSEUDO = """
procedure FloydWarshall(W)
    n = W.rows
    D = W
    for k = 1 to n do
        for i = 1 to n do
            for j = 1 to n do
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])
            end for
        end for
    end for
    return D
end procedure
"""

FLOYD_WARSHALL_LINE_MAP = { 11: 4, 12: 5, 13: 6, 14: 7 }

LINEAR_SEARCH_CODE = """
def execute(params):
    if isinstance(params, list):
        arr = params
        target = arr[len(arr)//2] if arr else 30
    elif isinstance(params, dict):
        arr = params.get("arr", [10, 20, 30, 40, 50])
        target = params.get("target", 30)
    else:
        arr = [10, 20, 30, 40, 50]
        target = 30

    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
"""

LINEAR_SEARCH_CPP = """
int linearSearch(int arr[], int n, int target) {
    for (int i = 0; i < n; i++) {
        if (arr[i] == target)
            return i;
    }
    return -1;
}
"""

LINEAR_SEARCH_PSEUDO = """
procedure linearSearch(A, target)
    for i = 0 to length(A) - 1 do
        if A[i] == target then
            return i
        end if
    end for
    return -1
end procedure
"""

LINEAR_SEARCH_LINE_MAP = { 12: 2, 13: 3, 14: 4, 15: 6 }

BINARY_SEARCH_CODE = """
def execute(params):
    if isinstance(params, list):
        arr = sorted(params)
        target = arr[len(arr)//2] if arr else 30
    elif isinstance(params, dict):
        arr = params.get("arr", [10, 20, 30, 40, 50])
        target = params.get("target", 30)
    else:
        arr = [10, 20, 30, 40, 50]
        target = 30

    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
"""

BINARY_SEARCH_CPP = """
int binarySearch(int arr[], int n, int target) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] == target)
            return mid;
        else if (arr[mid] < target)
            low = mid + 1;
        else
            high = mid - 1;
    }
    return -1;
}
"""

BINARY_SEARCH_PSEUDO = """
procedure binarySearch(A, target)
    low = 0, high = length(A) - 1
    while low <= high do
        mid = floor((low + high) / 2)
        if A[mid] == target then
            return mid
        else if A[mid] < target then
            low = mid + 1
        else
            high = mid - 1
        end if
    end while
    return -1
end procedure
"""

BINARY_SEARCH_LINE_MAP = { 13: 2, 14: 3, 15: 4, 16: 5, 18: 7, 20: 9 }

ALGORITHMS = [
    {
        "id": "linear-search",
        "name": "Linear Search",
        "category": "Searching",
        "time_complexity": {"best": "O(1)", "avg": "O(N)", "worst": "O(N)"},
        "space_complexity": "O(1)",
        "code": LINEAR_SEARCH_CODE,
        "cpp_code": LINEAR_SEARCH_CPP,
        "pseudocode": LINEAR_SEARCH_PSEUDO,
        "pseudo_line_map": {11: 2, 14: 4, 15: 5, 16: 8},
        "algorithm_desc": [
            "1. Start at the first element of the array.",
            "2. Compare the current element with the target.",
            "3. If current element equals target, return its index.",
            "4. If not equal, move to the next element and repeat.",
            "5. If end of array is reached without finding target, return -1."
        ],
        "line_map": LINEAR_SEARCH_LINE_MAP
    },
    {
        "id": "binary-search",
        "name": "Binary Search",
        "category": "Searching",
        "time_complexity": {"best": "O(1)", "avg": "O(log N)", "worst": "O(log N)"},
        "space_complexity": "O(1)",
        "code": BINARY_SEARCH_CODE,
        "cpp_code": BINARY_SEARCH_CPP,
        "pseudocode": BINARY_SEARCH_PSEUDO,
        "pseudo_line_map": {11: 2, 13: 3, 15: 4, 16: 5, 17: 6, 18: 7, 19: 8, 20: 9, 21: 10, 22: 11, 23: 14},
        "algorithm_desc": [
            "1. Find the middle element of the sorted array.",
            "2. Compare the middle element with the target value.",
            "3. If mid equals target, search is successful.",
            "4. If target is less than mid, search left half.",
            "5. If target is greater than mid, search right half.",
            "6. Repeat until target is found or search range is empty."
        ],
        "line_map": BINARY_SEARCH_LINE_MAP
    },
    {
        "id": "lcs",
        "name": "Longest Common Subsequence",
        "category": "Dynamic Programming",
        "time_complexity": {"best": "O(m*n)", "avg": "O(m*n)", "worst": "O(m*n)"},
        "space_complexity": "O(m*n)",
        "code": LCS_CODE,
        "cpp_code": LCS_CPP,
        "pseudocode": LCS_PSEUDO,
        "pseudo_line_map": {6: 3, 7: 4, 8: 5, 9: 6, 10: 7, 11: 8, 12: 9, 13: 10, 14: 11},
        "algorithm_desc": [
            "1. Create a DP table of size (m+1) x (n+1) where m and n are the lengths of the two strings.",
            "2. If characters match (s1[i-1] == s2[j-1]), add 1 to the diagonal value dp[i-1][j-1].",
            "3. If they don't match, take the maximum of the top cell (dp[i-1][j]) and left cell (dp[i][j-1]).",
            "4. The value in dp[m][n] is the length of the Longest Common Subsequence."
        ],
        "line_map": LCS_LINE_MAP
    },
    {
        "id": "0-1-knapsack",
        "name": "0-1 Knapsack",
        "category": "Dynamic Programming",
        "time_complexity": {"best": "O(n*W)", "avg": "O(n*W)", "worst": "O(n*W)"},
        "space_complexity": "O(n*W)",
        "code": KNAPSACK_CODE,
        "cpp_code": KNAPSACK_CPP,
        "pseudocode": KNAPSACK_PSEUDO,
        "pseudo_line_map": {7: 3, 8: 4, 9: 5, 10: 6, 11: 7, 12: 8, 13: 9, 14: 10},
        "algorithm_desc": [
            "1. Create a DP table of size (n+1) x (W+1) where n is the number of items and W is the capacity.",
            "2. For each item and weight, check if the item's weight is less than or equal to the current capacity.",
            "3. If yes, take the max of including the item (val + dp[i-1][w-wt]) or excluding it (dp[i-1][w]).",
            "4. If no, the item cannot be included, so just exclude it."
        ],
        "line_map": KNAPSACK_LINE_MAP
    },
    {
        "id": "kruskal",
        "name": "Kruskal's MST",
        "category": "Greedy Algorithms",
        "time_complexity": {"best": "O(E log V)", "avg": "O(E log V)", "worst": "O(E log V)"},
        "space_complexity": "O(V + E)",
        "code": KRUSKAL_CODE,
        "cpp_code": KRUSKAL_CPP,
        "pseudocode": KRUSKAL_PSEUDO,
        "pseudo_line_map": {21: 4, 25: 6, 29: 7, 30: 8, 31: 9},
        "algorithm_desc": [
            "1. Sort all the edges in non-decreasing order of their weight.",
            "2. Pick the smallest edge. Check if it forms a cycle with the spanning tree formed so far. If cycle is not formed, include this edge.",
            "3. Repeat step 2 until there are (V-1) edges in the spanning tree."
        ],
        "line_map": KRUSKAL_LINE_MAP
    },
    {
        "id": "prim",
        "name": "Prim's MST",
        "category": "Greedy Algorithms",
        "time_complexity": {"best": "O(E log V)", "avg": "O(E log V)", "worst": "O(E log V)"},
        "space_complexity": "O(V)",
        "code": PRIM_CODE,
        "cpp_code": PRIM_CPP,
        "pseudocode": PRIM_PSEUDO,
        "pseudo_line_map": {8: 3, 11: 4, 16: 5, 22: 6},
        "algorithm_desc": [
            "1. Initialize a tree with a single vertex, chosen arbitrarily from the graph.",
            "2. Grow the tree by one edge: of the edges that connect the tree to vertices not yet in the tree, find the minimum-weight edge, and transfer it to the tree.",
            "3. Repeat step 2 (until all vertices are in the tree)."
        ],
        "line_map": PRIM_LINE_MAP
    },
    {
        "id": "dijkstra",
        "name": "Dijkstra's Shortest Path",
        "category": "Greedy Algorithms",
        "time_complexity": {"best": "O(E log V)", "avg": "O(E log V)", "worst": "O(E log V)"},
        "space_complexity": "O(V)",
        "code": DIJKSTRA_CODE,
        "cpp_code": DIJKSTRA_CPP,
        "pseudocode": DIJKSTRA_PSEUDO,
        "pseudo_line_map": {9: 4, 14: 5, 24: 7, 28: 8, 29: 9, 30: 10},
        "algorithm_desc": [
            "1. Mark all nodes unvisited. Create a set of all the unvisited nodes called the unvisited set.",
            "2. Assign to every node a tentative distance value: set it to zero for our initial node and to infinity for all other nodes. Set the initial node as current.",
            "3. For the current node, consider all of its unvisited neighbors and calculate their tentative distances through the current node. Compare the newly calculated tentative distance to the current assigned value and assign the smaller one.",
            "4. When we are done considering all of the unvisited neighbors of the current node, mark the current node as visited and remove it from the unvisited set. A visited node will never be checked again.",
            "5. If the destination node has been marked visited or if the smallest tentative distance among the nodes in the unvisited set is infinity, then stop. The algorithm has finished.",
            "6. Otherwise, select the unvisited node that is marked with the smallest tentative distance, set it as the new 'current node', and go back to step 3."
        ],
        "line_map": DIJKSTRA_LINE_MAP
    },
    {
        "id": "bubble-sort",
        "name": "Bubble Sort",
        "category": "Sorting",
        "time_complexity": {"best": "O(n)", "avg": "O(n^2)", "worst": "O(n^2)"},
        "space_complexity": "O(1)",
        "code": BUBBLE_SORT_CODE,
        "cpp_code": BUBBLE_SORT_CPP,
        "pseudocode": BUBBLE_SORT_PSEUDO,
        "pseudo_line_map": {3: 3, 4: 4, 5: 6, 6: 7, 7: 8},
        "algorithm_desc": [
            "1. Start at the beginning of the array.",
            "2. Compare the first two elements. If the first is greater than the second, swap them.",
            "3. Move to the next pair and repeat step 2 until the end of the array. (The largest element 'bubbles' to the end).",
            "4. Repeat steps 1-3 for the remaining unsorted elements until no more swaps are needed."
        ],
        "line_map": BUBBLE_SORT_LINE_MAP
    },
    {
        "id": "counting-sort",
        "name": "Counting Sort",
        "category": "Linear-Time Sorting",
        "time_complexity": {"best": "O(n+k)", "avg": "O(n+k)", "worst": "O(n+k)"},
        "space_complexity": "O(n+k)",
        "code": COUNTING_SORT_CODE,
        "cpp_code": COUNTING_SORT_CPP,
        "pseudocode": COUNTING_SORT_PSEUDO,
        "algorithm_desc": [
            "1. Find the maximum element in the array.",
            "2. Initialize an array of length max+1 with all elements 0 to store the count of every element.",
            "3. Store the count of each element at their respective index in count array.",
            "4. Store cumulative sum of the elements of the count array.",
            "5. Find the index of each element of the original array in count array, and place the elements in output array."
        ],
        "line_map": COUNTING_SORT_LINE_MAP
    },
    {
        "id": "radix-sort",
        "name": "Radix Sort",
        "category": "Linear-Time Sorting",
        "time_complexity": {"best": "O(nk)", "avg": "O(nk)", "worst": "O(nk)"},
        "space_complexity": "O(n+k)",
        "code": RADIX_SORT_CODE,
        "cpp_code": RADIX_SORT_CPP,
        "pseudocode": RADIX_SORT_PSEUDO,
        "algorithm_desc": [
            "1. Find the maximum element in the array to know the number of digits.",
            "2. For each digit (from least significant to most significant), sort the array using a stable sort like Counting Sort."
        ],
        "line_map": RADIX_SORT_LINE_MAP
    },
    {
        "id": "n-queens",
        "name": "N-Queens",
        "category": "Backtracking",
        "time_complexity": {"best": "O(N!)", "avg": "O(N!)", "worst": "O(N!)"},
        "space_complexity": "O(N^2)",
        "code": N_QUEENS_CODE,
        "cpp_code": N_QUEENS_CPP,
        "pseudocode": N_QUEENS_PSEUDO,
        "pseudo_line_map": {2: 2, 4: 3, 5: 4, 9: 6, 10: 7, 19: 8, 20: 9, 21: 10, 22: 12, 23: 15},
        "algorithm_desc": [
            "1. Start in the leftmost column.",
            "2. If all queens are placed, return true.",
            "3. Try all rows in the current column. Do following for every tried row:",
            "  a. If the queen can be placed safely in this row, mark this [row, column] as part of the solution and recursively check if placing queen here leads to a solution.",
            "  b. If placing the queen in [row, column] leads to a solution, return true.",
            "  c. If placing queen doesn't lead to a solution, unmark this [row, column] (Backtrack) and go to step (a) to try other rows.",
            "4. If all rows have been tried and nothing worked, return false to trigger backtracking."
        ],
        "line_map": N_QUEENS_LINE_MAP
    },
    {
        "id": "sudoku",
        "name": "Sudoku Solver",
        "category": "Backtracking",
        "time_complexity": {"best": "O(9^(n*n))", "avg": "O(9^(n*n))", "worst": "O(9^(n*n))"},
        "space_complexity": "O(N^2)",
        "code": SUDOKU_CODE,
        "cpp_code": SUDOKU_CPP,
        "pseudocode": SUDOKU_PSEUDO,
        "pseudo_line_map": {9: 4, 35: 7, 36: 8, 37: 9, 38: 10, 39: 11, 40: 13, 42: 16},
        "algorithm_desc": [
            "1. Find an unassigned cell in the Sudoku grid.",
            "2. If there are no unassigned cells, the puzzle is solved.",
            "3. For the unassigned cell, try all numbers from 1 to 9.",
            "  a. If the number is safe (not present in the same row, column, or 3x3 subgrid), assign it to the cell.",
            "  b. Recursively try to fill the rest of the grid.",
            "  c. If the recursive call succeeds, return true.",
            "  d. If the recursive call fails, unassign the cell (Backtrack) and try the next number.",
            "4. If all numbers from 1 to 9 have been tried and none worked, return false to trigger backtracking."
        ],
        "line_map": SUDOKU_LINE_MAP
    },
    {
        "id": "fractional-knapsack",
        "name": "Fractional Knapsack",
        "category": "Greedy Algorithms",
        "time_complexity": {"best": "O(N log N)", "avg": "O(N log N)", "worst": "O(N log N)"},
        "space_complexity": "O(N)",
        "code": FRACTIONAL_KNAPSACK_CODE,
        "cpp_code": FRACTIONAL_KNAPSACK_CPP,
        "pseudocode": FRACTIONAL_KNAPSACK_PSEUDO,
        "pseudo_line_map": {11: 3, 15: 4, 18: 5, 20: 6, 21: 7, 22: 8, 24: 9, 29: 11},
        "algorithm_desc": [
            "1. Calculate the ratio (value/weight) for each item.",
            "2. Sort the items in decreasing order of the ratio.",
            "3. Iterate through the sorted items and add them to the knapsack.",
            "  a. If the item fits entirely, add its full value and subtract its weight from the capacity.",
            "  b. If the item doesn't fit entirely, add a fractional part of its value and set capacity to 0.",
            "4. The greedy choice is always picking the item with the highest value-to-weight ratio."
        ],
        "line_map": FRACTIONAL_KNAPSACK_LINE_MAP
    },
    {
        "id": "huffman",
        "name": "Huffman Codes",
        "category": "Greedy Algorithms",
        "time_complexity": {"best": "O(N log N)", "avg": "O(N log N)", "worst": "O(N log N)"},
        "space_complexity": "O(N)",
        "code": HUFFMAN_CODE,
        "cpp_code": HUFFMAN_CPP,
        "pseudocode": HUFFMAN_PSEUDO,
        "algorithm_desc": [
            "1. Create a leaf node for each unique character and build a min heap of all leaf nodes.",
            "2. Extract two nodes with the minimum frequency from the min heap.",
            "3. Create a new internal node with a frequency equal to the sum of the two nodes' frequencies.",
            "4. Make the first extracted node as its left child and the other extracted node as its right child.",
            "5. Add this node to the min heap.",
            "6. Repeat steps 2-5 until the heap contains only one node. The remaining node is the root node."
        ],
        "line_map": HUFFMAN_LINE_MAP
    },
    {
        "id": "bellman-ford",
        "name": "Bellman-Ford",
        "category": "Dynamic Programming",
        "time_complexity": {"best": "O(VE)", "avg": "O(VE)", "worst": "O(VE)"},
        "space_complexity": "O(V)",
        "code": BELLMAN_FORD_CODE,
        "cpp_code": BELLMAN_FORD_CPP,
        "pseudocode": BELLMAN_FORD_PSEUDO,
        "pseudo_line_map": {15: 5, 17: 6, 21: 9, 22: 10},
        "algorithm_desc": [
            "1. Initialize distance to source as 0 and to all other vertices as infinity.",
            "2. Relax all edges |V| - 1 times. A simple shortest path from src to any other vertex can have at-most |V| - 1 edges.",
            "  a. For every edge u-v with weight w, if dist[v] > dist[u] + w, update dist[v] = dist[u] + w.",
            "3. Check for negative weight cycles.",
            "  a. For every edge u-v with weight w, if dist[v] > dist[u] + w, then a negative weight cycle exists.",
            "  b. If a negative cycle exists, shortest paths are not well-defined."
        ],
        "line_map": BELLMAN_FORD_LINE_MAP
    },
    {
        "id": "floyd-warshall",
        "name": "Floyd-Warshall",
        "category": "Dynamic Programming",
        "time_complexity": {"best": "O(V^3)", "avg": "O(V^3)", "worst": "O(V^3)"},
        "space_complexity": "O(V^2)",
        "code": FLOYD_WARSHALL_CODE,
        "cpp_code": FLOYD_WARSHALL_CPP,
        "pseudocode": FLOYD_WARSHALL_PSEUDO,
        "pseudo_line_map": {19: 5, 20: 6, 21: 7, 24: 8},
        "algorithm_desc": [
            "1. Create a 2D matrix representing distances between all pairs of vertices.",
            "2. Initialize the matrix with edge weights for connected vertices and infinity for unconnected vertices.",
            "3. For each vertex k, consider it as an intermediate vertex in the path from i to j.",
            "4. For every pair (i, j), if dist[i][k] + dist[k][j] < dist[i][j], update dist[i][j].",
            "5. After considering all vertices as intermediate vertices, the matrix contains all-pairs shortest paths."
        ],
        "line_map": FLOYD_WARSHALL_LINE_MAP
    },
    {
        "id": "quick-sort",
        "name": "Quick Sort",
        "category": "Divide & Conquer",
        "time_complexity": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n^2)"},
        "space_complexity": "O(log N)",
        "code": QUICK_SORT_CODE,
        "cpp_code": QUICK_SORT_CPP,
        "pseudocode": QUICK_SORT_PSEUDO,
        "pseudo_line_map": {4: 12, 6: 14, 7: 15, 8: 16, 10: 20},
        "algorithm_desc": [
            "1. Pick an element from the array to be the 'pivot' (often the last element).",
            "2. Partition the array: reorder it so that all elements smaller than the pivot come before it, and all elements larger come after it.",
            "3. Recursively apply the above steps to the sub-array of smaller elements and the sub-array of larger elements.",
            "4. The base case of the recursion is arrays of size zero or one, which are always sorted."
        ],
        "line_map": QUICK_SORT_LINE_MAP
    },
    {
        "id": "merge-sort",
        "name": "Merge Sort",
        "category": "Divide & Conquer",
        "time_complexity": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)"},
        "space_complexity": "O(N)",
        "code": MERGE_SORT_CODE,
        "cpp_code": MERGE_SORT_CPP,
        "pseudocode": MERGE_SORT_PSEUDO,
        "pseudo_line_map": {2: 11, 3: 12, 4: 12, 5: 12, 6: 12, 7: 13, 8: 13, 9: 13, 10: 13, 11: 14, 12: 14, 13: 14, 14: 14, 15: 14, 16: 14, 17: 14, 18: 14, 19: 14, 20: 14, 21: 14, 22: 14, 23: 14, 24: 14, 25: 14, 26: 14, 27: 14, 28: 14, 29: 14, 31: 2, 32: 2, 33: 3, 34: 4, 35: 5, 36: 6, 37: 7, 39: 2},
        "algorithm_desc": [
            "1. Divide the unsorted array into n sub-arrays, each containing one element.",
            "2. Repeatedly merge sub-arrays to produce new sorted sub-arrays.",
            "3. During the merge, compare the elements of the two sub-arrays one by one and place them in sorted order.",
            "4. Continue merging until there is only one sorted array remaining."
        ],
        "line_map": MERGE_SORT_LINE_MAP
    },

    {
        "id": "insertion-sort",
        "name": "Insertion Sort",
        "category": "Sorting",
        "timeComplexity": "O(N^2)",
        "spaceComplexity": "O(1)",
        "description": "Builds the final sorted array one item at a time.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
""",
        "cpp_code": """void insertionSort(vector<int>& arr) {
    for (int i = 1; i < arr.size(); i++) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}""",
        "line_map": {4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7, 10: 9},
        "algorithm_desc": ['1. Start from the second element (index 1). The first element is trivially sorted.', "2. Pick the current element as the 'key'.", '3. Compare the key with elements to its left, shifting larger elements one position right.', '4. Insert the key into its correct sorted position.', '5. Repeat for all remaining elements.', 'Key Property: In-place, stable, O(n) best case on nearly sorted arrays.'],
        "pseudocode": """for i = 1 to n-1:
    key = A[i]
    j = i - 1
    while j >= 0 and A[j] > key:
        A[j+1] = A[j]
        j = j - 1
    A[j+1] = key""",
        "pseudo_line_map": {4: 1, 5: 2, 6: 3, 7: 4, 8: 5, 9: 6, 10: 7},
    },
    {
        "id": "selection-sort",
        "name": "Selection Sort",
        "category": "Sorting",
        "timeComplexity": "O(N^2)",
        "spaceComplexity": "O(1)",
        "description": "Sorts an array by repeatedly finding the minimum element.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
""",
        "cpp_code": """void selectionSort(vector<int>& arr) {
    for (int i = 0; i < arr.size(); i++) {
        int min_idx = i;
        for (int j = i+1; j < arr.size(); j++) {
            if (arr[j] < arr[min_idx])
                min_idx = j;
        }
        swap(arr[min_idx], arr[i]);
    }
}""",
        "line_map": {4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 8},
        "algorithm_desc": ['1. Divide the array into a sorted portion (left) and unsorted portion (right).', '2. Find the minimum element in the unsorted portion.', '3. Swap it with the first element of the unsorted portion.', '4. Move the boundary of the sorted portion one element to the right.', '5. Repeat until the entire array is sorted.', 'Key Property: Always makes O(n²) comparisons regardless of input order. Not stable.'],
        "pseudocode": """for i = 0 to n-1:
    min_idx = i
    for j = i+1 to n-1:
        if A[j] < A[min_idx]:
            min_idx = j
    swap A[min_idx] and A[i]""",
        "pseudo_line_map": {4: 1, 5: 2, 6: 3, 7: 4, 8: 5, 9: 6},
    },
    {
        "id": "bfs",
        "name": "Breadth-First Search (BFS)",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Explores the graph level by level.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    start = params.get("start", list(graph.keys())[0] if graph else "0")
    visited = set([start])
    queue = [start]
    path = []
    
    while queue:
        u = queue.pop(0)
        path.append(u)
        for v in graph.get(u, {}):
            if v not in visited:
                visited.add(v)
                queue.append(v)
""",
        "cpp_code": """void BFS(map<string, vector<string>>& graph, string start) {
    set<string> visited;
    queue<string> q;
    visited.insert(start);
    q.push(start);
    while (!q.empty()) {
        string u = q.front();
        q.pop();
        for (string v : graph[u]) {
            if (!visited.count(v)) {
                visited.insert(v);
                q.push(v);
            }
        }
    }
}""",
        "line_map": {4: 1, 5: 4, 6: 5, 9: 6, 10: 8, 12: 9, 13: 10, 14: 11},
        "algorithm_desc": ['1. Start from a source node. Mark it as visited and enqueue it.', '2. While the queue is not empty:', '  a. Dequeue a node u from the front of the queue.', '  b. For each neighbor v of u that has not been visited:', '    - Mark v as visited and enqueue v.', '3. BFS explores all nodes at distance d before distance d+1 (level-order traversal).', 'Key Property: Finds the shortest path in unweighted graphs. O(V + E) time.'],
        "pseudocode": """Q = new Queue()
Q.enqueue(start)
visited.add(start)
while Q is not empty:
    u = Q.dequeue()
    for each neighbor v of u:
        if v is not in visited:
            visited.add(v)
            Q.enqueue(v)""",
        "pseudo_line_map": {5: 3, 12: 6, 13: 7, 14: 8},
    },
    {
        "id": "dfs",
        "name": "Depth-First Search (DFS)",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Explores as far as possible along each branch before backtracking.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    start = params.get("start", list(graph.keys())[0] if graph else "0")
    visited = set()
    path = []
    
    def dfs_visit(u):
        visited.add(u)
        path.append(u)
        for v in graph.get(u, {}):
            if v not in visited:
                dfs_visit(v)
                
    dfs_visit(start)
""",
        "cpp_code": """void DFSVisit(map<string, vector<string>>& graph, string u, set<string>& visited) {
    visited.insert(u);
    for (string v : graph[u]) {
        if (!visited.count(v)) {
            DFSVisit(graph, v, visited);
        }
    }
}

void DFS(map<string, vector<string>>& graph, string start) {
    set<string> visited;
    DFSVisit(graph, start, visited);
}""",
        "line_map": {9: 2, 11: 3, 12: 4, 15: 10},
        "algorithm_desc": ['1. Start from a source node. Mark it as visited.', '2. Recursively visit each unvisited neighbor of the current node.', '3. Backtrack when a node has no unvisited neighbors.', '4. DFS goes as deep as possible before exploring siblings.', 'Key Property: Useful for cycle detection, topological sorting, and connected components. O(V + E) time.'],
        "pseudocode": """DFS_Visit(u):
    visited.add(u)
    for each neighbor v of u:
        if v is not in visited:
            DFS_Visit(v)

DFS(start):
    DFS_Visit(start)""",
        "pseudo_line_map": {8: 1, 9: 2, 11: 3, 12: 4, 13: 5, 15: 8},
    },
    {
        "id": "pre-order-traversal",
        "name": "Pre-Order Traversal",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Visits the current node first, then recursively visits all child subtrees (Root -> Left -> Right).",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {
        "0": {"1": 1, "2": 1},
        "1": {"3": 1, "4": 1},
        "2": {"5": 1, "6": 1},
        "3": {}, "4": {}, "5": {}, "6": {}
    }
    start = params.get("start", list(graph.keys())[0] if graph else "0")
    visited = set()
    path = []
    
    def preorder_visit(u):
        visited.add(u)
        path.append(u)
        for v in graph.get(u, {}):
            if v not in visited:
                preorder_visit(v)
                
    preorder_visit(start)
""",
        "cpp_code": """void PreOrderVisit(map<string, vector<string>>& graph, string u, set<string>& visited, vector<string>& path) {
    visited.insert(u);
    path.push_back(u); // Visit Root first
    for (string v : graph[u]) {
        if (!visited.count(v)) {
            PreOrderVisit(graph, v, visited, path);
        }
    }
}

void PreOrder(map<string, vector<string>>& graph, string start) {
    set<string> visited;
    vector<string> path;
    PreOrderVisit(graph, start, visited, path);
}""",
        "line_map": {14: 2, 15: 3, 16: 4, 17: 5, 20: 11},
        "algorithm_desc": [
            '1. Start at the root/source node. Mark it as visited and process it first (Root).',
            '2. For each unvisited neighbor/child, recursively perform Pre-Order traversal.',
            '3. Order of execution: Root -> Left Subtree -> Right Subtree.',
            '4. Used for tree cloning, prefix expression evaluation, and hierarchical tree serialization.',
            'Key Property: Node u is processed BEFORE exploring any of its children. O(V + E) time.'
        ],
        "pseudocode": """PreOrder_Visit(u):
    visited.add(u)
    path.append(u)    // Visit root first
    for each neighbor v of u:
        if v is not in visited:
            PreOrder_Visit(v)

PreOrder(start):
    PreOrder_Visit(start)""",
        "pseudo_line_map": {13: 1, 14: 2, 15: 3, 16: 4, 17: 5, 18: 6, 20: 9},
    },
    {
        "id": "in-order-traversal",
        "name": "In-Order Traversal",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Recursively visits left child branches, processes the current node, then visits right child branches (Left -> Root -> Right).",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {
        "0": {"1": 1, "2": 1},
        "1": {"3": 1, "4": 1},
        "2": {"5": 1, "6": 1},
        "3": {}, "4": {}, "5": {}, "6": {}
    }
    start = params.get("start", list(graph.keys())[0] if graph else "0")
    visited = set()
    path = []
    
    def inorder_visit(u):
        visited.add(u)
        neighbors = [v for v in graph.get(u, {}).keys() if v not in visited]
        mid = len(neighbors) // 2 if len(neighbors) > 0 else 0
        
        for i in range(mid):
            v = neighbors[i]
            if v not in visited:
                inorder_visit(v)
                
        path.append(u)
        
        for i in range(mid, len(neighbors)):
            v = neighbors[i]
            if v not in visited:
                inorder_visit(v)
                
    inorder_visit(start)
""",
        "cpp_code": """void InOrderVisit(map<string, vector<string>>& graph, string u, set<string>& visited, vector<string>& path) {
    visited.insert(u);
    vector<string> neighbors;
    for (string v : graph[u]) {
        if (!visited.count(v)) neighbors.push_back(v);
    }
    int mid = neighbors.size() / 2;
    for (int i = 0; i < mid; i++) {
        InOrderVisit(graph, neighbors[i], visited, path);
    }
    path.push_back(u); // Visit current node in between left and right children
    for (int i = mid; i < neighbors.size(); i++) {
        InOrderVisit(graph, neighbors[i], visited, path);
    }
}

void InOrder(map<string, vector<string>>& graph, string start) {
    set<string> visited;
    vector<string> path;
    InOrderVisit(graph, start, visited, path);
}""",
        "line_map": {14: 2, 15: 4, 16: 7, 18: 8, 19: 9, 23: 11, 25: 12, 26: 13},
        "algorithm_desc": [
            '1. Recursively visit the left subtree / first half of child branches.',
            '2. Process / visit the current node u (Root).',
            '3. Recursively visit the right subtree / second half of child branches.',
            '4. Order of execution: Left Subtree -> Root -> Right Subtree.',
            'Key Property: On Binary Search Trees (BST), visits nodes in sorted non-decreasing order. O(V + E) time.'
        ],
        "pseudocode": """InOrder_Visit(u):
    visited.add(u)
    children = unvisited neighbors of u
    mid = length(children) / 2
    for i = 0 to mid - 1:
        InOrder_Visit(children[i])
    path.append(u)     // Visit current node in between
    for i = mid to length(children) - 1:
        InOrder_Visit(children[i])

InOrder(start):
    InOrder_Visit(start)""",
        "pseudo_line_map": {13: 1, 14: 2, 18: 5, 21: 6, 23: 7, 25: 8, 28: 9, 30: 12},
    },
    {
        "id": "post-order-traversal",
        "name": "Post-Order Traversal",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Recursively visits all child subtrees first before processing the current node (Left -> Right -> Root).",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {
        "0": {"1": 1, "2": 1},
        "1": {"3": 1, "4": 1},
        "2": {"5": 1, "6": 1},
        "3": {}, "4": {}, "5": {}, "6": {}
    }
    start = params.get("start", list(graph.keys())[0] if graph else "0")
    visited = set()
    path = []
    
    def postorder_visit(u):
        visited.add(u)
        for v in graph.get(u, {}):
            if v not in visited:
                postorder_visit(v)
        path.append(u)
                
    postorder_visit(start)
""",
        "cpp_code": """void PostOrderVisit(map<string, vector<string>>& graph, string u, set<string>& visited, vector<string>& path) {
    visited.insert(u);
    for (string v : graph[u]) {
        if (!visited.count(v)) {
            PostOrderVisit(graph, v, visited, path);
        }
    }
    path.push_back(u); // Visit current node AFTER all children are explored
}

void PostOrder(map<string, vector<string>>& graph, string start) {
    set<string> visited;
    vector<string> path;
    PostOrderVisit(graph, start, visited, path);
}""",
        "line_map": {14: 2, 15: 3, 16: 4, 18: 8, 20: 11},
        "algorithm_desc": [
            '1. Recursively visit all child subtrees (left to right) first.',
            '2. Process / visit current node u ONLY AFTER all descendants have been explored.',
            '3. Order of execution: Left Subtree -> Right Subtree -> Root.',
            '4. Used for bottom-up operations like tree deletion, postfix math expression evaluation, and directory size calculations.',
            'Key Property: Bottom-up processing guarantees children are evaluated before parents. O(V + E) time.'
        ],
        "pseudocode": """PostOrder_Visit(u):
    visited.add(u)
    for each neighbor v of u:
        if v is not in visited:
            PostOrder_Visit(v)
    path.append(u)    // Visit root AFTER exploring all children

PostOrder(start):
    PostOrder_Visit(start)""",
        "pseudo_line_map": {13: 1, 14: 2, 15: 3, 16: 4, 17: 5, 18: 6, 20: 9},
    },
    {
        "id": "naive-string-matching",
        "name": "Naive String Matching",
        "category": "String Matching",
        "timeComplexity": "O(N * M)",
        "spaceComplexity": "O(1)",
        "description": "Checks for pattern presence by sliding it one character at a time.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    text = params.get("text", "ABABDABACDABABCABAB")
    pattern = params.get("pattern", "ABABCABAB")
    n = len(text)
    m = len(pattern)
    grid = [list(text), list(pattern) + [' '] * (n - m)]
    for i in range(n - m + 1):
        grid = [list(text), [' '] * i + list(pattern) + [' '] * (n - m - i)]
        match = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            return i
    return -1
""",
        "cpp_code": """int naiveMatch(string text, string pattern) {
    int n = text.length(), m = pattern.length();
    for (int i = 0; i <= n - m; i++) {
        bool match = true;
        for (int j = 0; j < m; j++) {
            if (text[i + j] != pattern[j]) {
                match = false; break;
            }
        }
        if (match) return i;
    }
    return -1;
}""",
        "line_map": {7: 2, 8: 3, 10: 4, 11: 5, 12: 6, 14: 7, 15: 10, 17: 12},
        "algorithm_desc": ['1. Slide the pattern over the text one position at a time.', '2. For each position i in the text (from 0 to n-m):', '  a. Compare the pattern with the substring text[i..i+m-1] character by character.', '  b. If all characters match, report a match at position i.', '  c. If any character mismatches, move to the next position.', '3. Time Complexity: O((n-m+1) * m) in the worst case.'],
        "pseudocode": """for i = 0 to n - m:
    match = true
    for j = 0 to m - 1:
        if text[i+j] != pattern[j]:
            match = false
            break
    if match: return i
return -1""",
        "pseudo_line_map": {8: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 6, 15: 7, 17: 8},
    },
    {
        "id": "topological-sort",
        "name": "Topological Sort",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Linear ordering of vertices such that for every directed edge u-v, u comes before v.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    visited = set()
    path = []
    stack = []
    
    def dfs(u):
        visited.add(u)
        path.append(u)
        for v in graph.get(u, {}):
            if v not in visited:
                dfs(v)
        stack.append(u)
        
    for node in graph.keys():
        if node not in visited:
            dfs(node)
            
    return stack[::-1]
""",
        "cpp_code": """void dfs(string u, map<string, vector<string>>& graph, set<string>& visited, vector<string>& stack) {
    visited.insert(u);
    for (string v : graph[u]) {
        if (!visited.count(v)) dfs(v, graph, visited, stack);
    }
    stack.push_back(u);
}

vector<string> topSort(map<string, vector<string>> graph) {
    set<string> visited;
    vector<string> stack;
    for (auto const& [node, edges] : graph) {
        if (!visited.count(node)) dfs(node, graph, visited, stack);
    }
    reverse(stack.begin(), stack.end());
    return stack;
}""",
        "line_map": {8: 1, 9: 2, 11: 3, 12: 4, 14: 6, 16: 12, 17: 13, 20: 16},
        "algorithm_desc": ['1. Only applicable to Directed Acyclic Graphs (DAGs).', '2. Perform DFS from each unvisited vertex.', '3. After all descendants of a vertex are fully explored (DFS post-order), push it onto a stack.', '4. Pop all vertices from the stack to get the topological order.', 'Key Property: For every directed edge u → v, u appears before v in the ordering. O(V + E) time.'],
        "pseudocode": """dfs(u):
    visited.add(u)
    for each neighbor v of u:
        if v not in visited: dfs(v)
    stack.push(u)

topSort():
    for each vertex v:
        if v not in visited: dfs(v)
    return stack.reverse()""",
        "pseudo_line_map": {8: 1, 9: 2, 11: 3, 12: 4, 14: 5, 17: 9, 20: 10},
    },
    {
        "id": "coin-change",
        "name": "Coin Change",
        "category": "Dynamic Programming",
        "timeComplexity": "O(amount * coins)",
        "spaceComplexity": "O(amount)",
        "description": "Finds the minimum number of coins to make a given amount.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    coins = params.get("coins", [1, 2, 5])
    amount = params.get("amount", 11)
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
""",
        "cpp_code": """int coinChange(vector<int>& coins, int amount) {
    vector<int> dp(amount + 1, INT_MAX);
    dp[0] = 0;
    for (int i = 1; i <= amount; i++) {
        for (int coin : coins) {
            if (i - coin >= 0 && dp[i - coin] != INT_MAX) {
                dp[i] = min(dp[i], dp[i - coin] + 1);
            }
        }
    }
    return dp[amount] == INT_MAX ? -1 : dp[amount];
}""",
        "line_map": {5: 2, 6: 3, 7: 4, 8: 5, 9: 6, 10: 7, 11: 11},
        "algorithm_desc": ['1. Create a DP table dp[0..amount] where dp[i] = minimum coins needed to make amount i.', '2. Initialize dp[0] = 0 (zero coins needed for amount 0), all others = infinity.', '3. For each amount i from 1 to target:', '  a. For each coin denomination c:', '    - If c <= i, then dp[i] = min(dp[i], dp[i - c] + 1).', '4. dp[amount] gives the answer. If dp[amount] = infinity, no solution exists.', 'Key Property: Bottom-up DP. O(amount × number_of_coins) time.'],
        "pseudocode": """dp = array of size (amount + 1) filled with Infinity
dp[0] = 0
for i = 1 to amount:
    for each coin in coins:
        if i - coin >= 0:
            dp[i] = min(dp[i], dp[i - coin] + 1)
return dp[amount]""",
        "pseudo_line_map": {6: 2, 7: 3, 8: 4, 9: 5, 10: 6, 11: 7},
    },
    {
        "id": "heap-sort",
        "name": "Heap Sort",
        "category": "Sorting",
        "timeComplexity": "O(N log N)",
        "spaceComplexity": "O(1)",
        "description": "Sorts an array by converting it into a max heap, then extracting the maximum element.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    def heapify(n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n and arr[l] > arr[largest]:
            largest = l
        if r < n and arr[r] > arr[largest]:
            largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(n, largest)

    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(i, 0)
""",
        "cpp_code": """void heapify(vector<int>& arr, int n, int i) {
    int largest = i, l = 2*i+1, r = 2*i+2;
    if (l < n && arr[l] > arr[largest]) largest = l;
    if (r < n && arr[r] > arr[largest]) largest = r;
    if (largest != i) {
        swap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}
void heapSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = n/2 - 1; i >= 0; i--) heapify(arr, n, i);
    for (int i = n-1; i > 0; i--) {
        swap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}""",
        "algorithm_desc": ['1. Build a max-heap from the input array (heapify all non-leaf nodes bottom-up).', '2. The root of the heap is the maximum element.', '3. Swap the root with the last element of the heap, reducing heap size by 1.', '4. Restore the max-heap property by calling heapify on the root.', '5. Repeat steps 3-4 until the heap size is 1.', 'Key Property: In-place, O(n log n) in all cases, but not stable.'],
        "pseudocode": """function heapify(A, n, i):
    largest = i
    left = 2*i + 1
    right = 2*i + 2
    if left < n and A[left] > A[largest]: largest = left
    if right < n and A[right] > A[largest]: largest = right
    if largest != i:
        swap(A[i], A[largest])
        heapify(A, n, largest)

for i = n/2 - 1 down to 0: heapify(A, n, i)
for i = n-1 down to 1:
    swap(A[0], A[i])
    heapify(A, i, 0)""",
        "pseudo_line_map": {4: 1, 5: 2, 6: 3, 7: 4, 8: 5, 10: 6, 12: 7, 13: 8, 14: 9, 18: 11, 19: 12, 20: 13, 21: 14},
        "line_map": {
            4: 1, 5: 2, 6: 2, 7: 2, 8: 3, 9: 3, 10: 4, 11: 4, 12: 5, 13: 6, 14: 7, 16: 11, 17: 12, 18: 12, 19: 13, 20: 14, 21: 15
        }
    },
    {
        "id": "edit-distance",
        "name": "Edit Distance",
        "category": "Dynamic Programming",
        "timeComplexity": "O(N * M)",
        "spaceComplexity": "O(N * M)",
        "description": "Finds the minimum number of operations to convert one string into another.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    word1 = params.get("word1", "horse")
    word2 = params.get("word2", "ros")
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0:
                dp[i][j] = j
            elif j == 0:
                dp[i][j] = i
            elif word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i][j-1], dp[i-1][j], dp[i-1][j-1])
    return dp[m][n]
""",
        "cpp_code": """int minDistance(string word1, string word2) {
    int m = word1.size(), n = word2.size();
    vector<vector<int>> dp(m + 1, vector<int>(n + 1));
    for (int i = 0; i <= m; i++) {
        for (int j = 0; j <= n; j++) {
            if (i == 0) dp[i][j] = j;
            else if (j == 0) dp[i][j] = i;
            else if (word1[i-1] == word2[j-1]) dp[i][j] = dp[i-1][j-1];
            else dp[i][j] = 1 + min({dp[i][j-1], dp[i-1][j], dp[i-1][j-1]});
        }
    }
    return dp[m][n];
}""",
        "line_map": {5: 2, 6: 3, 7: 4, 8: 5, 10: 6, 12: 7, 13: 8, 16: 9, 17: 12},
        "algorithm_desc": ['1. Create a DP table dp[i][j] = minimum edits to convert word1[0..i-1] to word2[0..j-1].', '2. Base cases: dp[i][0] = i (delete all), dp[0][j] = j (insert all).', '3. For each cell dp[i][j]:', '  a. If word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1] (no edit needed).', '  b. Otherwise: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) — choose the cheapest among delete, insert, or replace.', 'Key Property: Classic DP problem. O(m × n) time and space.'],
        "pseudocode": """for i = 0 to m:
    for j = 0 to n:
        if i == 0: dp[i][j] = j
        else if j == 0: dp[i][j] = i
        else if word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1]
        else: dp[i][j] = 1 + min(dp[i][j-1], dp[i-1][j], dp[i-1][j-1])
return dp[m][n]""",
        "pseudo_line_map": {7: 1, 8: 2, 10: 3, 12: 4, 13: 5, 16: 6, 17: 7},
    },
    {
        "id": "longest-increasing-subsequence",
        "name": "Longest Increasing Subsequence",
        "category": "Dynamic Programming",
        "timeComplexity": "O(N^2)",
        "spaceComplexity": "O(N)",
        "description": "Finds the length of the longest strictly increasing subsequence in an array.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    n = len(arr)
    if not arr: return 0
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
""",
        "cpp_code": """int lengthOfLIS(vector<int>& arr) {
    if (arr.empty()) return 0;
    vector<int> dp(arr.size(), 1);
    int res = 1;
    for (int i = 1; i < arr.size(); i++) {
        for (int j = 0; j < i; j++) {
            if (arr[i] > arr[j]) dp[i] = max(dp[i], dp[j] + 1);
        }
        res = max(res, dp[i]);
    }
    return res;
}""",
        "line_map": {4: 1, 5: 2, 6: 3, 7: 5, 8: 6, 9: 7, 10: 9, 11: 11},
        "algorithm_desc": ['1. Create a DP array dp[i] = length of the longest increasing subsequence ending at index i.', '2. Initialize all dp[i] = 1 (each element is a subsequence of length 1).', '3. For each element i, check all previous elements j < i:', '  a. If arr[j] < arr[i], then dp[i] = max(dp[i], dp[j] + 1).', '4. The answer is max(dp[0..n-1]).', 'Key Property: O(n²) DP approach. Can be optimized to O(n log n) using binary search with patience sorting.'],
        "pseudocode": """dp = array of ones of size n
for i = 1 to n-1:
    for j = 0 to i-1:
        if arr[i] > arr[j]:
            dp[i] = max(dp[i], dp[j] + 1)
return max(dp)""",
        "pseudo_line_map": {6: 1, 7: 2, 8: 3, 9: 4, 10: 5, 11: 6},
    },
    {
        "id": "activity-selection",
        "name": "Activity Selection",
        "category": "Greedy Algorithms",
        "timeComplexity": "O(N log N)",
        "spaceComplexity": "O(N)",
        "description": "Selects the maximum number of non-overlapping activities.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    start = params.get("start", [1, 3, 0, 5, 8, 5])
    finish = params.get("finish", [2, 4, 6, 7, 9, 9])
    activities = sorted(list(zip(start, finish)), key=lambda x: x[1])
    arr = [activities[0][0]] # Using arr to visualize selected
    last_finish = activities[0][1]
    for i in range(1, len(activities)):
        if activities[i][0] >= last_finish:
            arr.append(activities[i][0])
            last_finish = activities[i][1]
    return arr
""",
        "cpp_code": """vector<int> activitySelection(vector<int> start, vector<int> finish) {
    vector<pair<int, int>> activities;
    for(int i=0; i<start.size(); i++) activities.push_back({finish[i], start[i]});
    sort(activities.begin(), activities.end());
    vector<int> arr = {activities[0].second}; // Using arr to visualize selected
    int last_finish = activities[0].first;
    for (int i = 1; i < activities.size(); i++) {
        if (activities[i].second >= last_finish) {
            arr.push_back(activities[i].second);
            last_finish = activities[i].first;
        }
    }
    return arr;
}""",
        "line_map": {5: 3, 6: 5, 7: 6, 8: 7, 9: 8, 10: 9, 11: 10, 12: 13},
        "algorithm_desc": ['1. Sort activities by their finish times in ascending order.', '2. Select the first activity (earliest finish time).', '3. For each remaining activity:', '  a. If its start time >= the finish time of the last selected activity, select it.', '  b. Otherwise, skip it.', '4. The greedy choice of earliest finish time guarantees the maximum number of non-overlapping activities.', 'Key Property: O(n log n) time (dominated by sorting). Classic greedy algorithm.'],
        "pseudocode": """Sort activities by finish time
count = 1, last_finish = finish[0]
for i = 1 to n-1:
    if start[i] >= last_finish:
        count++
        last_finish = finish[i]
return count""",
        "pseudo_line_map": {7: 2, 8: 3, 9: 4, 11: 6, 12: 7},
    },
    {
        "id": "kmp-string-matching",
        "name": "KMP String Matching",
        "category": "String Matching",
        "timeComplexity": "O(N + M)",
        "spaceComplexity": "O(M)",
        "description": "Knuth-Morris-Pratt algorithm searches for occurrences of a word within a main text string.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    text = params.get("text", "ABABDABACDABABCABAB")
    pattern = params.get("pattern", "ABABCABAB")
    n, m = len(text), len(pattern)
    arr = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]: j = arr[j-1]
        if pattern[i] == pattern[j]: j += 1
        arr[i] = j
    grid = [list(text), list(pattern) + [' '] * (n - m)]
    j = 0
    for i in range(n):
        while j > 0 and text[i] != pattern[j]: j = arr[j-1]
        if text[i] == pattern[j]: j += 1
        if j == m:
            grid = [list(text), [' '] * (i - m + 1) + list(pattern) + [' '] * (n - i - 1)]
            return i - m + 1
    return -1
""",
        "cpp_code": """int kmpMatch(string text, string pattern) {
    int n = text.length(), m = pattern.length();
    vector<int> lps(m, 0);
    for (int i = 1, len = 0; i < m; ) {
        if (pattern[i] == pattern[len]) lps[i++] = ++len;
        else if (len > 0) len = lps[len - 1];
        else lps[i++] = 0;
    }
    for (int i = 0, j = 0; i < n; ) {
        if (pattern[j] == text[i]) { i++; j++; }
        if (j == m) return i - j;
        else if (i < n && pattern[j] != text[i]) {
            if (j > 0) j = lps[j - 1];
            else i++;
        }
    }
    return -1;
}""",
        "line_map": {5: 2, 6: 3, 8: 4, 10: 5, 14: 9, 16: 10, 17: 11, 18: 12, 20: 17},
        "algorithm_desc": ['1. Preprocess the pattern to build a failure function (LPS array) that tracks the longest proper prefix which is also a suffix.', '2. Use the LPS array to skip redundant comparisons when a mismatch occurs.', '3. Traverse the text with pointer i and pattern with pointer j:', '  a. If text[i] == pattern[j], advance both pointers.', '  b. If j == m (full match), record the match and set j = LPS[j-1].', '  c. If mismatch and j > 0, set j = LPS[j-1] (skip ahead using failure function).', '  d. If mismatch and j == 0, advance i only.', 'Key Property: O(n + m) time — never re-examines text characters.'],
        "pseudocode": """Compute LPS array for pattern
j = 0
for i = 0 to n-1:
    while j > 0 and text[i] != pattern[j]: j = LPS[j-1]
    if text[i] == pattern[j]: j++
    if j == m: return i - m + 1
return -1""",
        "pseudo_line_map": {7: 2, 14: 3, 15: 4, 16: 5, 17: 6, 20: 7},
    },
    {
        "id": "subset-sum",
        "name": "Subset Sum",
        "category": "Dynamic Programming",
        "timeComplexity": "O(N * sum)",
        "spaceComplexity": "O(N * sum)",
        "description": "Determines if there is a subset of the given array with sum equal to a given sum.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    target_sum = params.get("target_sum", sum(arr)//2 if arr else 0)
    n = len(arr)
    dp = [[False] * (target_sum + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = True
    for i in range(1, n + 1):
        for j in range(1, target_sum + 1):
            if j < arr[i - 1]:
                dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = dp[i - 1][j] or dp[i - 1][j - arr[i - 1]]
    return dp[n][target_sum]
""",
        "cpp_code": """bool isSubsetSum(vector<int> arr, int n, int sum) {
    vector<vector<bool>> dp(n + 1, vector<bool>(sum + 1, false));
    for (int i = 0; i <= n; i++) dp[i][0] = true;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= sum; j++) {
            if (j < arr[i - 1]) dp[i][j] = dp[i - 1][j];
            else dp[i][j] = dp[i - 1][j] || dp[i - 1][j - arr[i - 1]];
        }
    }
    return dp[n][sum];
}""",
        "line_map": {5: 1, 6: 2, 7: 3, 9: 4, 10: 5, 11: 6, 14: 7, 15: 10},
        "algorithm_desc": ['1. Create a DP table dp[i][j] = true if a subset of the first i elements sums to j.', '2. Base case: dp[i][0] = true (empty subset sums to 0).', '3. For each element i and each sum j:', '  a. Exclude element i: dp[i][j] = dp[i-1][j].', '  b. Include element i (if arr[i-1] <= j): dp[i][j] = dp[i][j] OR dp[i-1][j - arr[i-1]].', '4. dp[n][target_sum] gives the answer.', 'Key Property: Pseudo-polynomial O(n × target_sum) time. NP-complete in general.'],
        "pseudocode": """dp[i][j] = true if sum j can be formed using first i elements
for i = 0 to n: dp[i][0] = true
for i = 1 to n:
    for j = 1 to target_sum:
        if j < arr[i-1]: dp[i][j] = dp[i-1][j]
        else: dp[i][j] = dp[i-1][j] or dp[i-1][j - arr[i-1]]
return dp[n][target_sum]""",
        "pseudo_line_map": {7: 2, 9: 3, 10: 4, 11: 5, 14: 6, 15: 7},
    },
    {
        "id": "rabin-karp",
        "name": "Rabin-Karp String Matching",
        "category": "String Matching",
        "timeComplexity": "O(N + M)",
        "spaceComplexity": "O(1)",
        "description": "Uses hashing to find a pattern string in a text string.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    text = params.get("text", "ABABDABACDABABCABAB")
    pattern = params.get("pattern", "ABABCABAB")
    n, m = len(text), len(pattern)
    if m == 0 or n < m: return -1
    d, q = 256, 101
    h = pow(d, m-1) % q
    p_hash, t_hash = 0, 0
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q
    grid = [list(text), list(pattern) + [' '] * (n - m)]
    for i in range(n - m + 1):
        grid = [list(text), [' '] * i + list(pattern) + [' '] * (n - m - i)]
        if p_hash == t_hash:
            if text[i:i+m] == pattern:
                return i
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q
            if t_hash < 0: t_hash += q
    return -1
""",
        "cpp_code": """int rabinKarp(string text, string pattern) {
    int n = text.length(), m = pattern.length();
    int d = 256, q = 101, h = 1, p = 0, t = 0;
    for (int i = 0; i < m - 1; i++) h = (h * d) % q;
    for (int i = 0; i < m; i++) {
        p = (d * p + pattern[i]) % q;
        t = (d * t + text[i]) % q;
    }
    for (int i = 0; i <= n - m; i++) {
        if (p == t) {
            bool match = true;
            for (int j = 0; j < m; j++) {
                if (text[i+j] != pattern[j]) { match = false; break; }
            }
            if (match) return i;
        }
        if (i < n - m) {
            t = (d * (t - text[i] * h) + text[i + m]) % q;
            if (t < 0) t += q;
        }
    }
    return -1;
}""",
        "line_map": {5: 2, 7: 3, 8: 4, 10: 5, 11: 6, 12: 7, 14: 9, 17: 13, 19: 17, 20: 18, 21: 19, 22: 22},
        "algorithm_desc": ['1. Compute the hash value of the pattern and the first window of the text.', '2. Slide the window over the text one character at a time:', '  a. If the hash values match, verify by comparing characters one by one (to handle hash collisions).', '  b. If confirmed, report a match.', '3. Compute the hash of the next window using a rolling hash to avoid recomputation: O(1) per slide.', 'Key Property: O(n + m) average time, O(nm) worst case due to hash collisions. Excellent for multi-pattern search.'],
        "pseudocode": """Compute hash for pattern and first window of text
for i = 0 to n - m:
    if pattern_hash == text_hash:
        if text[i..i+m-1] == pattern: return i
    if i < n - m:
        update text_hash to next window
return -1""",
        "pseudo_line_map": {14: 2, 17: 4, 19: 5, 22: 7},
    },
    {
        "id": "disjoint-set",
        "name": "Disjoint Set (Union-Find)",
        "category": "Advanced Data Structures",
        "timeComplexity": "O(α(N))",
        "spaceComplexity": "O(N)",
        "description": "Tracks a set of elements partitioned into a number of disjoint subsets.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    n = params.get("n", 5)
    arr = list(range(n)) # parent array
    rank = [0] * n
    def find(i):
        if arr[i] == i: return i
        arr[i] = find(arr[i])
        return arr[i]
    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            if rank[root_i] < rank[root_j]:
                arr[root_i] = root_j
            elif rank[root_i] > rank[root_j]:
                arr[root_j] = root_i
            else:
                arr[root_j] = root_i
                rank[root_i] += 1
    operations = params.get("operations", [(0, 1), (1, 2), (3, 4)])
    for item in operations:
        if isinstance(item, (list, tuple)):
            if len(item) == 2 and isinstance(item[0], int) and isinstance(item[1], int):
                union(item[0], item[1])
            elif len(item) >= 3 and item[0] == "union" and isinstance(item[1], int) and isinstance(item[2], int):
                union(item[1], item[2])
            elif len(item) >= 2 and item[0] == "find" and isinstance(item[1], int):
                find(item[1])
    return arr
""",
        "cpp_code": """int find(int i, vector<int>& parent) {
    if (parent[i] == i) return i;
    return parent[i] = find(parent[i], parent);
}
void unionSet(int i, int j, vector<int>& parent, vector<int>& rank) {
    int root_i = find(i, parent), root_j = find(j, parent);
    if (root_i != root_j) {
        if (rank[root_i] < rank[root_j]) parent[root_i] = root_j;
        else if (rank[root_i] > rank[root_j]) parent[root_j] = root_i;
        else { parent[root_j] = root_i; rank[root_i]++; }
    }
}""",
        "line_map": {6: 1, 7: 2, 8: 3, 10: 5, 11: 6, 13: 7, 14: 8, 16: 9, 20: 10},
        "algorithm_desc": ['1. Union-Find data structure. Each element starts as its own set (parent[i] = i).', '2. Find(x): Follow parent pointers to the root. Apply path compression: make every node point directly to the root.', '3. Union(x, y): Merge the sets containing x and y. Use union by rank: attach the shorter tree under the taller tree.', '4. With both optimizations, amortized time per operation is nearly O(1) — specifically O(α(n)), the inverse Ackermann function.', "Key Property: Essential for Kruskal's MST and connectivity queries."],
        "pseudocode": """Find(i):
    if parent[i] == i: return i
    parent[i] = Find(parent[i])
    return parent[i]

Union(i, j):
    root_i = Find(i)
    root_j = Find(j)
    if rank[root_i] < rank[root_j]: parent[root_i] = root_j
    else if rank[root_i] > rank[root_j]: parent[root_j] = root_i
    else: parent[root_j] = root_i; rank[root_i]++""",
        "pseudo_line_map": {6: 1, 7: 2, 8: 3, 9: 4, 10: 6, 11: 7, 12: 8, 14: 9, 16: 10, 20: 11},
    },
    {
        "id": "graph-coloring",
        "name": "M-Coloring Problem",
        "category": "Backtracking",
        "timeComplexity": "O(M^V)",
        "spaceComplexity": "O(V)",
        "description": "Colors a graph with at most M colors such that no two adjacent vertices have the same color.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    m = params.get("m", 3)
    nodes = list(graph.keys())
    n = len(nodes)
    color = {node: 0 for node in nodes}
    
    def is_safe(v, c):
        for neighbor in graph[v]:
            if color.get(neighbor) == c:
                return False
        return True
        
    def graph_coloring_util(v_idx):
        if v_idx == n: return True
        v = nodes[v_idx]
        for c in range(1, m + 1):
            if is_safe(v, c):
                color[v] = c
                if graph_coloring_util(v_idx + 1):
                    return True
                color[v] = 0
        return False
        
    graph_coloring_util(0)
    return color
""",
        "cpp_code": """bool isSafe(int v, vector<vector<int>>& graph, vector<int>& color, int c) {
    for (int neighbor : graph[v]) {
        if (color[neighbor] == c) return false;
    }
    return true;
}
bool graphColoringUtil(vector<vector<int>>& graph, int m, vector<int>& color, int v) {
    if (v == graph.size()) return true;
    for (int c = 1; c <= m; c++) {
        if (isSafe(v, graph, color, c)) {
            color[v] = c;
            if (graphColoringUtil(graph, m, color, v + 1)) return true;
            color[v] = 0;
        }
    }
    return false;
}""",
        "line_map": {10: 2, 11: 3, 12: 3, 13: 5, 16: 8, 18: 9, 19: 10, 20: 11, 21: 12, 23: 13, 24: 16},
        "algorithm_desc": ['1. Try to color each vertex with one of m colors such that no two adjacent vertices share the same color.', '2. For each uncolored vertex, try colors 1 through m:', '  a. Check if the color is safe (no adjacent vertex has the same color).', '  b. If safe, assign the color and recursively color the next vertex.', '  c. If the recursive call fails, backtrack and try the next color.', '3. If no color works for a vertex, backtrack to the previous vertex.', 'Key Property: NP-complete for general graphs. Backtracking explores all possibilities.'],
        "pseudocode": """is_safe(v, c):
    for each neighbor of v:
        if color[neighbor] == c: return false
    return true

solve(v_idx):
    if v_idx == V: return true
    v = nodes[v_idx]
    for c = 1 to m:
        if is_safe(v, c):
            color[v] = c
            if solve(v_idx + 1): return true
            color[v] = 0
    return false""",
        "pseudo_line_map": {10: 2, 11: 3, 13: 4, 16: 6, 17: 7, 18: 8, 19: 9, 20: 10, 21: 11, 23: 12, 24: 13},
    },
    {
        "id": "strongly-connected-components",
        "name": "Strongly Connected Components",
        "category": "Graphs",
        "timeComplexity": "O(V+E)",
        "spaceComplexity": "O(V)",
        "description": "Kosaraju's algorithm to find all strongly connected components in a directed graph.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    visited = set()
    stack = []
    path = []
    
    def fill_order(u):
        visited.add(u)
        path.append(u)
        for v in graph.get(u, {}):
            if v not in visited:
                fill_order(v)
        stack.append(u)
        
    # Step 1: Fill order
    for node in graph.keys():
        if node not in visited:
            fill_order(node)
            
    # Step 2: Reverse graph
    rev_graph = {node: {} for node in graph.keys()}
    for u, edges in graph.items():
        for v in edges:
            rev_graph[v] = rev_graph.get(v, {})
            rev_graph[v][u] = edges[v]
            
    # Step 3: DFS on reversed graph
    visited.clear()
    components = []
    def dfs_rev(u, comp):
        visited.add(u)
        comp.append(u)
        for v in rev_graph.get(u, {}):
            if v not in visited:
                dfs_rev(v, comp)
                
    while stack:
        u = stack.pop()
        if u not in visited:
            comp = []
            dfs_rev(u, comp)
            components.append(comp)
            
    return components
""",
        "cpp_code": """void dfs(int v, vector<vector<int>>& graph, vector<bool>& visited, stack<int>& Stack) {
    visited[v] = true;
    for (int neighbor : graph[v]) {
        if (!visited[neighbor]) dfs(neighbor, graph, visited, Stack);
    }
    Stack.push(v);
}

void dfsRev(int v, vector<vector<int>>& rev_graph, vector<bool>& visited) {
    visited[v] = true;
    for (int neighbor : rev_graph[v]) {
        if (!visited[neighbor]) dfsRev(neighbor, rev_graph, visited);
    }
}

int kosarajuSCC(int V, vector<vector<int>>& graph) {
    stack<int> Stack;
    vector<bool> visited(V, false);
    for (int i = 0; i < V; i++) {
        if (!visited[i]) dfs(i, graph, visited, Stack);
    }
    vector<vector<int>> rev_graph(V);
    for (int v = 0; v < V; v++) {
        for (int neighbor : graph[v]) rev_graph[neighbor].push_back(v);
    }
    fill(visited.begin(), visited.end(), false);
    int count = 0;
    while (!Stack.empty()) {
        int v = Stack.top(); Stack.pop();
        if (!visited[v]) {
            dfsRev(v, rev_graph, visited);
            count++;
        }
    }
    return count;
}""",
        "line_map": {9: 2, 11: 3, 12: 4, 13: 10, 18: 12, 24: 19, 25: 22, 34: 24, 38: 28, 39: 29, 40: 30, 45: 35},
        "algorithm_desc": ["1. Kosaraju's Algorithm: Perform DFS on the original graph, recording finish times.", '2. Create the transpose (reversed) graph.', '3. Process vertices in decreasing order of finish time, performing DFS on the transpose graph.', '4. Each DFS tree in step 3 forms one Strongly Connected Component (SCC).', 'Key Property: A maximal set of vertices where every vertex is reachable from every other vertex. O(V + E) time.'],
        "pseudocode": """1. Perform DFS on graph and push nodes to stack by finish time
2. Reverse all edges in the graph
3. While stack is not empty:
    v = stack.pop()
    if v not visited:
        DFS on reversed graph starting from v
        Output all reachable nodes as one SCC""",
        "pseudo_line_map": {23: 2, 38: 3, 39: 4, 40: 5},
    },
    {
        "id": "fenwick-tree",
        "name": "Fenwick Tree (Binary Indexed Tree)",
        "category": "Advanced Data Structures",
        "timeComplexity": "O(log N)",
        "spaceComplexity": "O(N)",
        "description": "Efficiently updates elements and calculates prefix sums in an array of numbers.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    n = len(arr)
    bit = [0] * (n + 1)
    
    def update(i, delta):
        i += 1
        while i <= n:
            bit[i] += delta
            i += i & (-i)
            
    def query(i):
        s = 0
        i += 1
        while i > 0:
            s += bit[i]
            i -= i & (-i)
        return s
        
    for i in range(n):
        update(i, arr[i])
        
    # Example: update index 2 by +5, then get prefix sum of index 3
    update(2, 5)
    return query(3)
""",
        "cpp_code": """void update(int i, int delta, vector<int>& bit, int n) {
    for (i++; i <= n; i += i & (-i)) bit[i] += delta;
}
int query(int i, vector<int>& bit) {
    int sum = 0;
    for (i++; i > 0; i -= i & (-i)) sum += bit[i];
    return sum;
}""",
        "line_map": {7: 1, 10: 2, 13: 4, 17: 6, 19: 7},
        "algorithm_desc": ['1. Also known as Binary Indexed Tree (BIT). Supports prefix sum queries and point updates in O(log n).', '2. Build: For each index i, store the sum of a specific range of elements determined by the lowest set bit of i.', '3. Update(i, delta): Add delta to index i, then propagate to all ancestors: i += i & (-i).', '4. Query(i): Compute prefix sum from 1 to i by accumulating: sum += tree[i], i -= i & (-i).', '5. Range query [l, r] = Query(r) - Query(l-1).', 'Key Property: O(n) build time, O(log n) per query/update. Simpler than segment trees.'],
        "pseudocode": """Update(i, delta):
    while i <= n:
        bit[i] += delta
        i += i & (-i)
Query(i):
    sum = 0
    while i > 0:
        sum += bit[i]
        i -= i & (-i)
    return sum""",
        "pseudo_line_map": {7: 1, 9: 2, 10: 3, 11: 4, 13: 5, 16: 7, 17: 8, 18: 9, 19: 10},
    },
    {
        "id": "segment-tree",
        "name": "Segment Tree",
        "category": "Advanced Data Structures",
        "timeComplexity": "O(log N)",
        "spaceComplexity": "O(N)",
        "description": "Used for storing information about intervals, or segments. Supports range queries.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    n = len(arr)
    tree = [0] * (2 * n)
    
    for i in range(n):
        tree[n + i] = arr[i]
        
    for i in range(n - 1, 0, -1):
        tree[i] = tree[i << 1] + tree[i << 1 | 1]
        
    def update(p, value):
        tree[p + n] = value
        p = p + n
        i = p
        while i > 1:
            tree[i >> 1] = tree[i] + tree[i ^ 1]
            i >>= 1
            
    def query(l, r):
        res = 0
        l += n
        r += n
        while l < r:
            if l & 1:
                res += tree[l]
                l += 1
            if r & 1:
                r -= 1
                res += tree[r]
            l >>= 1
            r >>= 1
        return res
        
    update(2, 10)
    return query(1, 4)
""",
        "cpp_code": """void build(vector<int>& arr, vector<int>& tree, int n) {
    for (int i=0; i<n; i++) tree[n+i] = arr[i];
    for (int i=n-1; i>0; --i) tree[i] = tree[i<<1] + tree[i<<1 | 1];
}
void update(int p, int value, vector<int>& tree, int n) {
    for (tree[p += n] = value; p > 1; p >>= 1) tree[p>>1] = tree[p] + tree[p^1];
}
int query(int l, int r, vector<int>& tree, int n) {
    int res = 0;
    for (l += n, r += n; l < r; l >>= 1, r >>= 1) {
        if (l&1) res += tree[l++];
        if (r&1) res += tree[--r];
    }
    return res;
}""",
        "line_map": {5: 1, 8: 2, 10: 3, 13: 5, 14: 6, 21: 8, 22: 9, 23: 10, 27: 11, 31: 12, 34: 14},
        "algorithm_desc": ['1. A binary tree where each leaf represents an array element, and internal nodes store aggregate values (sum, min, max).', '2. Build: Recursively divide the array into halves; each node stores the aggregate of its range.', '3. Query(l, r): Traverse the tree, combining results from nodes whose ranges overlap [l, r].', '4. Update(i, val): Update the leaf node, then propagate changes up to the root.', 'Key Property: O(n) build, O(log n) query and update. Supports range queries and point/range updates.'],
        "pseudocode": """Build(arr, tree, n):
    for i=0 to n-1: tree[n+i] = arr[i]
    for i=n-1 down to 1: tree[i] = tree[2*i] + tree[2*i+1]
Update(p, value):
    tree[p+n] = value
    p = p + n
    while p > 1:
        tree[p/2] = tree[p] + tree[p^1]
        p = p/2""",
        "pseudo_line_map": {5: 1, 8: 2, 10: 3, 13: 4, 14: 5, 15: 6, 16: 7, 18: 8},
    },
    {
        "id": "ford-fulkerson",
        "name": "Ford-Fulkerson (Max Flow)",
        "category": "Maximum Flow",
        "timeComplexity": "O(E * max_flow)",
        "spaceComplexity": "O(V)",
        "description": "Computes the maximum flow in a flow network.",
        "python_code": """def execute(params):
    if not isinstance(params, dict):
        params = {}
    raw_graph = params.get("graph")
    if isinstance(raw_graph, list):
        graph = {}
        for r in range(len(raw_graph)):
            graph[str(r)] = {}
            for c in range(len(raw_graph[r])):
                if raw_graph[r][c] > 0:
                    graph[str(r)][str(c)] = raw_graph[r][c]
    elif isinstance(raw_graph, dict):
        graph = raw_graph
    else:
        graph = {
            "0": {"1": 16, "2": 13},
            "1": {"2": 10, "3": 12},
            "2": {"1": 4, "4": 14},
            "3": {"2": 9, "5": 20},
            "4": {"3": 7, "5": 4},
            "5": {}
        }
    source = str(params.get("source") if params.get("source") is not None else (params.get("start") or "0"))
    sink = str(params.get("sink") if params.get("sink") is not None else (params.get("target") or "5"))
    
    # Build residual graph
    residual = {}
    for u in graph:
        if u not in residual: residual[u] = {}
        for v, cap in graph[u].items():
            if v not in residual: residual[v] = {}
            residual[u][v] = cap
            residual[v].setdefault(u, 0)
            
    def dfs(u, min_cap, visited):
        if u == sink: return min_cap
        visited.add(u)
        for v, cap in residual[u].items():
            if cap > 0 and v not in visited:
                flow = dfs(v, min(min_cap, cap), visited)
                if flow > 0:
                    residual[u][v] -= flow
                    residual[v][u] += flow
                    return flow
        return 0
        
    max_flow = 0
    while True:
        visited = set()
        flow = dfs(source, float('inf'), visited)
        if flow == 0: break
        max_flow += flow
        
    return max_flow
""",
        "cpp_code": """int dfs(int u, int min_cap, int sink, vector<vector<int>>& residual, vector<bool>& visited) {
    if (u == sink) return min_cap;
    visited[u] = true;
    for (int v = 0; v < residual.size(); v++) {
        if (residual[u][v] > 0 && !visited[v]) {
            int flow = dfs(v, min(min_cap, residual[u][v]), sink, residual, visited);
            if (flow > 0) {
                residual[u][v] -= flow;
                residual[v][u] += flow;
                return flow;
            }
        }
    }
    return 0;
}
int fordFulkerson(vector<vector<int>>& graph, int source, int sink) {
    vector<vector<int>> residual = graph;
    int max_flow = 0;
    while (true) {
        vector<bool> visited(graph.size(), false);
        int flow = dfs(source, INT_MAX, sink, residual, visited);
        if (flow == 0) break;
        max_flow += flow;
    }
    return max_flow;
}""",
        "line_map": {24: 1, 25: 2, 26: 3, 27: 4, 28: 5, 29: 6, 30: 7, 31: 8, 32: 9, 33: 10, 34: 14, 36: 18, 37: 19, 38: 20, 39: 21, 40: 22, 41: 23, 43: 25},
        "algorithm_desc": ['1. Initialize residual graph as a copy of the original capacity graph. Set max_flow = 0.', '2. While there exists an augmenting path from source to sink in the residual graph (found via BFS or DFS):', '  a. Find the bottleneck (minimum residual capacity) along the path.', '  b. For each edge (u, v) on the path: decrease residual[u][v] by bottleneck, increase residual[v][u] by bottleneck.', '  c. Add the bottleneck to max_flow.', '3. When no augmenting path exists, max_flow is the maximum flow.', 'Key Property: O(E × max_flow) time. Terminates for integer capacities.'],
        "pseudocode": """MaxFlow = 0
While there is an augmenting path from source to sink in residual graph:
    Find bottleneck capacity along path
    MaxFlow += bottleneck
    For each edge (u,v) in path:
        residual[u][v] -= bottleneck
        residual[v][u] += bottleneck
Return MaxFlow""",
        "pseudo_line_map": {19: 5, 21: 6, 22: 7, 34: 8},
    },
    {
        "id": "edmonds-karp",
        "name": "Edmonds-Karp (Max Flow)",
        "category": "Maximum Flow",
        "timeComplexity": "O(V * E^2)",
        "spaceComplexity": "O(V)",
        "description": "Computes the maximum flow using BFS to find augmenting paths.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    raw_graph = params.get("graph")
    if isinstance(raw_graph, list):
        graph = {}
        for r in range(len(raw_graph)):
            graph[str(r)] = {}
            for c in range(len(raw_graph[r])):
                if raw_graph[r][c] > 0:
                    graph[str(r)][str(c)] = raw_graph[r][c]
    elif isinstance(raw_graph, dict):
        graph = raw_graph
    else:
        graph = {
            "0": {"1": 16, "2": 13},
            "1": {"2": 10, "3": 12},
            "2": {"1": 4, "4": 14},
            "3": {"2": 9, "5": 20},
            "4": {"3": 7, "5": 4},
            "5": {}
        }
    source = str(params.get("source") if params.get("source") is not None else (params.get("start") or "0"))
    sink = str(params.get("sink") if params.get("sink") is not None else (params.get("target") or "5"))
    
    residual = {}
    for u in graph:
        if u not in residual: residual[u] = {}
        for v, cap in graph[u].items():
            if v not in residual: residual[v] = {}
            residual[u][v] = cap
            residual[v].setdefault(u, 0)
            
    def bfs():
        visited = set([source])
        queue = [source]
        parent = {source: None}
        while queue:
            u = queue.pop(0)
            for v, cap in residual[u].items():
                if cap > 0 and v not in visited:
                    visited.add(v)
                    parent[v] = u
                    queue.append(v)
                    if v == sink:
                        return parent
        return None
        
    max_flow = 0
    while True:
        parent = bfs()
        if not parent or sink not in parent:
            break
        path_flow = float('inf')
        s = sink
        while s != source:
            path_flow = min(path_flow, residual[parent[s]][s])
            s = parent[s]
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = parent[v]
        max_flow += path_flow
        
    return max_flow
""",
        "cpp_code": """bool bfs(vector<vector<int>>& residual, int source, int sink, vector<int>& parent) {
    fill(parent.begin(), parent.end(), -1);
    parent[source] = -2;
    queue<pair<int, int>> q;
    q.push({source, INT_MAX});
    while (!q.empty()) {
        int u = q.front().first; int flow = q.front().second; q.pop();
        for (int v = 0; v < residual.size(); v++) {
            if (parent[v] == -1 && residual[u][v] > 0) {
                parent[v] = u;
                int new_flow = min(flow, residual[u][v]);
                if (v == sink) return true;
                q.push({v, new_flow});
            }
        }
    }
    return false;
}
int edmondsKarp(vector<vector<int>>& graph, int source, int sink) {
    vector<vector<int>> residual = graph;
    int max_flow = 0;
    vector<int> parent(graph.size());
    while (bfs(residual, source, sink, parent)) {
        int path_flow = INT_MAX;
        for (int v = sink; v != source; v = parent[v]) path_flow = min(path_flow, residual[parent[v]][v]);
        for (int v = sink; v != source; v = parent[v]) {
            int u = parent[v];
            residual[u][v] -= path_flow;
            residual[v][u] += path_flow;
        }
        max_flow += path_flow;
    }
    return max_flow;
}""",
        "line_map": {16: 3, 17: 4, 19: 6, 20: 7, 21: 8, 24: 10, 26: 12, 27: 17, 29: 21, 31: 22, 36: 23, 38: 25, 41: 26, 43: 27, 44: 28, 45: 29, 48: 31, 50: 33},
        "algorithm_desc": ['1. An implementation of Ford-Fulkerson that always uses BFS to find the shortest augmenting path.', '2. Initialize residual graph. Set max_flow = 0.', '3. While BFS finds a path from source to sink in the residual graph:', '  a. Find bottleneck capacity along the BFS path.', '  b. Update residual capacities along the path.', '  c. Add bottleneck to max_flow.', 'Key Property: O(V × E²) time — polynomial regardless of capacity values. BFS guarantees shortest augmenting paths.'],
        "pseudocode": """MaxFlow = 0
While BFS finds an augmenting path from source to sink in residual graph:
    path_flow = bottleneck capacity along path
    MaxFlow += path_flow
    For each edge (u,v) in path:
        residual[u][v] -= path_flow
        residual[v][u] += path_flow
Return MaxFlow""",
        "pseudo_line_map": {39: 5, 44: 6, 45: 7, 50: 8},
    },
    {
        "id": "trie",
        "name": "Trie (Prefix Tree)",
        "category": "Advanced Data Structures",
        "timeComplexity": "O(L)",
        "spaceComplexity": "O(N * L)",
        "description": "Tree data structure used for locating specific keys from within a set.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    words = params.get("words", ["the", "a", "there", "answer"])
    trie = {}
    arr = list(words)
    for word in words:
        node = trie
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node["_end_"] = True
        
    # Search test
    search_word = params.get("search", words[0] if words else "")
    node = trie
    found = True
    for char in search_word:
        if char not in node:
            found = False
            break
        node = node[char]
    if found and "_end_" in node:
        return True
    return False
""",
        "cpp_code": """struct TrieNode {
    unordered_map<char, TrieNode*> children;
    bool isEndOfWord;
    TrieNode() { isEndOfWord = false; }
};
void insert(TrieNode* root, string word) {
    TrieNode* node = root;
    for (char c : word) {
        if (!node->children.count(c)) node->children[c] = new TrieNode();
        node = node->children[c];
    }
    node->isEndOfWord = true;
}
bool search(TrieNode* root, string word) {
    TrieNode* node = root;
    for (char c : word) {
        if (!node->children.count(c)) return false;
        node = node->children[c];
    }
    return node->isEndOfWord;
}""",
        "line_map": {7: 7, 8: 8, 9: 9, 10: 10, 11: 12, 16: 15, 19: 17, 22: 18, 24: 20},
        "algorithm_desc": ['1. A tree-like data structure where each node represents a character, and paths from root to leaves represent words.', "2. Insert(word): For each character, create a child node if it doesn't exist, then traverse to it. Mark the last node as end-of-word.", '3. Search(word): Traverse the trie character by character. Return true only if the traversal ends at a node marked as end-of-word.', '4. Prefix search: Same as search, but return true if the traversal completes (word need not end there).', 'Key Property: O(L) per operation where L is word length. Efficient for autocomplete and spell-checking.'],
        "pseudocode": """Insert(word):
    node = root
    for char in word:
        if char not in node.children:
            node.children[char] = new Node()
        node = node.children[char]
    node.is_end_of_word = true

Search(word):
    node = root
    for char in word:
        if char not in node.children: return false
        node = node.children[char]
    return node.is_end_of_word""",
        "pseudo_line_map": {7: 2, 8: 3, 9: 4, 10: 5, 11: 6, 12: 7, 16: 10, 18: 11, 19: 12, 22: 13, 24: 14},
    },
    {
        "id": "graham-scan",
        "name": "Graham Scan (Convex Hull)",
        "category": "Computational Geometry",
        "timeComplexity": "O(N log N)",
        "spaceComplexity": "O(N)",
        "description": "Finds the convex hull of a set of 2D points.",
        "python_code": """import math

def execute(params):
    if not isinstance(params, dict): params = {}
    points = params.get("points", [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0]])
    if len(points) < 3: return points
    
    def polar_angle(p0, p1):
        y_span = p1[1] - p0[1]
        x_span = p1[0] - p0[0]
        return math.atan2(y_span, x_span)
        
    def distance(p0, p1):
        return (p1[0] - p0[0])**2 + (p1[1] - p0[1])**2
        
    def ccw(p1, p2, p3):
        return (p2[0] - p1[0])*(p3[1] - p1[1]) - (p2[1] - p1[1])*(p3[0] - p1[0])
        
    p0 = min(points, key=lambda p: (p[1], p[0]))
    points.sort(key=lambda p: (polar_angle(p0, p), distance(p0, p)))
    
    hull = []
    for p in points:
        while len(hull) > 1 and ccw(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)
    return hull
""",
        "cpp_code": """int orientation(Point p, Point q, Point r) {
    int val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y);
    if (val == 0) return 0; 
    return (val > 0) ? 1 : 2; 
}
void grahamScan(vector<Point>& points) {
    int n = points.size();
    if (n < 3) return;
    int ymin = points[0].y, min = 0;
    for (int i = 1; i < n; i++) {
        int y = points[i].y;
        if ((y < ymin) || (ymin == y && points[i].x < points[min].x)) ymin = points[i].y, min = i;
    }
    swap(points[0], points[min]);
    p0 = points[0];
    sort(points.begin()+1, points.end(), compare);
    vector<Point> hull;
    hull.push_back(points[0]);
    hull.push_back(points[1]);
    hull.push_back(points[2]);
    for (int i = 3; i < m; i++) {
        while (hull.size()>1 && orientation(nextToTop(hull), hull.top(), points[i]) != 2) hull.pop_back();
        hull.push_back(points[i]);
    }
}""",
        "line_map": {6: 12, 19: 14, 20: 15, 22: 17, 25: 20},
        "algorithm_desc": ['1. Find the point with the lowest y-coordinate (and leftmost if tied) as the anchor.', '2. Sort all other points by polar angle with respect to the anchor.', '3. Initialize a stack with the anchor and the first sorted point.', '4. For each remaining point p:', '  a. While the top two points on the stack and p do not make a counter-clockwise turn, pop the stack.', '  b. Push p onto the stack.', '5. The stack contains the convex hull vertices.', 'Key Property: O(n log n) time (dominated by sorting). Produces the hull in counter-clockwise order.'],
        "pseudocode": """p0 = point with lowest y-coordinate
Sort points by polar angle with p0
Initialize empty stack hull
hull.push(p0)
hull.push(p1)
for i = 2 to n-1:
    while ccw(hull.next_to_top, hull.top, points[i]) <= 0:
        hull.pop()
    hull.push(points[i])
return hull""",
        "pseudo_line_map": {22: 5, 24: 7, 25: 8, 27: 10},
    },
    {
        "id": "jarvis-march",
        "name": "Jarvis March (Convex Hull)",
        "category": "Computational Geometry",
        "timeComplexity": "O(N * H)",
        "spaceComplexity": "O(N)",
        "description": "Gift wrapping algorithm to find the convex hull.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    points = params.get("points", [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0]])
    n = len(points)
    if n < 3: return points
    
    def ccw(p1, p2, p3):
        return (p2[0] - p1[0])*(p3[1] - p1[1]) - (p2[1] - p1[1])*(p3[0] - p1[0])
        
    hull = []
    leftmost = 0
    for i in range(1, n):
        if points[i][0] < points[leftmost][0]:
            leftmost = i
            
    p = leftmost
    while True:
        hull.append(points[p])
        q = (p + 1) % n
        for i in range(n):
            if ccw(points[p], points[i], points[q]) > 0:
                q = i
        p = q
        if p == leftmost:
            break
    return hull
""",
        "cpp_code": """void jarvisMarch(vector<Point>& points) {
    int n = points.size();
    if (n < 3) return;
    vector<Point> hull;
    int l = 0;
    for (int i = 1; i < n; i++) if (points[i].x < points[l].x) l = i;
    int p = l, q;
    do {
        hull.push_back(points[p]);
        q = (p + 1) % n;
        for (int i = 0; i < n; i++) {
           if (orientation(points[p], points[i], points[q]) == 2) q = i;
        }
        p = q;
    } while (p != l);
}""",
        "line_map": {4: 2, 5: 3, 10: 4, 12: 6, 16: 7, 18: 9, 19: 10, 20: 11, 21: 12, 23: 14},
        "algorithm_desc": ['1. Also known as the Gift Wrapping algorithm.', '2. Start from the leftmost point.', '3. From the current point, find the point that makes the smallest counter-clockwise angle (i.e., the most clockwise turn).', '4. Add that point to the hull and make it the current point.', '5. Repeat until we return to the starting point.', 'Key Property: O(nh) time where h is the number of hull points. Efficient when h is small.'],
        "pseudocode": """leftmost = point with smallest x-coordinate
p = leftmost
do:
    hull.add(p)
    q = (p + 1) % n
    for each point i:
        if i is more counter-clockwise than q from p:
            q = i
    p = q
while p != leftmost""",
        "pseudo_line_map": {16: 2, 18: 4, 19: 5, 20: 6, 21: 7, 22: 8, 23: 9},
    },
    {
        "id": "line-intersection",
        "name": "Line Intersection",
        "category": "Computational Geometry",
        "timeComplexity": "O(1)",
        "spaceComplexity": "O(1)",
        "description": "Determines if two line segments intersect.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    p1, q1 = params.get("l1", [[1, 1], [10, 1]])
    p2, q2 = params.get("l2", [[1, 2], [10, 2]])
    points = [p1, q1, p2, q2]
    left = p1
    right = q1
    A = p2
    B = q2
    
    def on_segment(p, q, r):
        if (q[0] <= max(p[0], r[0]) and q[0] >= min(p[0], r[0]) and
            q[1] <= max(p[1], r[1]) and q[1] >= min(p[1], r[1])):
            return True
        return False
        
    def orientation(p, q, r):
        val = (float(q[1] - p[1]) * (r[0] - q[0])) - (float(q[0] - p[0]) * (r[1] - q[1]))
        if val > 0: return 1
        elif val < 0: return 2
        else: return 0
        
    o1 = orientation(p1, q1, p2)
    o2 = orientation(p1, q1, q2)
    o3 = orientation(p2, q2, p1)
    o4 = orientation(p2, q2, q1)
    
    if o1 != o2 and o3 != o4:
        return True
        
    if o1 == 0 and on_segment(p1, p2, q1): return True
    if o2 == 0 and on_segment(p1, q2, q1): return True
    if o3 == 0 and on_segment(p2, p1, q2): return True
    if o4 == 0 and on_segment(p2, q1, q2): return True
    
    return False
""",
        "cpp_code": """bool doIntersect(Point p1, Point q1, Point p2, Point q2) {
    int o1 = orientation(p1, q1, p2);
    int o2 = orientation(p1, q1, q2);
    int o3 = orientation(p2, q2, p1);
    int o4 = orientation(p2, q2, q1);
    if (o1 != o2 && o3 != o4) return true;
    if (o1 == 0 && onSegment(p1, p2, q1)) return true;
    if (o2 == 0 && onSegment(p1, q2, q1)) return true;
    if (o3 == 0 && onSegment(p2, p1, q2)) return true;
    if (o4 == 0 && onSegment(p2, q1, q2)) return true;
    return false;
}""",
        "line_map": {23: 2, 24: 3, 25: 4, 26: 5, 28: 6, 31: 7, 32: 8, 33: 9, 34: 10, 36: 11},
        "algorithm_desc": ['1. Given two line segments (p1,q1) and (p2,q2), determine if they intersect.', '2. Compute orientations: o1 = orientation(p1, q1, p2), o2 = orientation(p1, q1, q2), o3 = orientation(p2, q2, p1), o4 = orientation(p2, q2, q1).', '3. General case: segments intersect if o1 ≠ o2 AND o3 ≠ o4.', '4. Special cases: collinear points — check if one point lies on the other segment.', 'Key Property: O(1) per pair using cross-product orientation tests.'],
        "pseudocode": """Compute orientation of 4 combinations of points
If orientations differ, segments intersect
Also check for collinear overlap cases""",
    },
    {
        "id": "point-in-polygon",
        "name": "Point in Polygon",
        "category": "Computational Geometry",
        "timeComplexity": "O(N)",
        "spaceComplexity": "O(1)",
        "description": "Determines whether a point lies inside a polygon using ray casting.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    polygon = params.get("polygon", [[0, 0], [10, 0], [10, 10], [0, 10]])
    point = params.get("point", [5, 5])
    points = list(polygon) + [point]
    hull = list(polygon)
    C = point
    n = len(polygon)
    if n < 3: return False
    
    def on_segment(p, q, r):
        if (q[0] <= max(p[0], r[0]) and q[0] >= min(p[0], r[0]) and
            q[1] <= max(p[1], r[1]) and q[1] >= min(p[1], r[1])):
            return True
        return False
        
    def orientation(p, q, r):
        val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
        if val == 0: return 0
        return 1 if val > 0 else 2
        
    def do_intersect(p1, q1, p2, q2):
        o1 = orientation(p1, q1, p2)
        o2 = orientation(p1, q1, q2)
        o3 = orientation(p2, q2, p1)
        o4 = orientation(p2, q2, q1)
        if o1 != o2 and o3 != o4: return True
        if o1 == 0 and on_segment(p1, p2, q1): return True
        if o2 == 0 and on_segment(p1, q2, q1): return True
        if o3 == 0 and on_segment(p2, p1, q2): return True
        if o4 == 0 and on_segment(p2, q1, q2): return True
        return False
        
    extreme = (10000, point[1])
    count = 0
    i = 0
    while True:
        next_i = (i + 1) % n
        if do_intersect(polygon[i], polygon[next_i], point, extreme):
            if orientation(polygon[i], point, polygon[next_i]) == 0:
                return on_segment(polygon[i], point, polygon[next_i])
            count += 1
        i = next_i
        if i == 0: break
        
    return count % 2 == 1
""",
        "cpp_code": """bool isInside(Point polygon[], int n, Point p) {
    if (n < 3) return false;
    Point extreme = {INF, p.y};
    int count = 0, i = 0;
    do {
        int next = (i+1)%n;
        if (doIntersect(polygon[i], polygon[next], p, extreme)) {
            if (orientation(polygon[i], point, polygon[next]) == 0)
                return onSegment(polygon[i], point, polygon[next]);
            count++;
        }
        i = next;
    } while (i != 0);
    return count&1;
}""",
        "line_map": {8: 1, 9: 2, 35: 3, 36: 4, 39: 6, 40: 7, 41: 8, 42: 9, 43: 10, 44: 12, 45: 13, 47: 14},
        "algorithm_desc": ['1. Cast a horizontal ray from the point to the right.', '2. Count the number of times the ray intersects the edges of the polygon.', '3. If the count is odd, the point is inside the polygon.', '4. If the count is even, the point is outside.', '5. Handle edge cases: point on an edge, ray passing through a vertex.', 'Key Property: O(n) where n is the number of polygon edges. Based on the Jordan Curve Theorem.'],
        "pseudocode": """Draw a horizontal ray to infinity from the point
Count intersections with polygon edges
If count is odd, point is inside; if even, outside""",
    },
    {
        "id": "vertex-cover",
        "name": "Vertex Cover (Approx)",
        "category": "NP-Hard Algorithms",
        "timeComplexity": "O(V + E)",
        "spaceComplexity": "O(V)",
        "description": "Approximation algorithm for Vertex Cover using greedy edge picking.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    visited = set()
    cover = set()
    edges = []
    for u, neighbors in graph.items():
        for v in neighbors:
            if u < v:
                edges.append((u, v))
                
    for u, v in edges:
        if u not in visited and v not in visited:
            visited.add(u)
            visited.add(v)
            cover.add(u)
            cover.add(v)
            
    return list(cover)
""",
        "cpp_code": """void printVertexCover(vector<vector<int>>& graph, int V) {
    vector<bool> visited(V, false);
    for (int u = 0; u < V; u++) {
        if (!visited[u]) {
            for (int v : graph[u]) {
                if (!visited[v]) {
                    visited[v] = true;
                    visited[u] = true;
                    break;
                }
            }
        }
    }
}""",
        "line_map": {4: 2, 8: 3, 9: 4, 12: 5, 13: 6, 15: 7, 16: 8},
        "algorithm_desc": ['1. A vertex cover is a set of vertices such that every edge has at least one endpoint in the set.', '2. Minimum vertex cover is NP-hard. Approximation: for each uncovered edge (u, v), add both u and v to the cover.', '3. Exact backtracking approach: for each edge (u, v), branch on including u or v in the cover.', '  a. Remove covered edges and recurse on the remaining graph.', '  b. Return the smaller cover found.', 'Key Property: 2-approximation in O(V + E). Exact solution is O(2^k × (V + E)) where k is cover size.'],
        "pseudocode": """Initialize all vertices as not visited
For each edge (u, v):
    If neither u nor v is visited:
        Add both u and v to cover
        Mark u and v as visited
Return cover""",
        "pseudo_line_map": {8: 2, 9: 3, 10: 4, 13: 5, 19: 6},
    },
    {
        "id": "tsp",
        "name": "Traveling Salesman Problem (DP)",
        "category": "NP-Hard Algorithms",
        "timeComplexity": "O(N^2 * 2^N)",
        "spaceComplexity": "O(N * 2^N)",
        "description": "Exact solution for TSP using Dynamic Programming (Held-Karp).",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    nodes = list(graph.keys())
    n = len(nodes)
    if n == 0: return 0
    
    dist = [[float('inf')] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j: dist[i][j] = 0
            elif nodes[j] in graph[nodes[i]]:
                dist[i][j] = graph[nodes[i]][nodes[j]]
                
    dp = [[float('inf')] * n for _ in range(1 << n)]
    dp[1][0] = 0
    
    for mask in range(1 << n):
        for i in range(n):
            if not (mask & (1 << i)):
                continue
            for j in range(n):
                if mask & (1 << j) and i != j:
                    dp[mask][i] = min(dp[mask][i], dp[mask ^ (1 << i)][j] + dist[j][i])
                    
    ans = float('inf')
    for i in range(1, n):
        ans = min(ans, dp[(1 << n) - 1][i] + dist[i][0])
        
    return ans if ans != float('inf') else -1
""",
        "cpp_code": """int tsp(vector<vector<int>>& dist) {
    int n = dist.size();
    int VISITED_ALL = (1 << n) - 1;
    vector<vector<int>> dp(1 << n, vector<int>(n, INT_MAX));
    dp[1][0] = 0;
    for (int mask = 1; mask < (1 << n); mask++) {
        for (int i = 0; i < n; i++) {
            if ((mask & (1 << i)) == 0) continue;
            for (int j = 0; j < n; j++) {
                if ((mask & (1 << j)) != 0 && i != j && dp[mask ^ (1 << i)][j] != INT_MAX)
                    dp[mask][i] = min(dp[mask][i], dp[mask ^ (1 << i)][j] + dist[j][i]);
            }
        }
    }
    int ans = INT_MAX;
    for (int i = 1; i < n; i++) {
        if (dp[VISITED_ALL][i] != INT_MAX && dist[i][0] != INT_MAX)
            ans = min(ans, dp[VISITED_ALL][i] + dist[i][0]);
    }
    return ans;
}""",
        "line_map": {15: 4, 16: 5, 18: 6, 19: 7, 20: 8, 22: 9, 23: 10, 24: 11, 26: 15, 27: 16, 28: 18, 30: 20},
        "algorithm_desc": ['1. The Travelling Salesman Problem: find the shortest route visiting all cities exactly once and returning to the start.', '2. Backtracking approach: try all permutations of cities.', '3. From the current city, try visiting each unvisited city:', '  a. Add the edge cost and recurse.', '  b. If all cities are visited, add the return cost to the start.', '  c. Track the minimum total cost.', '  d. Backtrack and try the next city.', 'Key Property: NP-hard. O(n!) brute force. Can be pruned with branch-and-bound.'],
        "pseudocode": """dp[mask][i] = min cost to visit nodes in mask, ending at i
Base case: dp[1][0] = 0
For mask = 1 to 2^N - 1:
    For i = 0 to N - 1:
        If i is in mask:
            For j = 0 to N - 1:
                If j is in mask and j != i:
                    dp[mask][i] = min(dp[mask][i], dp[mask - i][j] + dist[j][i])
Return min(dp[all_visited][i] + dist[i][0])""",
        "pseudo_line_map": {12: 1, 16: 2, 18: 3, 19: 4, 20: 5, 22: 6, 23: 7, 24: 8, 28: 9},
    },
    {
        "id": "bucket-sort",
        "name": "Bucket Sort",
        "category": "Linear-Time Sorting",
        "timeComplexity": "O(N + K)",
        "spaceComplexity": "O(N)",
        "description": "Distributes elements into buckets, sorts each bucket individually, and concatenates.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [42, 32, 23, 52, 25, 47, 51]
    if not arr: return arr
    min_val, max_val = min(arr), max(arr)
    bucket_count = 5
    bucket_range = max(1, (max_val - min_val) // bucket_count + 1)
    buckets = [[] for _ in range(bucket_count)]
    for num in arr:
        idx = int((num - min_val) // bucket_range)
        idx = min(idx, bucket_count - 1)
        buckets[idx].append(num)
    res = []
    for b in buckets:
        b.sort()
        res.extend(b)
    arr = res
    return arr
""",
        "cpp_code": """vector<int> bucketSort(vector<int>& arr) {
    int minVal = *min_element(arr.begin(), arr.end());
    int maxVal = *max_element(arr.begin(), arr.end());
    int bucketCount = 5;
    int bucketRange = max(1, (maxVal - minVal) / bucketCount + 1);
    vector<vector<int>> buckets(bucketCount);
    for (int num : arr) {
        int idx = (num - minVal) / bucketRange;
        idx = min(idx, bucketCount - 1);
        buckets[idx].push_back(num);
    }
    vector<int> res;
    for (auto& b : buckets) {
        sort(b.begin(), b.end());
        for (int x : b) res.push_back(x);
    }
    return res;
}""",
        "line_map": {9: 7, 10: 8, 11: 9, 12: 10, 13: 12, 14: 13, 15: 14, 16: 15, 17: 17},
        "algorithm_desc": ['1. Create n empty buckets (lists) for values in range [0, 1).', '2. Distribute each element into the appropriate bucket based on its value: bucket index = floor(n * element).', '3. Sort each individual bucket (typically using insertion sort).', '4. Concatenate all sorted buckets in order to produce the final sorted array.', 'Key Property: O(n + k) average time when input is uniformly distributed. Not comparison-based.'],
        "pseudocode": """Create n empty buckets
For each element x in arr:
    insert arr[i] into bucket[n * arr[i]]
For each bucket b:
    sort b
Concatenate all buckets into arr""",
        "pseudo_line_map": {9: 2, 14: 4, 15: 5},
    },
    {
        "id": "min-max-finding",
        "name": "Min-Max Finding (D&C)",
        "category": "Divide & Conquer",
        "timeComplexity": "O(N)",
        "spaceComplexity": "O(log N)",
        "description": "Finds both minimum and maximum elements using Divide & Conquer with ~1.5N comparisons.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    def get_min_max(low, high):
        if low == high:
            return arr[low], arr[low]
        if high == low + 1:
            if arr[low] < arr[high]:
                return arr[low], arr[high]
            else:
                return arr[high], arr[low]
        mid = (low + high) // 2
        min1, max1 = get_min_max(low, mid)
        min2, max2 = get_min_max(mid + 1, high)
        return min(min1, min2), max(max1, max2)
    if not arr: return 0, 0
    return get_min_max(0, len(arr) - 1)
""",
        "cpp_code": """pair<int, int> getMinMax(vector<int>& arr, int low, int high) {
    if (low == high) return {arr[low], arr[low]};
    if (high == low + 1) {
        if (arr[low] < arr[high]) return {arr[low], arr[high]};
        else return {arr[high], arr[low]};
    }
    int mid = (low + high) / 2;
    auto p1 = getMinMax(arr, low, mid);
    auto p2 = getMinMax(arr, mid + 1, high);
    return {min(p1.first, p2.first), max(p1.second, p2.second)};
}""",
        "line_map": {4: 1, 5: 2, 7: 3, 8: 4, 9: 5, 12: 7, 13: 8, 14: 9, 15: 10},
        "algorithm_desc": ['1. Divide-and-conquer approach to find both the minimum and maximum of an array.', '2. Divide the array into two halves.', '3. Recursively find min and max of each half.', "4. Return the overall min (minimum of the two halves' minima) and max (maximum of the two halves' maxima).", '5. Base case: 1 element → it is both min and max. 2 elements → one comparison.', 'Key Property: Uses only 3⌊n/2⌋ - 2 comparisons, better than the naive 2n - 3 comparisons.'],
        "pseudocode": """getMinMax(low, high):
    if low == high: return (arr[low], arr[low])
    if high == low + 1: return (min(arr[low], arr[high]), max(arr[low], arr[high]))
    mid = (low + high) / 2
    (min1, max1) = getMinMax(low, mid)
    (min2, max2) = getMinMax(mid + 1, high)
    return (min(min1, min2), max(max1, max2))""",
        "pseudo_line_map": {5: 1, 7: 2, 8: 3, 12: 4, 13: 5, 14: 6, 15: 7},
    },
    {
        "id": "median-finding",
        "name": "Median Finding (QuickSelect)",
        "category": "Divide & Conquer",
        "timeComplexity": "O(N) avg",
        "spaceComplexity": "O(1)",
        "description": "Finds the k-th smallest element (or median) in linear expected time using QuickSelect.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    k = params.get("k", len(arr) // 2)
    def quickselect(l, r, k_idx):
        if l == r: return arr[l]
        pivot = arr[r]
        p_idx = l
        for i in range(l, r):
            if arr[i] <= pivot:
                arr[i], arr[p_idx] = arr[p_idx], arr[i]
                p_idx += 1
        arr[p_idx], arr[r] = arr[r], arr[p_idx]
        if p_idx == k_idx: return arr[p_idx]
        elif p_idx < k_idx: return quickselect(p_idx + 1, r, k_idx)
        else: return quickselect(l, p_idx - 1, k_idx)
    if not arr: return 0
    return quickselect(0, len(arr) - 1, k)
""",
        "cpp_code": """int quickselect(vector<int>& arr, int l, int r, int k) {
    if (l == r) return arr[l];
    int pivot = arr[r], p_idx = l;
    for (int i = l; i < r; i++) {
        if (arr[i] <= pivot) swap(arr[i], arr[p_idx++]);
    }
    swap(arr[p_idx], arr[r]);
    if (p_idx == k) return arr[p_idx];
    else if (p_idx < k) return quickselect(arr, p_idx + 1, r, k);
    else return quickselect(arr, l, p_idx - 1, k);
}""",
        "line_map": {5: 1, 6: 2, 7: 3, 9: 4, 10: 5, 13: 7, 14: 8, 15: 9, 16: 10},
        "algorithm_desc": ['1. Selection problem: find the k-th smallest element.', '2. Use the QuickSelect algorithm (partition-based like QuickSort):', '  a. Choose a pivot and partition the array.', "  b. If the pivot's position equals k, return the pivot.", '  c. If k is smaller, recurse on the left partition.', '  d. If k is larger, recurse on the right partition.', '3. Average case: O(n). Worst case: O(n²) with bad pivots.', 'Key Property: Median of Medians guarantees O(n) worst case by choosing a good pivot.'],
        "pseudocode": """QuickSelect(l, r, k):
    if l == r: return arr[l]
    p_idx = Partition(arr, l, r)
    if p_idx == k: return arr[p_idx]
    else if p_idx < k: return QuickSelect(p_idx + 1, r, k)
    else: return QuickSelect(l, p_idx - 1, k)""",
        "pseudo_line_map": {5: 1, 6: 2, 13: 3, 14: 4, 15: 5, 16: 6},
    },
    {
        "id": "karatsuba",
        "name": "Karatsuba Multiplication",
        "category": "Divide & Conquer",
        "timeComplexity": "O(N^1.585)",
        "spaceComplexity": "O(N)",
        "description": "Fast multiplication algorithm that reduces 4 sub-multiplications to 3 using Divide and Conquer.",
        "python_code": """def execute(params):
    if not isinstance(params, dict):
        params = {}
    x = params.get("x", 1234)
    y = params.get("y", 5678)
    arr = [x, y]
    def karatsuba(num1, num2):
        if num1 < 10 or num2 < 10:
            return num1 * num2
        n = max(len(str(num1)), len(str(num2)))
        m = n // 2
        high1, low1 = num1 // (10**m), num1 % (10**m)
        high2, low2 = num2 // (10**m), num2 % (10**m)
        z0 = karatsuba(low1, low2)
        z1 = karatsuba((low1 + high1), (low2 + high2))
        z2 = karatsuba(high1, high2)
        return (z2 * 10**(2*m)) + ((z1 - z2 - z0) * 10**m) + z0
    res = karatsuba(x, y)
    arr.append(res)
    return res
""",
        "cpp_code": """long long karatsuba(long long x, long long y) {
    if (x < 10 || y < 10) return x * y;
    int n = max(to_string(x).length(), to_string(y).length());
    int m = n / 2;
    long long p = pow(10, m);
    long long high1 = x / p, low1 = x % p;
    long long high2 = y / p, low2 = y % p;
    long long z0 = karatsuba(low1, low2);
    long long z1 = karatsuba(low1 + high1, low2 + high2);
    long long z2 = karatsuba(high1, high2);
    return (z2 * pow(10, 2*m)) + ((z1 - z2 - z0) * p) + z0;
}""",
        "line_map": {6: 1, 11: 4, 12: 6, 13: 7, 14: 8, 15: 9, 16: 10, 17: 11},
        "algorithm_desc": ['1. Karatsuba multiplication: multiply two n-digit numbers faster than the schoolbook O(n²) method.', '2. Split each number into two halves: x = x1 * B + x0, y = y1 * B + y0 (where B = 10^(n/2)).', '3. Compute three products instead of four:', '  a. z0 = x0 * y0', '  b. z2 = x1 * y1', '  c. z1 = (x0 + x1) * (y0 + y1) - z0 - z2', '4. Result = z2 * B² + z1 * B + z0.', 'Key Property: O(n^1.585) — reduces 4 recursive calls to 3 using the Gauss trick.'],
        "pseudocode": """Karatsuba(x, y):
    if x < 10 or y < 10: return x * y
    m = max_length(x, y) / 2
    high1, low1 = split(x, m)
    high2, low2 = split(y, m)
    z0 = Karatsuba(low1, low2)
    z1 = Karatsuba(low1 + high1, low2 + high2)
    z2 = Karatsuba(high1, high2)
    return z2 * 10^(2*m) + (z1 - z2 - z0) * 10^m + z0""",
        "pseudo_line_map": {6: 1, 8: 2, 12: 4, 13: 5, 14: 6, 15: 7, 16: 8, 17: 9},
    },
    {
        "id": "strassen-matrix",
        "name": "Strassen's Matrix Multiplication",
        "category": "Divide & Conquer",
        "timeComplexity": "O(N^2.807)",
        "spaceComplexity": "O(N^2)",
        "description": "Multiplies matrices faster than O(N^3) by computing 7 products recursively.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    A = params.get("A", [[1, 2], [3, 4]])
    B = params.get("B", [[5, 6], [7, 8]])
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    e, f, g, h = B[0][0], B[0][1], B[1][0], B[1][1]
    p1 = a * (f - h)
    p2 = (a + b) * h
    p3 = (c + d) * e
    p4 = d * (g - e)
    p5 = (a + d) * (e + h)
    p6 = (b - d) * (g + h)
    p7 = (a - c) * (e + f)
    c11 = p5 + p4 - p2 + p6
    c12 = p1 + p2
    c21 = p3 + p4
    c22 = p1 + p5 - p3 - p7
    grid = [[c11, c12], [c21, c22]]
    return grid
""",
        "cpp_code": """// 2 x 2 Strassen Base Case
vector<vector<int>> strassen2_2(vector<vector<int>>& A, vector<vector<int>>& B) {
    int a=A[0][0], b=A[0][1], c=A[1][0], d=A[1][1];
    int e=B[0][0], f=B[0][1], g=B[1][0], h=B[1][1];
    int p1 = a*(f-h), p2 = (a+b)*h, p3 = (c+d)*e, p4 = d*(g-e);
    int p5 = (a+d)*(e+h), p6 = (b-d)*(g+h), p7 = (a-c)*(e+f);
    return {{
        {p5 + p4 - p2 + p6, p1 + p2},
        {p3 + p4, p1 + p5 - p3 - p7}
    }};
}""",
        "line_map": {5: 3, 6: 4, 7: 5, 11: 6, 14: 8, 17: 9},
        "algorithm_desc": ["1. Strassen's algorithm multiplies two n×n matrices faster than the O(n³) standard method.", '2. Divide each matrix into four n/2 × n/2 submatrices.', '3. Compute 7 products (instead of 8) using clever additions/subtractions of submatrices.', '4. Combine the 7 products to form the four quadrants of the result matrix.', 'Key Property: O(n^2.807) time. The reduction from 8 to 7 multiplications is the key insight.'],
        "pseudocode": """Compute 7 products p1..p7 using matrix sub-blocks
Combine products to form C11, C12, C21, C22
Return composite matrix C""",
    },
    {
        "id": "quick-hull",
        "name": "Quick Hull",
        "category": "Divide & Conquer",
        "timeComplexity": "O(N log N) avg",
        "spaceComplexity": "O(N)",
        "description": "Divide and Conquer algorithm to compute the convex hull of a set of 2D points.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    pts = params.get("points") or params.get("pts") or [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]]
    if len(pts) < 3: return pts
    hull = []
    def side(A, B, P):
        return (B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0])
    def distanceFromLine(A, B, P):
        return abs(side(A, B, P))
    def findHull(points, A, B):
        if not points: return
        farthest = 0
        for i in range(1, len(points)):
            if distanceFromLine(A, B, points[i]) > distanceFromLine(A, B, points[farthest]):
                farthest = i
        C = points[farthest]
        if C not in hull: hull.append(C)
        set1, set2 = [], []
        for P in points:
            if P[0] == C[0] and P[1] == C[1]: continue
            if side(A, C, P) > 0: set1.append(P)
            elif side(C, B, P) > 0: set2.append(P)
        findHull(set1, A, C)
        findHull(set2, C, B)
    left = min(pts, key=lambda p: (p[0], p[1]))
    right = max(pts, key=lambda p: (p[0], p[1]))
    if left not in hull: hull.append(left)
    if right not in hull: hull.append(right)
    upper, lower = [], []
    for P in pts:
        val = side(left, right, P)
        if val > 0: upper.append(P)
        elif val < 0: lower.append(P)
    findHull(upper, left, right)
    findHull(lower, right, left)
    return hull
""",
        "code": """def execute(params):
    if not isinstance(params, dict): params = {}
    pts = params.get("points") or params.get("pts") or [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]]
    if len(pts) < 3: return pts
    hull = []
    def side(A, B, P):
        return (B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0])
    def distanceFromLine(A, B, P):
        return abs(side(A, B, P))
    def findHull(points, A, B):
        if not points: return
        farthest = 0
        for i in range(1, len(points)):
            if distanceFromLine(A, B, points[i]) > distanceFromLine(A, B, points[farthest]):
                farthest = i
        C = points[farthest]
        if C not in hull: hull.append(C)
        set1, set2 = [], []
        for P in points:
            if P[0] == C[0] and P[1] == C[1]: continue
            if side(A, C, P) > 0: set1.append(P)
            elif side(C, B, P) > 0: set2.append(P)
        findHull(set1, A, C)
        findHull(set2, C, B)
    left = min(pts, key=lambda p: (p[0], p[1]))
    right = max(pts, key=lambda p: (p[0], p[1]))
    if left not in hull: hull.append(left)
    if right not in hull: hull.append(right)
    upper, lower = [], []
    for P in pts:
        val = side(left, right, P)
        if val > 0: upper.append(P)
        elif val < 0: lower.append(P)
    findHull(upper, left, right)
    findHull(lower, right, left)
    return hull
""",
        "cpp_code": """#include <iostream>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;

struct Point { int x; int y; };

int side(Point A, Point B, Point P) {
    return (B.x - A.x) * (P.y - A.y) - (B.y - A.y) * (P.x - A.x);
}

int distanceFromLine(Point A, Point B, Point P) {
    return abs(side(A, B, P));
}

void findHull(vector<Point> points, Point A, Point B) {
    if (points.empty()) return;
    int farthest = 0;
    for (int i = 1; i < points.size(); i++) {
        if (distanceFromLine(A, B, points[i]) > distanceFromLine(A, B, points[farthest])) {
            farthest = i;
        }
    }
    Point C = points[farthest];
    cout << "( " << C.x << ", " << C.y << " )" << endl;

    vector<Point> set1, set2;
    for (Point P : points) {
        if (P.x == C.x && P.y == C.y) continue;
        if (side(A, C, P) > 0) set1.push_back(P);
        else if (side(C, B, P) > 0) set2.push_back(P);
    }
    findHull(set1, A, C);
    findHull(set2, C, B);
}

void quickHull(vector<Point> points) {
    int n = points.size();
    if (n < 3) return;
    Point left = points[0], right = points[0];
    for (Point P : points) {
        if (P.x < left.x) left = P;
        if (P.x > right.x) right = P;
    }
    vector<Point> upper, lower;
    for (Point P : points) {
        int value = side(left, right, P);
        if (value > 0) upper.push_back(P);
        else if (value < 0) lower.push_back(P);
    }
    findHull(upper, left, right);
    findHull(lower, right, left);
}""",
        "line_map": {6: 9, 7: 10, 8: 13, 9: 14, 10: 17, 11: 18, 12: 19, 13: 20, 14: 21, 15: 22, 16: 25, 18: 28, 19: 29, 20: 30, 21: 31, 22: 32, 23: 34, 24: 35, 27: 43, 28: 44, 29: 46, 30: 47, 31: 48, 32: 49, 33: 50, 34: 52, 35: 53},
        "algorithm_desc": [
            "1. Find the points with minimum and maximum x-coordinates (leftmost and rightmost) as initial hull points.",
            "2. Divide the point set into upper and lower sets relative to the line segment connecting left and right.",
            "3. For each subset, find the point C farthest from line AB.",
            "4. Add point C to the convex hull and recursively solve for points to the left of AC and CB.",
            "5. Combine the hull points to form the full convex polygon."
        ],
        "pseudocode": """side(A, B, P) = (B.x - A.x)*(P.y - A.y) - (B.y - A.y)*(P.x - A.x)
findHull(points, A, B):
    if points is empty: return
    find point C in points with max distanceFromLine(A, B, C)
    add C to hull
    set1 = points where side(A, C, P) > 0
    set2 = points where side(C, B, P) > 0
    findHull(set1, A, C)
    findHull(set2, C, B)

quickHull(points):
    left = min x point, right = max x point
    upper = points where side(left, right, P) > 0
    lower = points where side(left, right, P) < 0
    findHull(upper, left, right)
    findHull(lower, right, left)""",
        "pseudo_line_map": {6: 1, 10: 2, 11: 3, 14: 4, 17: 5, 21: 6, 22: 7, 23: 8, 24: 9, 31: 13, 34: 15, 35: 16},
    },
    {
        "id": "job-sequencing",
        "name": "Job Sequencing with Deadlines",
        "category": "Greedy Algorithms",
        "timeComplexity": "O(N^2)",
        "spaceComplexity": "O(N)",
        "description": "Schedules jobs to maximize total profit within deadlines using a Greedy approach.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    jobs = (params.get("jobs") if isinstance(params, dict) else None) or [("a", 2, 100), ("b", 1, 19), ("c", 2, 27)] # list of (id, deadline, profit)
    jobs.sort(key=lambda x: x[2], reverse=True)
    max_deadline = max(j[1] for j in jobs) if jobs else 0
    arr = [-1] * max_deadline
    total_profit = 0
    for job in jobs:
        j_id, deadline, profit = job
        for slot in range(min(max_deadline, deadline) - 1, -1, -1):
            if arr[slot] == -1:
                arr[slot] = j_id
                total_profit += profit
                break
    return arr
""",
        "cpp_code": """void printJobScheduling(vector<Job>& arr) {
    sort(arr.begin(), arr.end(), [](Job a, Job b){ return a.profit > b.profit; });
    int n = arr.size();
    vector<int> result(n, -1);
    for (int i = 0; i < n; i++) {
        for (int j = min(n, arr[i].dead) - 1; j >= 0; j--) {
            if (result[j] == -1) {
                result[j] = i;
                break;
            }
        }
    }
}""",
        "line_map": {6: 3, 10: 6, 14: 9},
        "algorithm_desc": ['1. Sort jobs in decreasing order of profit.', '2. Find the maximum deadline to determine the time slot array size.', '3. For each job (in sorted order):', '  a. Find the latest available time slot before or at its deadline.', '  b. If an empty slot is found, assign the job to that slot and add its profit.', '  c. If no slot is available, skip the job.', 'Key Property: Greedy by profit. O(n²) with simple slot search, O(n log n) with disjoint set.'],
        "pseudocode": """Sort all jobs in decreasing order of profit
Initialize result array slot with free time slots
For each job:
    Find a free time slot before its deadline
    If found, schedule job and mark slot as taken""",
    },
    {
        "id": "unbounded-knapsack",
        "name": "Unbounded Knapsack",
        "category": "Dynamic Programming",
        "timeComplexity": "O(W * N)",
        "spaceComplexity": "O(W)",
        "description": "Finds max value in knapsack allowing unlimited copies of each item.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    W = params.get("W", 50)
    wt = params.get("wt", [10, 20, 30])
    val = params.get("val", [60, 100, 120])
    n = len(val)
    dp = [0] * (W + 1)
    for i in range(1, W + 1):
        for j in range(n):
            if wt[j] <= i:
                dp[i] = max(dp[i], dp[i - wt[j]] + val[j])
    return dp[W]
""",
        "cpp_code": """int unboundedKnapsack(int W, vector<int>& val, vector<int>& wt) {
    vector<int> dp(W + 1, 0);
    for (int i = 1; i <= W; i++) {
        for (int j = 0; j < val.size(); j++) {
            if (wt[j] <= i) dp[i] = max(dp[i], dp[i - wt[j]] + val[j]);
        }
    }
    return dp[W];
}""",
        "line_map": {7: 2, 8: 3, 9: 4, 10: 5, 12: 8},
        "algorithm_desc": ['1. Unlike 0-1 knapsack, each item can be chosen multiple times.', '2. Create a 1D DP array dp[0..W] where dp[w] = maximum value achievable with capacity w.', '3. Initialize dp[0] = 0.', '4. For each capacity w from 1 to W:', '  a. For each item i: if wt[i] <= w, then dp[w] = max(dp[w], dp[w - wt[i]] + val[i]).', 'Key Property: O(n × W) time. The 1D array works because items are reusable.'],
        "pseudocode": """dp[i] = max value for weight i
for i = 1 to W:
    for j = 0 to n-1:
        if wt[j] <= i:
            dp[i] = max(dp[i], dp[i - wt[j]] + val[j])
return dp[W]""",
        "pseudo_line_map": {8: 2, 9: 3, 10: 4, 11: 5, 12: 6},
    },
    {
        "id": "max-sum-non-adjacent",
        "name": "Max Sum Without Adjacent (House Robber)",
        "category": "Dynamic Programming",
        "timeComplexity": "O(N)",
        "spaceComplexity": "O(N)",
        "description": "Finds maximum sum of a subsequence with no two consecutive elements.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    arr = (params.get("arr") if isinstance(params, dict) else params) or [5, 2, 8, 1, 9]
    n = len(arr)
    if n == 0: return 0
    if n == 1: return arr[0]
    dp = [0] * n
    dp[0] = arr[0]
    dp[1] = max(arr[0], arr[1])
    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2] + arr[i])
    return dp[n-1]
""",
        "cpp_code": """int findMaxSum(vector<int>& arr) {
    int n = arr.size();
    if (n == 0) return 0;
    if (n == 1) return arr[0];
    vector<int> dp(n);
    dp[0] = arr[0];
    dp[1] = max(arr[0], arr[1]);
    for (int i = 2; i < n; i++) {
        dp[i] = max(dp[i-1], dp[i-2] + arr[i]);
    }
    return dp[n-1];
}""",
        "line_map": {4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7, 10: 8, 11: 9, 12: 11},
        "algorithm_desc": ['1. Find the maximum sum of elements such that no two selected elements are adjacent.', '2. Use two variables: incl (max sum including current) and excl (max sum excluding current).', '3. For each element arr[i]:', '  a. new_excl = max(incl, excl).', '  b. incl = excl + arr[i].', '  c. excl = new_excl.', '4. Answer is max(incl, excl).', 'Key Property: O(n) time, O(1) space. Also known as the House Robber problem.'],
        "pseudocode": """dp[0] = arr[0]
dp[1] = max(arr[0], arr[1])
for i = 2 to n-1:
    dp[i] = max(dp[i-1], dp[i-2] + arr[i])
return dp[n-1]""",
        "pseudo_line_map": {8: 1, 9: 2, 10: 3, 11: 4, 12: 5},
    },
    {
        "id": "matrix-chain-multiplication",
        "name": "Matrix Chain Multiplication (MCM)",
        "category": "Dynamic Programming",
        "timeComplexity": "O(N^3)",
        "spaceComplexity": "O(N^2)",
        "description": "Finds the most efficient way to multiply a given sequence of matrices.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    p = params.get("p", [10, 20, 30, 40, 30])
    n = len(p) - 1
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    for L in range(2, n + 1):
        for i in range(1, n - L + 2):
            j = i + L - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                q = dp[i][k] + dp[k+1][j] + p[i-1]*p[k]*p[j]
                if q < dp[i][j]:
                    dp[i][j] = q
    return dp[1][n]
""",
        "cpp_code": """int matrixChainOrder(vector<int>& p) {
    int n = p.size() - 1;
    vector<vector<int>> dp(n + 1, vector<int>(n + 1, 0));
    for (int L = 2; L <= n; L++) {
        for (int i = 1; i <= n - L + 1; i++) {
            int j = i + L - 1;
            dp[i][j] = INT_MAX;
            for (int k = i; k <= j - 1; k++) {
                int q = dp[i][k] + dp[k+1][j] + p[i-1]*p[k]*p[j];
                if (q < dp[i][j]) dp[i][j] = q;
            }
        }
    }
    return dp[1][n];
}""",
        "line_map": {3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7, 10: 8, 11: 9, 12: 10, 14: 14},
        "algorithm_desc": ['1. Given dimensions p[0..n], matrix i has dimensions p[i-1] × p[i].', '2. Create a DP table m[i][j] = minimum scalar multiplications to compute the product of matrices i through j.', '3. Base case: m[i][i] = 0 (single matrix, no multiplication needed).', '4. For chain lengths L = 2 to n, for each i, j = i + L - 1:', '  a. Try every split point k from i to j-1: m[i][j] = min(m[i][k] + m[k+1][j] + p[i-1]*p[k]*p[j]).', 'Key Property: O(n³) time. Determines optimal parenthesization, not the actual product.'],
        "pseudocode": """for L = 2 to n:
    for i = 1 to n - L + 1:
        j = i + L - 1
        dp[i][j] = infinity
        for k = i to j - 1:
            cost = dp[i][k] + dp[k+1][j] + p[i-1]*p[k]*p[j]
            dp[i][j] = min(dp[i][j], cost)
return dp[1][n]""",
        "pseudo_line_map": {6: 1, 7: 2, 8: 3, 9: 4, 10: 5, 11: 6, 13: 7, 14: 8},
    },
    {
        "id": "rat-in-a-maze",
        "name": "Rat in a Maze",
        "category": "Backtracking",
        "timeComplexity": "O(2^(N^2))",
        "spaceComplexity": "O(N^2)",
        "description": "Finds a path for a rat from top-left to bottom-right cell in a maze.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    grid = params.get("grid", [[1, 0, 0], [1, 1, 0], [0, 1, 1]])
    n = len(grid)
    board = [[0] * n for _ in range(n)]
    def is_safe(x, y):
        return 0 <= x < n and 0 <= y < n and grid[x][y] == 1
    def solve_maze(x, y):
        if x == n - 1 and y == n - 1 and grid[x][y] == 1:
            board[x][y] = 1
            return True
        if is_safe(x, y):
            if board[x][y] == 1: return False
            board[x][y] = 1
            if solve_maze(x + 1, y): return True
            if solve_maze(x, y + 1): return True
            board[x][y] = 0
            return False
        return False
    solve_maze(0, 0)
    return board
""",
        "cpp_code": """bool solveMazeUtil(vector<vector<int>>& maze, int x, int y, vector<vector<int>>& sol) {
    int n = maze.size();
    if (x == n - 1 && y == n - 1 && maze[x][y] == 1) {
        sol[x][y] = 1; return true;
    }
    if (x>=0 && x<n && y>=0 && y<n && maze[x][y] == 1) {
        if (sol[x][y] == 1) return false;
        sol[x][y] = 1;
        if (solveMazeUtil(maze, x + 1, y, sol)) return true;
        if (solveMazeUtil(maze, x, y + 1, sol)) return true;
        sol[x][y] = 0; return false;
    }
    return false;
}""",
        "line_map": {6: 1, 9: 3, 10: 4, 12: 6, 13: 7, 14: 8, 15: 9, 16: 10, 17: 11, 18: 13},
        "algorithm_desc": ['1. Start from the top-left cell (0, 0). Goal is to reach the bottom-right cell (n-1, n-1).', '2. From the current cell, try moving in each direction (right, down, left, up).', '3. If the move is valid (within bounds, cell value is 1, not already visited):', '  a. Mark the cell as part of the solution path.', '  b. Recursively try to solve from the new cell.', '  c. If the recursion fails, unmark the cell (backtrack).', '4. If the destination is reached, the path is found.', 'Key Property: Backtracking algorithm. Explores all possible paths. O(4^(n²)) worst case.'],
        "pseudocode": """solve(x, y):
    if (x, y) is destination: mark sol[x][y]=1, return true
    if (x, y) is valid:
        mark sol[x][y] = 1
        if solve(x+1, y) == true: return true
        if solve(x, y+1) == true: return true
        unmark sol[x][y] = 0
    return false""",
        "pseudo_line_map": {10: 1, 12: 2, 13: 3, 14: 4, 15: 5, 16: 6, 17: 7, 18: 8},
    },
    {
        "id": "hamiltonian-cycle",
        "name": "Hamiltonian Cycle",
        "category": "Backtracking",
        "timeComplexity": "O(N!)",
        "spaceComplexity": "O(N)",
        "description": "Finds a closed loop that visits each vertex of a graph exactly once.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    nodes = list(graph.keys())
    n = len(nodes)
    path = [-1] * n
    path[0] = 0
    def is_safe(v, pos):
        if nodes[v] not in graph.get(nodes[path[pos - 1]], {}):
            return False
        if v in path:
            return False
        return True
    def ham_cycle_util(pos):
        if pos == n:
            if nodes[path[0]] in graph.get(nodes[path[pos - 1]], {}):
                return True
            return False
        for v in range(1, n):
            if is_safe(v, pos):
                path[pos] = v
                if ham_cycle_util(pos + 1):
                    return True
                path[pos] = -1
        return False
    if ham_cycle_util(1):
        return [nodes[p] for p in path] + [nodes[path[0]]]
    return []
""",
        "cpp_code": """bool hamCycleUtil(vector<vector<int>>& graph, vector<int>& path, int pos) {
    int V = graph.size();
    if (pos == V) return graph[path[pos - 1]][path[0]] == 1;
    for (int v = 1; v < V; v++) {
        if (isSafe(v, graph, path, pos)) {
            path[pos] = v;
            if (hamCycleUtil(graph, path, pos + 1)) return true;
            path[pos] = -1;
        }
    }
    return false;
}""",
        "line_map": {9: 1, 16: 3, 19: 4, 20: 5, 21: 6, 22: 7, 24: 8, 28: 11},
        "algorithm_desc": ['1. A Hamiltonian cycle visits every vertex exactly once and returns to the starting vertex.', '2. Start from vertex 0. Maintain a path array.', '3. Try adding each unvisited adjacent vertex to the path:', '  a. If the vertex is valid (adjacent to the last vertex in path, not yet visited), add it.', '  b. Recursively try to extend the path.', '  c. If all vertices are included and the last vertex is adjacent to the first, a cycle is found.', '  d. If recursion fails, remove the vertex (backtrack).', 'Key Property: NP-complete. Backtracking with O(n!) worst-case exploration.'],
        "pseudocode": """path[0] = 0
hamCycle(pos):
    if pos == V: return true if edge(path[pos-1], path[0]) exists
    for v = 1 to V-1:
        if isSafe(v, pos):
            path[pos] = v
            if hamCycle(pos+1): return true
            path[pos] = -1
    return false""",
        "pseudo_line_map": {7: 1, 11: 3, 19: 4, 20: 5, 21: 6, 22: 7, 24: 8, 28: 9},
    },
    {
        "id": "branch-and-bound-knapsack",
        "name": "0-1 Knapsack (Branch & Bound)",
        "category": "Branch and Bound",
        "timeComplexity": "O(2^N)",
        "spaceComplexity": "O(N)",
        "description": "Solves 0-1 Knapsack using Least Cost (LC) Branch and Bound tree search.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    W = params.get("W", 50)
    wt = params.get("wt", [10, 20, 30])
    val = params.get("val", [60, 100, 120])
    n = len(val)
    items = sorted(list(zip(wt, val)), key=lambda x: x[1]/x[0], reverse=True)
    arr = [0] * n
    max_profit = 0
    def bound(i, w, p):
        if w >= W: return 0
        p_bound = p
        j = i
        total_w = w
        while j < n and total_w + items[j][0] <= W:
            total_w += items[j][0]
            p_bound += items[j][1]
            j += 1
        if j < n:
            p_bound += (W - total_w) * (items[j][1] / items[j][0])
        return p_bound
    def knapsack_bb(i, w, p):
        nonlocal max_profit
        if w <= W and p > max_profit:
            max_profit = p
        if i == n: return
        if bound(i, w, p) > max_profit:
            knapsack_bb(i + 1, w + items[i][0], p + items[i][1])
            knapsack_bb(i + 1, w, p)
    knapsack_bb(0, 0, 0)
    return max_profit
""",
        "cpp_code": """struct Item { int weight; double value; };

double bound(int i, int w, double p, int n, int W, vector<Item>& items) {
    if (w >= W) return 0;
    double p_bound = p;
    int j = i, total_w = w;
    while (j < n && total_w + items[j].weight <= W) {
        total_w += items[j].weight;
        p_bound += items[j].value;
        j++;
    }
    if (j < n) p_bound += (W - total_w) * (items[j].value / (double)items[j].weight);
    return p_bound;
}

double maxProfit = 0;

void knapsackBB(int i, int w, double p, int n, int W, vector<Item>& items) {
    if (w <= W && p > maxProfit) maxProfit = p;
    if (i == n) return;
    if (bound(i, w, p, n, W, items) > maxProfit) {
        knapsackBB(i + 1, w + items[i].weight, p + items[i].value, n, W, items);
        knapsackBB(i + 1, w, p, n, W, items);
    }
}""",
        "line_map": {10: 3, 11: 4, 12: 5, 13: 6, 15: 7, 16: 8, 17: 9, 18: 10, 20: 12, 21: 13, 22: 18, 24: 19, 26: 20, 27: 21, 28: 22, 29: 23},
        "algorithm_desc": ['1. Branch and Bound is an optimization of backtracking for maximization/minimization problems.', '2. Sort items by value-to-weight ratio in descending order.', '3. Use a priority queue (or DFS) to explore nodes of the decision tree:', '  a. At each node, decide to include or exclude the current item.', '  b. Compute an upper bound (using fractional knapsack greedy) for the remaining items.', '  c. If the upper bound is less than the current best solution, prune the branch.', '4. Track the maximum profit found across all explored branches.', 'Key Property: Pruning dramatically reduces search space. Practical for medium-sized inputs.'],
        "pseudocode": """procedure bound(i, w, p, items, W, n)
    if w >= W then return 0
    end if
    pBound = p
    j = i
    totalWeight = w
    while j < n and totalWeight + items[j].weight <= W do
        totalWeight = totalWeight + items[j].weight
        pBound = pBound + items[j].value
        j = j + 1
    end while
    if j < n then
        pBound = pBound + (W - totalWeight) * (items[j].value / items[j].weight)
    end if
    return pBound
end procedure

procedure knapsackBB(i, w, p, items, W, n)
    if w <= W and p > maxProfit then
        maxProfit = p
    end if
    if i == n then return
    end if
    if bound(i, w, p, items, W, n) > maxProfit then
        knapsackBB(i + 1, w + items[i].weight, p + items[i].value, items, W, n)
        knapsackBB(i + 1, w, p, items, W, n)
    end if
end procedure""",
        "pseudo_line_map": {10: 1, 11: 2, 12: 4, 13: 5, 14: 6, 15: 7, 16: 8, 17: 9, 18: 10, 19: 12, 20: 13, 21: 15, 22: 18, 24: 19, 25: 20, 26: 22, 27: 24, 28: 25, 29: 26},
    },
    {
        "id": "minimum-cut",
        "name": "Minimum Cut Problem",
        "category": "Maximum Flow",
        "timeComplexity": "O(V * E^2)",
        "spaceComplexity": "O(V)",
        "description": "Finds the minimum capacity edge set that disconnects source from sink.",
        "python_code": """def execute(params):
    if not isinstance(params, dict):
        params = {}
    graph = params.get("graph") or {
        "0": {"1": 16, "2": 13},
        "1": {"2": 10, "3": 12},
        "2": {"1": 4, "4": 14},
        "3": {"2": 9, "5": 20},
        "4": {"3": 7, "5": 4},
        "5": {}
    }
    source = params.get("source", "0")
    sink = params.get("sink", "5")
    residual = {}
    for u in graph:
        if u not in residual: residual[u] = {}
        for v, cap in graph[u].items():
            if v not in residual: residual[v] = {}
            residual[u][v] = cap
            residual[v].setdefault(u, 0)
    def bfs():
        visited = set([source])
        queue = [source]
        parent = {source: None}
        while queue:
            u = queue.pop(0)
            for v, cap in residual[u].items():
                if cap > 0 and v not in visited:
                    visited.add(v); parent[v] = u; queue.append(v)
                    if v == sink: return parent
        return None
    while True:
        parent = bfs()
        if not parent: break
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]; path_flow = min(path_flow, residual[u][v]); v = u
        v = sink
        while v != source:
            u = parent[v]; residual[u][v] -= path_flow; residual[v][u] += path_flow; v = u
    visited = set()
    q = [source]
    visited.add(source)
    while q:
        u = q.pop(0)
        for v, cap in residual[u].items():
            if cap > 0 and v not in visited:
                visited.add(v); q.append(v)
    cut_edges = []
    for u in visited:
        for v in graph.get(u, {}):
            if v not in visited:
                cut_edges.append((u, v))
    return cut_edges
""",
        "cpp_code": """bool bfs(map<string, map<string, int>>& residual, string source, string sink, map<string, string>& parent) {
    set<string> visited; visited.insert(source);
    queue<string> q; q.push(source);
    parent[source] = "";
    while (!q.empty()) {
        string u = q.front(); q.pop();
        for (auto& kv : residual[u]) {
            string v = kv.first; int cap = kv.second;
            if (cap > 0 && !visited.count(v)) {
                visited.insert(v); parent[v] = u; q.push(v);
                if (v == sink) return true;
            }
        }
    }
    return false;
}

vector<pair<string, string>> minCut(map<string, map<string, int>>& graph, string source, string sink) {
    map<string, map<string, int>> residual;
    for (auto& uKv : graph) {
        string u = uKv.first;
        for (auto& vKv : uKv.second) {
            string v = vKv.first; int cap = vKv.second;
            residual[u][v] = cap;
            if (!residual[v].count(u)) residual[v][u] = 0;
        }
    }
    map<string, string> parent;
    while (bfs(residual, source, sink, parent)) {
        int path_flow = INT_MAX;
        for (string v = sink; v != source; v = parent[v]) {
            path_flow = min(path_flow, residual[parent[v]][v]);
        }
        for (string v = sink; v != source; v = parent[v]) {
            residual[parent[v]][v] -= path_flow;
            residual[v][parent[v]] += path_flow;
        }
    }
    set<string> visited; visited.insert(source);
    queue<string> q2; q2.push(source);
    while (!q2.empty()) {
        string u = q2.front(); q2.pop();
        for (auto& kv : residual[u]) {
            if (kv.second > 0 && !visited.count(kv.first)) { visited.insert(kv.first); q2.push(kv.first); }
        }
    }
    vector<pair<string, string>> cut_edges;
    for (auto& u : visited) {
        for (auto& kv : graph[u]) {
            if (!visited.count(kv.first)) cut_edges.push_back({u, kv.first});
        }
    }
    return cut_edges;
}""",
        "line_map": {22: 2, 23: 3, 24: 4, 25: 5, 26: 6, 27: 7, 28: 9, 29: 10, 30: 11, 31: 15, 33: 28, 35: 30, 36: 31, 38: 32, 39: 34, 41: 36, 42: 39, 45: 41, 46: 42, 47: 43, 48: 44, 50: 47, 51: 48, 52: 49, 53: 50, 55: 53},
        "algorithm_desc": ['1. A minimum cut partitions the graph into two sets S and T (source in S, sink in T) minimizing the total capacity of edges crossing the cut.', '2. By the Max-Flow Min-Cut Theorem: the value of the maximum flow equals the capacity of the minimum cut.', '3. Compute the max flow using Ford-Fulkerson/Edmonds-Karp.', '4. In the final residual graph, perform BFS/DFS from the source. Reachable vertices form S, the rest form T.', '5. Edges from S to T in the original graph constitute the minimum cut.', 'Key Property: Direct consequence of max-flow computation. Same time complexity as the flow algorithm used.'],
        "pseudocode": """Run Edmonds-Karp to compute max flow residual graph
Find all nodes reachable from source in residual graph (Set S)
Minimum cut edges are (u, v) where u in S and v not in S""",
    },
    {
        "id": "clique-problem",
        "name": "Maximum Clique (Branch & Bound)",
        "category": "NP-Hard Algorithms",
        "timeComplexity": "O(3^(V/3))",
        "spaceComplexity": "O(V)",
        "description": "Finds the largest complete subgraph (clique) in a given graph using Bron-Kerbosch.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    nodes = set(graph.keys())
    max_clique = []
    def bron_kerbosch(r, p, x):
        nonlocal max_clique
        if not p and not x:
            if len(r) > len(max_clique):
                max_clique = list(r)
            return
        for v in list(p):
            neighbors = set(graph.get(v, {}).keys())
            bron_kerbosch(r.union([v]), p.intersection(neighbors), x.intersection(neighbors))
            p.remove(v)
            x.add(v)
    bron_kerbosch(set(), nodes, set())
    return max_clique
""",
        "cpp_code": """set<int> maxClique;

void bronKerbosch(set<int>& R, set<int>& P, set<int>& X, vector<set<int>>& graph) {
    if (P.empty() && X.empty()) {
        if (R.size() > maxClique.size()) maxClique = R;
        return;
    }
    set<int> P_copy = P;
    for (int v : P_copy) {
        set<int> R_new = R; R_new.insert(v);
        set<int> P_new, X_new;
        set_intersection(P.begin(), P.end(), graph[v].begin(), graph[v].end(), inserter(P_new, P_new.begin()));
        set_intersection(X.begin(), X.end(), graph[v].begin(), graph[v].end(), inserter(X_new, X_new.begin()));
        bronKerbosch(R_new, P_new, X_new, graph);
        P.erase(v); X.insert(v);
    }
}""",
        "line_map": {6: 3, 8: 4, 9: 5, 11: 6, 15: 12, 16: 15},
        "algorithm_desc": ['1. A clique is a subset of vertices where every pair is connected by an edge.', '2. Finding the maximum clique is NP-hard.', '3. Backtracking approach: try adding each vertex to the current clique:', '  a. Check if the vertex is adjacent to all vertices already in the clique.', '  b. If yes, add it and recurse to try extending the clique.', '  c. Track the largest clique found.', '  d. Backtrack and try the next vertex.', 'Key Property: NP-complete (decision version). Exponential worst case.'],
        "pseudocode": """BronKerbosch(R, P, X):
    if P and X are empty: report R as a maximal clique
    for each vertex v in P:
        BronKerbosch(R + {v}, P intersect N(v), X intersect N(v))
        P = P - {v}
        X = X + {v}""",
        "pseudo_line_map": {6: 1, 8: 2, 12: 3, 14: 4, 15: 5, 16: 6},
    },
    {
        "id": "independent-set",
        "name": "Maximum Independent Set",
        "category": "NP-Hard Algorithms",
        "timeComplexity": "O(2^V)",
        "spaceComplexity": "O(V)",
        "description": "Finds the largest set of vertices in a graph such that no two are adjacent.",
        "python_code": """def execute(params):
    if not isinstance(params, dict): params = {}
    graph = params.get("graph") if (isinstance(params, dict) and isinstance(params.get("graph"), dict)) else {"0": {"1": 10, "2": 3}, "1": {"2": 1}, "2": {}}
    nodes = list(graph.keys())
    n = len(nodes)
    max_ind_set = []
    def is_independent(subset):
        for u in subset:
            for v in subset:
                if u != v and v in graph.get(u, {}):
                    return False
        return True
    for mask in range(1 << n):
        subset = [nodes[i] for i in range(n) if (mask & (1 << i))]
        if is_independent(subset):
            if len(subset) > len(max_ind_set):
                max_ind_set = subset
    return max_ind_set
""",
        "cpp_code": """bool isIndependent(vector<string>& subset, map<string, vector<string>>& graph) {
    for (auto& u : subset) {
        for (auto& v : subset) {
            if (u != v) {
                for (auto& nb : graph[u]) {
                    if (nb == v) return false;
                }
            }
        }
    }
    return true;
}

vector<string> maxIndependentSet(map<string, vector<string>>& graph) {
    vector<string> nodes;
    for (auto& kv : graph) nodes.push_back(kv.first);
    int n = nodes.size();
    vector<string> maxIndSet;
    for (int mask = 0; mask < (1 << n); mask++) {
        vector<string> subset;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) subset.push_back(nodes[i]);
        }
        if (isIndependent(subset, graph)) {
            if (subset.size() > maxIndSet.size()) maxIndSet = subset;
        }
    }
    return maxIndSet;
}""",
        "line_map": {8: 2, 9: 3, 10: 4, 12: 11, 13: 19, 14: 21, 15: 22, 16: 24, 18: 28},
        "algorithm_desc": ['1. An independent set is a set of vertices where no two are adjacent.', '2. Maximum independent set is NP-hard (complement of minimum vertex cover).', '3. Backtracking approach: for each vertex, decide to include or exclude it.', '  a. If included, remove all its neighbors from consideration.', '  b. Recurse on the remaining graph.', '  c. Track the largest set found.', 'Key Property: On a graph with n vertices, |Max Independent Set| + |Min Vertex Cover| = n.'],
        "pseudocode": """For each subset of vertices in G:
    If no two vertices in subset share an edge:
        If size(subset) > max_size:
            max_size = size(subset)
Return largest independent set
""",
        "pseudo_line_map": {8: 1, 15: 3, 17: 4, 18: 5},
    }
]


# === MIHRUB DSA REPO SYNCHRONIZATION ===
# This block guarantees that all matched algorithms strictly reflect the implementation
# and line mapping from the official repository: https://github.com/mihrub/Data-Structures-and-Algorithms.git

_DSA_CLEAN_CPP = {
    "linear-search": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint linearSearch(int arr[], int n, int key){\n    for (int i = 0; i < n; i++){\n        if (arr[i] == key){\n            return i;\n        }\n    }\n    return -1;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Searching/linear_search.cpp",
    "binary-search": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint binarySearch(int arr[], int n, int key){\n    int start = 0;\n    int end = n;\n\n    while (start <= end){\n        int mid = (start + end) / 2;\n\n        if (arr[mid] == key){\n            return mid;\n        }\n\n        else if (arr[mid] < key){\n            start = mid + 1;\n        }\n\n        else if (arr[mid] > key){\n            end = mid - 1;\n        }\n    }\n    return -1;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Searching/binary_search.cpp",
    "bubble-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid bubbleSort(int arr[], int n){\n    for(int i = 0; i<n-1; i++){\n        for(int j = 0; j<n-i-1; j++){\n            if(arr[j] > arr[j+1]){\n                swap(arr[j],arr[j+1]);\n            }\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/bubble_sort.cpp",
    "quick-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint partition(int arr[],int si,int ei){\n    int i = si-1;\n    int pivot = arr[ei];\n    for(int j = si; j<ei; j++){\n        if(arr[j] <= pivot){\n            i++;\n            swap(arr[i],arr[j]);\n        }\n    }\n    i++;\n    swap(arr[i],arr[ei]);\n    return i;\n}\n\nvoid quickSort(int arr[],int si,int ei){\n    if(si >= ei){\n        return;\n    }\n    int pivot_index = partition(arr,si,ei);\n    quickSort(arr,si,pivot_index-1);\n    quickSort(arr,pivot_index+1,ei);\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/quick_sort.cpp",
    "merge-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid merge(int arr[],int si,int mid,int ei){\n    vector<int> temp;\n    int i = si;\n    int j = mid + 1;\n    while(i <= mid && j <= ei){\n        if(arr[i] <= arr[j]){\n            temp.push_back(arr[i++]);\n        }\n        else{\n            temp.push_back(arr[j++]);\n        }\n    }\n    while(i <= mid){\n        temp.push_back(arr[i++]);\n    }\n    while(j <= ei){\n        temp.push_back(arr[j++]);\n    }\n    for(int idx = si,x = 0; idx <= ei; idx++){\n        arr[idx] = temp[x++];\n    }\n}\n\nvoid mergeSort(int arr[],int si,int ei){\n    if(si >= ei){\n        return;\n    }\n    int mid = si + (ei-si) / 2;\n    mergeSort(arr,si,mid);\n    mergeSort(arr,mid+1,ei);\n    merge(arr,si,mid,ei);\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/merge_sort.cpp",
    "selection-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid selectionSort(int arr[], int n){\n    for(int i = 0; i<n-1; i++){\n        int min_index = i;\n        for(int j = i+1; j<n; j++){\n            if(arr[j] < arr[min_index]){\n                min_index = j;\n            }\n        }\n        swap(arr[i],arr[min_index]);\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/selection_sort.cpp",
    "insertion-sort": "#include <iostream>\n#include <algorithm>\n#include <cmath>\n#include <vector>\n#include <string>\nusing namespace std;\n\nvoid print_array(int arr[], int n){\n    for (int i = 0; i < n; i++){\n        cout << arr[i] << \" \";\n    }\n    cout << endl;\n}\n\nvoid insertionSort(int arr[], int n){\n    for (int i = 1; i < n; i++){\n        int j = i;\n        while (j && arr[j] < arr[j - 1]){\n            swap(arr[j], arr[j - 1]);\n            print_array(arr, n);\n            j--;\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/insertion_sort.cpp",
    "counting-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvector<int> countSort(vector<int> &vec, int n){\n\n    int m = *(max_element(vec.begin(),vec.end()));\n    vector<int> freq(m+1,0);\n\n    for(int i = 0; i<n; i++){\n        freq[vec[i]]++;\n    }\n\n    for(int i = 1; i<=m; i++){\n        freq[i] += freq[i-1];\n    }\n\n    vector<int> ans(n);\n\n    for(int i = n-1; i >= 0; i--){\n        ans[freq[vec[i]] - 1] = vec[i];\n        freq[vec[i]]--;\n    }\n\n    return ans;\n\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/count_sort.cpp",
    "radix-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid countSort(int arr[],int n, int exp){\n\n    int result[n];\n    int count[10] = {0};\n\n    for(int i = 0; i<n; i++){\n        count[(arr[i] / exp) % 10]++;\n    }\n\n    for(int i = 1;i<10; i++){\n        count[i] += count[i-1];\n    }\n\n    for(int i = n-1; i >= 0; i--){\n        int digit = (arr[i] / exp) % 10;\n        result[count[digit] - 1] = arr[i];\n        count[digit]--;\n    }\n\n    for(int i = 0; i<n; i++){\n        arr[i] = result[i];\n    }\n}\n\nvoid radixSort(int arr[],int n){\n    int m = *(max_element(arr,arr+n));\n    for(int exp = 1; m / exp > 0 ; exp *= 10){\n        countSort(arr,n,exp);\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/radix_sort.cpp",
    "bucket-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid bucketSort(float arr[],int n){\n\n    vector<vector<float>> bucket(n);\n\n    float max_ele = *(max_element(arr,arr+n)); \n    float min_ele = *(min_element(arr,arr+n));\n\n    float range = (max_ele - min_ele) / n;\n\n    for(int i = 0; i<n; i++){\n        int index = (arr[i] - min_ele) / range;\n        float diff = (arr[i] - min_ele) / range - index;\n        if(diff == 0 && arr[i] != min_ele){\n            bucket[index-1].push_back(arr[i]);\n        }\n        else{\n            bucket[index].push_back(arr[i]);\n        }\n    }\n\n    for(int i = 0; i<n; i++){\n        if(!bucket[i].empty()){\n            sort(bucket[i].begin(),bucket[i].end());\n        }\n    }\n\n    int k = 0;\n    for(int i = 0; i<bucket.size(); i++){\n        for(int j = 0; j<bucket[i].size(); j++){\n            arr[k++] = bucket[i][j];\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Sorting/bucket_sort.cpp",
    "bfs": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\n#include<cstring>\n#include<queue>\nusing namespace std;\n\n// Time Complexity O(node + edge)   or   Time Complexity O(vertex + edge)\n// Space Complexity O(node)\n\nvoid breadth_first_search(vector<int> adjacency_list[],int edge){\n    bool visited[edge+1];\n    memset(visited,false,sizeof(visited));\n    queue<int> q;\n    q.push(0);\n    visited[0] = true;\n\n    while(!q.empty()){    // O(N)\n        int parent = q.front();\n        q.pop();\n        cout << parent << \" \";\n\n        for(int child : adjacency_list[parent]){   // O(E)\n            if(!visited[child]){\n                q.push(child);\n                visited[child] = true;\n            }\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Graph/breadth_first_search.cpp",
    "dfs": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\n#include<cstring>\nusing namespace std;\n\nvector<int> adjacency_list[105];\nbool visited[1005];\n\nvoid depth_first_search(int source){\n    cout << source << \" \";\n    visited[source] = true;\n    for(int child : adjacency_list[source]){\n        if(!visited[child]){\n            depth_first_search(child);\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Graph/depth_first_search.cpp",
    "dijkstra": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\n#include<queue>\n#include<cstring>\nusing namespace std;\n\nvector<pair<int,int>> adjacency_list[105];\nint dis[105];\n\nvoid dijkstra(int source){   // Time Complexity - O(V*E) for Dijkstra Naive Approach\n    queue<pair<int,int>> q;\n    q.push({source,0});\n    dis[source] = 0;\n    while(!q.empty()){\n        pair<int,int> par = q.front();\n        int par_node = par.first;\n        int par_dis = par.second;\n        q.pop();\n        for(auto child : adjacency_list[par_node]){\n            int child_node = child.first;\n            int child_dis = child.second;\n\n            if(par_dis + child_dis < dis[child_node]){\n                dis[child_node] = par_dis + child_dis;\n                q.push({child_node,dis[child_node]});\n            }\n        }\n    }\n\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Graph/dijkstra.cpp",
    "bellman-ford": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nclass Edge{\npublic:\n    int a,b,c;\n    Edge(int a,int b,int c){\n        this->a = a;\n        this->b = b;\n        this->c = c;\n    }\n};\n\nint node,edge;\nvector<Edge> edge_list;\nint dis[1005];\n\nvoid bellman_ford(){   // Time Complexity = O(V*E)\n    for(int i = 0; i<node-1; i++){\n        for(auto it : edge_list){\n            int a = it.a;\n            int b = it.b;\n            int c = it.c;\n            if(dis[a] != INT_MAX && dis[a] + c < dis[b]){\n                dis[b] = dis[a] + c;\n            }\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Graph/bellman_ford_directed.cpp",
    "floyd-warshall": "#include<iostream>\n#include<vector>\n#include<algorithm>\nusing namespace std;\n\nconst long long INF = 1e18;\n\nvoid floydWarshall(vector<vector<long long>>& adjacency_matrix, int node) {\n    for(int k = 0; k < node; k++){\n        for(int i = 0; i < node; i++){\n            if(adjacency_matrix[i][k] == INF){\n                continue;\n            }\n            for(int j = 0; j < node; j++){\n                if(adjacency_matrix[k][j] == INF){\n                    continue;\n                }\n                adjacency_matrix[i][j] = min(adjacency_matrix[i][j], adjacency_matrix[i][k] + adjacency_matrix[k][j]);\n                adjacency_matrix[i][j] = max(adjacency_matrix[i][j], -INF);\n            }\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Graph/floyd_warshall.cpp",
    "kruskal": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\n#include<cstring>\nusing namespace std;\n\n// Minimum Spanning Tree - Kruskal's Algorithm\n\n\n\nint parent[1005];\nint group_size[1005];\n\nint find(int node){ \n    if(parent[node] == -1){\n        return node;\n    }\n    int leader = find(parent[node]);\n    parent[node] = leader;\n    return leader;\n}\n\nvoid dsu_union(int node1,int node2){\n    int leader1 = find(node1);\n    int leader2 = find(node2);\n    if(group_size[leader1] >= group_size[leader2]){\n        parent[leader2] = leader1;\n        group_size[leader1] += group_size[leader2];\n    }\n    else{\n        parent[leader1] = leader2;\n        group_size[leader2] += group_size[leader1];\n    }\n}\n\nclass Edge{\npublic:\n    int a,b,c;\n    Edge(int a,int b, int c){\n        this->a = a;\n        this->b = b;\n        this->c = c;\n    }\n};\n\nbool cmp(Edge l, Edge r){\n    return l.c < r.c;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Greedy/kruskals_minimum_spanning_tree.cpp",
    "prim": "#include<iostream>\n#include<algorithm>\n#include<vector>\n#include<limits>\n#include<queue>\nusing namespace std;\n\nint primMST(int n,vector<vector<pair<int,int>>> &adj){\n    vector<int> key(n,INT_MAX);\n    vector<bool> inMST(n,false);\n    priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq;\n    key[0] = 0;\n    pq.push({0,0});\n    int totalCost = 0;\n\n    while(!pq.empty()){\n        int u = pq.top().second;\n        pq.pop();\n        if(inMST[u]){\n            continue;\n        }\n        inMST[u] = true;\n        totalCost += key[u];\n\n        for(auto &[v,weight] : adj[u]){\n            if(!inMST[v] && weight < key[v]){\n                key[v] = weight;\n                pq.push({key[v],v});\n            }\n        }\n    }\n    return totalCost;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Greedy/prims_minimum_spanning_tree.cpp",
    "fractional-knapsack": "#include<iostream>\n#include<algorithm>\n#include<vector>\nusing namespace std;\n\nbool comparator(const pair<int,int> &a, const pair<int,int> &b){\n    double a1 = (1.0 * a.first / a.second);\n    double b1 = (1.0 * b.first / b.second);\n    return a1 > b1;\n}\n\ndouble fractionalKnapsack(vector<pair<int,int>> &items, int k){\n    sort(items.begin(),items.end(),comparator);  // O(n logn)\n    double maxVal = 0.0;\n    for(auto &item : items){\n        int value = item.first;\n        int weight = item.second;\n        if(weight <= k){\n            maxVal += value;\n            k -= weight;\n        }\n        else{\n            maxVal += ((double) value / weight) * k;\n            break;\n        }\n    }\n    return maxVal;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Greedy/fractional_knapsack.cpp",
    "huffman": "#include<iostream>\n#include<algorithm>\n#include<vector>\n#include<string>\n#include<unordered_map>\n#include<queue>\nusing namespace std;\n\nstruct Node{\n    char ch;\n    int freq;\n    Node *left;\n    Node *right;\n    Node(char ch, int freq, Node *l = nullptr, Node *r = nullptr){\n        this->ch = ch;\n        this->freq = freq;\n        this->left = l;\n        this->right = r;\n    }\n};\n\nstruct Compare{\n    bool operator()(Node *a, Node *b){\n        return a->freq > b->freq;\n    }\n};\n\nvoid generateCodes(Node *root, string code, unordered_map<char,string> &codes){\n    if(!root){\n        return;\n    }\n    if(!root->left && !root->right){\n        codes[root->ch] = code.empty() ? \"0\" : code;\n        return; \n    }\n    generateCodes(root->left,code + \"0\",codes);\n    generateCodes(root->right,code + \"1\",codes);\n}\n\nNode *buildHuffmanTree(vector<char> &chars, vector<int> &freq){\n    priority_queue<Node*,vector<Node*>,Compare> pq;\n    for(int i = 0; i<chars.size(); i++){\n        pq.push(new Node(chars[i],freq[i]));\n    }\n    while(pq.size() > 1){\n        Node *left = pq.top();\n        pq.pop();\n        Node *right = pq.top();\n        pq.pop();\n        Node *merged = new Node('\\0',left->freq + right->freq,left,right);\n        pq.push(merged); \n    }\n    return pq.top();\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Greedy/huffman_coding.cpp",
    "job-sequencing": "#include<iostream>\n#include<algorithm>\n#include<vector>\nusing namespace std;\n\nstruct Job{\n    char id;\n    int deadline;\n    int profit;\n};\n\nbool compare(Job a, Job b){\n    return a.profit > b.profit;\n}\n\nvoid jobScheduling(vector<Job> &jobs, int n){\n    sort(jobs.begin(),jobs.end(),compare);\n    vector<int> slot(n,-1);\n    for(int i = 0; i<n; i++){\n        for(int j = min(n,jobs[i].deadline) - 1; j >= 0; j--){\n            if(slot[j] == -1){\n                slot[j] = i;\n                break;\n            }\n        }\n    }\n    int totalProfit = 0;\n    cout << \"Scheduled Jobs: \";\n    for (int i = 0; i < n; i++) {\n        if (slot[i] != -1) {\n            cout << jobs[slot[i]].id << \" \";\n            totalProfit += jobs[slot[i]].profit;\n        }\n    }\n    cout << \"\\nTotal Profit: \" << totalProfit << endl;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Greedy/job_sequencing_with_deadline.cpp",
    "lcs": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\n#include<cstring>\nusing namespace std;\n\n// Longest Common Subsequence\n\n\nstring a,b;\nint dp[1005][1005];\n\nint lcs(int i,int j){\n\n    if(i<0 || j<0){\n        return 0;\n    }\n\n    if(dp[i][j] != -1){\n        return dp[i][j];\n    }\n\n    if(a[i] == b[j]){\n        return dp[i][j] = lcs(i-1,j-1) + 1;\n    }\n    else{\n        int op1 = lcs(i-1,j);\n        int op2 = lcs(i,j-1);\n        return dp[i][j] = max(op1,op2);\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Dynamic Programming/longest_common_subsequence.cpp",
    "0-1-knapsack": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint knapsack01(int W, vector<int> weight, vector<int> value, vector<vector<int>> &dp){\n    int n = weight.size();\n    for(int i = 1; i<=n; i++){\n        for(int w = 0; w<=W; w++){\n            dp[i][w] = dp[i-1][w];\n            if(weight[i-1] <= w){\n                dp[i][w] = max(dp[i][w],dp[i-1][w-weight[i-1]] + value[i-1]);\n            }\n        }\n    }\n    return dp[n][W];\n}\n\nvector<int> reconstruct01(int W, vector<int> weight, vector<vector<int>> &dp){\n\n    int n = weight.size();\n    int w = W;\n    vector<int> chosen;\n\n    for(int i = n; i > 0 && w > 0 ; i--){\n        if(dp[i][w] != dp[i-1][w]){\n            chosen.push_back(i-1);\n            w -= weight[i-1];\n        }\n    }\n    reverse(chosen.begin(),chosen.end());\n    return chosen;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Dynamic Programming/knapsack_iterative.cpp",
    "longest-increasing-subsequence": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint mapBase(char c) {\n    switch (c) {\n        case 'A': return 1;\n        case 'C': return 2;\n        case 'G': return 3;\n        case 'T': return 4;\n    }\n    return 0;\n}\n\nint lisTable(vector<int>& val, vector<int>& dp, vector<int>& parent) {\n    int n = val.size();\n    dp.assign(n, 1);\n    parent.assign(n, -1);\n    for(int i = 1; i < n; i++){\n        for(int j = 0; j < i; j++){\n            if (val[j] < val[i] && dp[j] + 1 > dp[i]) {\n                dp[i] = dp[j] + 1;\n                parent[i] = j;\n            }\n        }\n    }\n    return *max_element(dp.begin(), dp.end());\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Dynamic Programming/longest_increasing_subsequence.cpp",
    "subset-sum": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint arr[1005];\n\nbool subset_sum(int i,int sum){  // O(2^N)\n\n    if(i<0){\n        if(sum == 0){\n            return true;\n        }\n        else{\n            return false;\n        }\n    }\n\n    if(sum >= arr[i]){\n        bool op1 = subset_sum(i-1,sum-arr[i]);\n        bool op2 = subset_sum(i-1,sum);\n        return op1 || op2;\n    }\n\n    else{\n        return subset_sum(i-1,sum);\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Dynamic Programming/subset_sum.cpp",
    "unbounded-knapsack": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nint val[1005],weight[1005];\nint dp[1005][1005];\n\nint unbounded_knapsack(int i,int max_weight){\n\n    if(i < 0 || max_weight <= 0){\n        return 0;\n    }\n    if(dp[i][max_weight] != -1){\n        return dp[i][max_weight];\n    }\n\n    if(weight[i] <= max_weight){\n        int op1 = unbounded_knapsack(i,max_weight - weight[i]) + val[i];\n        int op2 = unbounded_knapsack(i-1,max_weight);\n        dp[i][max_weight] = max(op1,op2);\n        return dp[i][max_weight];\n    }\n    else{\n        dp[i][max_weight] = unbounded_knapsack(i-1,max_weight);\n        return dp[i][max_weight];\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Dynamic Programming/unbounded_knapsack.cpp",
    "matrix-chain-multiplication": "#include <bits/stdc++.h>\nusing namespace std;\n\n// arr[] has size N; matrix i has dimensions arr[i-1] x arr[i], for i = 1..N-1\n// dp[i][j]    = min multiplications to compute matrices i..j\n// split[i][j] = k at which the optimal split for i..j happens\n\nlong long solve(int i, int j, const vector<int>& arr,\n                vector<vector<long long>>& dp, vector<vector<int>>& split)\n{\n    if (i >= j) return 0;\n    if (dp[i][j] != -1) return dp[i][j];\n\n    long long ans = LLONG_MAX;\n    for (int k = i; k < j; k++)\n    {\n        long long cost = solve(i, k, arr, dp, split)\n                       + solve(k + 1, j, arr, dp, split)\n                       + 1LL * arr[i - 1] * arr[k] * arr[j];\n        if (cost < ans)\n        {\n            ans = cost;\n            split[i][j] = k;\n        }\n    }\n    return dp[i][j] = ans;\n}\n\nvoid printParens(const vector<vector<int>>& split, int i, int j)\n{\n    if (i == j)\n    {\n        cout << \"A\" << i;\n        return;\n    }\n    cout << \"(\";\n    printParens(split, i, split[i][j]);\n    printParens(split, split[i][j] + 1, j);\n    cout << \")\";\n}\n\nvoid printTable(const vector<vector<long long>>& dp, int n)\n{\n    cout << \"DP table (rows = i, cols = j):\\n\";\n    cout << setw(6) << \" \";\n    for (int j = 1; j <= n; j++) cout << setw(10) << j;\n    cout << \"\\n\";\n    for (int i = 1; i <= n; i++)\n    {\n        cout << setw(6) << i;\n        for (int j = 1; j <= n; j++)\n        {\n            if (j < i) cout << setw(10) << \"-\";\n            else if (i == j) cout << setw(10) << 0;\n            else cout << setw(10) << dp[i][j];\n        }\n        cout << \"\\n\";\n    }\n}\n\n\n// Time: O(N^3), Space: O(N^2)\n\n// Source: mihrub/Data-Structures-and-Algorithms/Dynamic Programming/matrix_chain_multiplication.cpp",
    "n-queens": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nbool isSafe(vector<string> &board, int row, int column, int n){   // O(n)\n    // Horizontal\n    for(int j = 0; j<n; j++){\n        if(board[row][j] == 'Q'){\n            return false;\n        }\n    }\n    // Vertical\n    for(int j = 0; j<n; j++){\n        if(board[j][column] == 'Q'){\n            return false;\n        }\n    }\n    // Left Diagonal\n    for(int i = row, j = column; i>=0 && j>=0; i--,j--){\n        if(board[i][j] == 'Q'){\n            return false;\n        }\n    }\n    // Right Diagonal\n    for(int i = row, j = column; i>=0 && j<n; i--,j++){\n        if(board[i][j] == 'Q'){\n            return false;\n        }\n    }\n    return true;\n}\n\nvoid nQueens(vector<string> &board, int row, int n, vector<vector<string>> &ans){   // O(n!)\n    if(row == n){\n        ans.push_back({board});\n        return;\n    }\n    for(int j = 0; j<n; j++){\n        if(isSafe(board,row,j,n)){\n            board[row][j] = 'Q';\n            nQueens(board,row+1,n,ans);\n            board[row][j] = '.';\n        }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Backtracking/N_Queens.cpp",
    "rat-in-a-maze": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid helper(vector<vector<int>> &mat,int r, int c, string path,vector<string> &ans , vector<vector<bool>> &visited){\n    int n = mat.size();\n    if(r < 0 || c < 0 || r>=n || c>=n || mat[r][c] == 0 || visited[r][c] == true){\n        return;\n    }\n    if(r == n-1 && c == n-1){\n        ans.push_back(path);\n        return;\n    }\n\n    visited[r][c] = true;\n\n    helper(mat,r-1,c,path+\"U\",ans,visited);\n    helper(mat,r,c+1,path+\"R\",ans,visited);\n    helper(mat,r+1,c,path+\"D\",ans,visited);\n    helper(mat,r,c-1,path+\"L\",ans,visited);\n\n    visited[r][c] = false;\n}\n\nvector<string>findPath(vector<vector<int>> &mat){\n    int n = mat.size();\n    string path = \"\";\n    vector<string> ans;\n    vector<vector<bool>> visited(n,vector<bool>(n,false));\n    helper(mat,0,0,path,ans,visited);\n    return ans;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Backtracking/Rat_in_a_Maze.cpp",
    "graph-coloring": "#include <bits/stdc++.h>\nusing namespace std;\n\nint V, m;\nvector<vector<int>> adj;\nvector<int> color;\n\nbool isSafe(int v, int c) {\n    for (int u = 0; u < V; u++)\n        if (adj[v][u] && color[u] == c) return false;\n    return true;\n}\n\nbool solve(int v) {\n    if (v == V) return true;\n    for (int c = 1; c <= m; c++) {\n        if (isSafe(v, c)) {\n            color[v] = c;\n            if (solve(v + 1)) return true;\n            color[v] = 0;   // backtrack\n        }\n    }\n    return false;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Backtracking/graph_coloring_decision.cpp",
    "min-max-finding": "#include<iostream>\nusing namespace std;\n\nstruct Pair{\n    int min;\n    int max;\n};\n\nPair findMinMax(int arr[],int low, int high){\n    Pair left,right,result;\n\n    if(low == high){\n        result.min = result.max = arr[high];\n        return result;\n    }\n\n    if(high == low+1){\n        if(arr[high] > arr[low]){\n            result.max = arr[high];\n            result.min = arr[low];\n        }\n        else{\n            result.min = arr[high];\n            result.max = arr[low];\n        }\n        return result;\n    }\n\n    int mid = (low + high) / 2;\n\n    left = findMinMax(arr,0,mid);\n    right = findMinMax(arr,mid+1,high);\n\n    result.min = min(left.min,right.min);\n    result.max = max(left.max,right.max);\n\n    return result;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Divide and Conquer/min_max.cpp",
    "graham-scan": "#include <iostream>\n#include <vector>\n#include <algorithm>\nusing namespace std;\n\nstruct Point{\n    int x, y;\n};\n\nPoint pivot;\n\n// Returns:\n//  1  -> left turn / counterclockwise\n// -1  -> right turn / clockwise\n//  0  -> collinear\nint orientation(Point A, Point B, Point C){\n    long long value = (long long)(B.x - A.x) * (C.y - A.y) - (long long)(B.y - A.y) * (C.x - A.x);\n    if(value > 0)\n        return 1;\n    if(value < 0)\n        return -1;\n    return 0;\n}\n\n// Squared distance between two points\nlong long dist(Point A, Point B) {\n    long long dx = B.x - A.x;\n    long long dy = B.y - A.y;\n    return dx * dx + dy * dy;\n}\n\n// Compare points based on their angle from the pivot\nbool comparePoints(Point A, Point B){\n    int turn = orientation(pivot, A, B);\n    // Same angle\n    if (turn == 0)\n        return dist(pivot, A) < dist(pivot, B);\n    // Counterclockwise order\n    return turn > 0;\n}\n\n\nvoid grahamScan(vector<Point> points){\n    int n = points.size();\n    // At least 3 points are required\n    if(n < 3){\n        cout << \"Convex hull is not possible.\" << endl;\n        return;\n    }\n    int lowest = 0;\n    for (int i = 1; i<n; i++){\n        if(points[i].y < points[lowest].y || (points[i].y == points[lowest].y && points[i].x < points[lowest].x)){\n            lowest = i;\n        }\n    }\n    // Put pivot at index 0\n    swap(points[0], points[lowest]);\n    pivot = points[0];\n    sort(points.begin() + 1, points.end(), comparePoints);\n    vector<Point> filtered;\n    // Pivot is always included\n    filtered.push_back(points[0]);\n    for(int i = 1; i<n; i++){\n        // Skip points having the same angle\n        // Keep the farthest point\n        while(i < n - 1 && orientation(pivot, points[i],points[i + 1]) == 0){\n            i++;\n        }\n        filtered.push_back(points[i]);\n    }\n\n    if(filtered.size()<3){\n        cout << \"Convex hull is not possible.\" << endl;\n        return;\n    }\n\n    vector<Point> hull;\n    // First three points\n    hull.push_back(filtered[0]);\n    hull.push_back(filtered[1]);\n    hull.push_back(filtered[2]);\n\n    // Process remaining points\n    for(int i = 3; i<filtered.size(); i++){\n        // Remove points that make a right turn\n        // or are collinear\n        while(hull.size() >= 2 && orientation(hull[hull.size() - 2], hull[hull.size() - 1],filtered[i]) <= 0){\n            hull.pop_back();\n        }\n        // Add current point\n        hull.push_back(filtered[i]);\n    }\n\n    cout << \"Convex Hull Points:\" << endl;\n\n    for(Point P : hull){\n        cout << \"(\"<< P.x << \", \"<< P.y << \")\" << endl;\n    }\n\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Divide and Conquer/graham_scan.cpp",
    "quick-hull": "#include<iostream>\n#include<algorithm>\n#include<vector>\nusing namespace std;\n\nstruct Point{\n    int x;\n    int y;\n};\n\nint side(Point A,Point B,Point P){\n    return (B.x - A.x) * (P.y - A.y) - (B.y - A.y) * (P.x - A.x);\n}\n\nint distanceFromLine(Point A,Point B,Point P){\n    return abs(side(A,B,P));\n}\n\nvoid findHull(vector<Point> points,Point A,Point B){\n    if(points.empty()){\n        return;\n    }\n    int farthest = 0;\n    for(int i = 1; i<points.size(); i++){\n        if(distanceFromLine(A,B,points[i]) > distanceFromLine(A,B,points[farthest])){\n            farthest = i;\n        }\n    }\n    Point C = points[farthest];\n    cout << \"( \" << C.x << \", \" << C.y << \" )\" << endl;\n\n    vector<Point> set1;\n    vector<Point> set2;\n    for(Point P : points){\n        if(P.x == C.x && P.y == C.y){\n            continue;\n        }\n        if(side(A,C,P) > 0){\n            set1.push_back(P);\n        }\n        else if(side(C,B,P) > 0){\n            set2.push_back(P);\n        }\n    }\n    findHull(set1,A,C);\n    findHull(set2,C,B);\n}\n\nvoid quickHull(vector<Point> points){\n    int n = points.size();\n    if(n < 3){\n        cout << \"At least 3 points required.\" << endl;\n        return;\n    }\n    Point left = points[0];\n    Point right = points[0];\n    for(Point P : points){\n        if(P.x < left.x){\n            left = P;\n        }\n        if(P.x > right.x){\n            right = P;\n        }\n    }\n    vector<Point> upper;\n    vector<Point> lower;\n    for(Point P : points){\n        int value = side(left,right,P);\n        if(value > 0){\n            upper.push_back(P);\n        }\n        else if(value < 0){\n            lower.push_back(P);\n        }\n    }\n    cout << \"Convex Hull Points: \" << endl;\n    cout << \"( \" << left.x << \", \" << left.y << \" )\" << endl;\n    cout << \"( \" << right.x << \", \" << right.y << \" )\" << endl;\n    findHull(upper,left,right);\n    findHull(lower,right,left);\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Divide and Conquer/quick_hull.cpp",
    "strassen-matrix": "#include<iostream>\n#include<vector>\nusing namespace std;\n\nvector<vector<long long>> addMatrix(vector<vector<long long>> a, vector<vector<long long>> b){\n    int n = a.size();\n    vector<vector<long long>> c(n, vector<long long>(n, 0));\n    for(int i = 0; i < n; i++){\n        for(int j = 0; j < n; j++){\n            c[i][j] = a[i][j] + b[i][j];\n        }\n    }\n    return c;\n}\n\nvector<vector<long long>> subMatrix(vector<vector<long long>> a, vector<vector<long long>> b){\n    int n = a.size();\n    vector<vector<long long>> c(n, vector<long long>(n, 0));\n    for(int i = 0; i < n; i++){\n        for(int j = 0; j < n; j++){\n            c[i][j] = a[i][j] - b[i][j];\n        }\n    }\n    return c;\n}\n\nvector<vector<long long>> matrixMultiplicationStrassen(vector<vector<long long>> a, vector<vector<long long>> b){\n    int n = a.size();\n    if(n == 1){\n        return {{(long long)a[0][0] * b[0][0]}};\n    }\n\n    int k = n / 2;\n    vector<vector<long long>> a11(k, vector<long long>(k)), a12(k, vector<long long>(k)),\n                              a21(k, vector<long long>(k)), a22(k, vector<long long>(k));\n    vector<vector<long long>> b11(k, vector<long long>(k)), b12(k, vector<long long>(k)),\n                              b21(k, vector<long long>(k)), b22(k, vector<long long>(k));\n\n    for(int i = 0; i < k; i++){\n        for(int j = 0; j < k; j++){\n            a11[i][j] = a[i][j];\n            a12[i][j] = a[i][j + k];\n            a21[i][j] = a[i + k][j];\n            a22[i][j] = a[i + k][j + k];\n\n            b11[i][j] = b[i][j];\n            b12[i][j] = b[i][j + k];\n            b21[i][j] = b[i + k][j];\n            b22[i][j] = b[i + k][j + k];\n        }\n    }\n\n    vector<vector<long long>> m1 = matrixMultiplicationStrassen(addMatrix(a11, a22), addMatrix(b11, b22));\n    vector<vector<long long>> m2 = matrixMultiplicationStrassen(addMatrix(a21, a22), b11);\n    vector<vector<long long>> m3 = matrixMultiplicationStrassen(a11, subMatrix(b12, b22));\n    vector<vector<long long>> m4 = matrixMultiplicationStrassen(a22, subMatrix(b21, b11));\n    vector<vector<long long>> m5 = matrixMultiplicationStrassen(addMatrix(a11, a12), b22);\n    vector<vector<long long>> m6 = matrixMultiplicationStrassen(subMatrix(a21, a11), addMatrix(b11, b12));\n    vector<vector<long long>> m7 = matrixMultiplicationStrassen(subMatrix(a12, a22), addMatrix(b21, b22));\n\n    \n    vector<vector<long long>> c11 = addMatrix(subMatrix(addMatrix(m1, m4), m5), m7);\n    vector<vector<long long>> c12 = addMatrix(m3, m5);\n    vector<vector<long long>> c21 = addMatrix(m2, m4);\n    vector<vector<long long>> c22 = addMatrix(subMatrix(addMatrix(m1, m3), m2), m6);\n\n    vector<vector<long long>> c(n, vector<long long>(n, 0));\n    for(int i = 0; i < k; i++){\n        for(int j = 0; j < k; j++){\n            c[i][j] = c11[i][j];\n            c[i][j + k] = c12[i][j];\n            c[i + k][j] = c21[i][j];\n            c[i + k][j + k] = c22[i][j];\n        }\n    }\n\n    return c;\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Matrix Multiplication/strassens_matrix_multiplication.cpp",
    "disjoint-set": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\n#include<cstring>\nusing namespace std;\n\nint parent[1005];\nint group_size[1005];\n\nint find(int node){   // O(logn)\n    if(parent[node] == -1){\n        return node;\n    }\n    int leader = find(parent[node]);\n    parent[node] = leader;\n    return leader;\n}\n\nvoid dsu_union(int node1,int node2){\n    int leader1 = find(node1);\n    int leader2 = find(node2);\n    if(group_size[leader1] >= group_size[leader2]){\n        parent[leader2] = leader1;\n        group_size[leader1] += group_size[leader2];\n    }\n    else{\n        parent[leader1] = leader2;\n        group_size[leader2] += group_size[leader1];\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Disjoint Set Union/union.cpp",
    "heap-sort": "#include<iostream>\n#include<algorithm>\n#include<cmath>\n#include<vector>\n#include<string>\nusing namespace std;\n\nvoid insert(vector<int> &v, int val){\n    v.push_back(val);\n    int current_index = v.size() - 1;\n\n    while(current_index != 0){\n        int parent_index = (current_index - 1)/2;\n        if(v[current_index] > v[parent_index])\n            swap(v[current_index],v[parent_index]);\n        else    \n            break;\n        current_index = parent_index;        \n    }\n}\n\nvoid print(vector<int> v){\n    for(int a : v){\n        cout << a << \" \";\n    }\n    cout << endl;\n}\n\nvoid erase(vector<int> &v){\n    v[0] = v.back();\n    v.pop_back();\n    int current_index = 0;\n\n    while(true){\n\n    int left_child_index = 2 * current_index + 1;\n    int right_child_index = 2 * current_index + 2;\n\n    int left_value = INT_MIN;\n    int right_value = INT_MIN;\n\n    if(left_child_index < v.size()){\n        left_value = v[left_child_index];\n    }\n    if(right_child_index < v.size()){\n        right_value = v[right_child_index];\n    }\n\n    if(left_value >= right_value && left_value > v[current_index]){\n        swap(v[left_child_index],v[current_index]);\n        current_index = left_child_index;\n    }\n    else if(right_value > left_value && right_value > v[current_index]){\n        swap(v[right_child_index],v[current_index]);\n        current_index = right_child_index;\n    }\n    else{\n        break;\n    }\n    }\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Heap/delete_in_max_heap.cpp",
    "pre-order-traversal": "#include<iostream>\n#include<vector>\nusing namespace std;\n\nclass Node{\npublic:\n    int data;\n    Node* left;\n    Node* right;\n\n    Node(int data){\n        this->data = data;\n        this->left = NULL;\n        this->right = NULL;\n    }\n};\n\nvoid pre_order(Node* root){\n    if(root == NULL){\n        return;\n    }\n    cout << root->data << \" \";\n    pre_order(root->left);\n    pre_order(root->right);\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Lab Work/preorder.cpp",
    "in-order-traversal": "#include<iostream>\n#include<vector>\nusing namespace std;\n\nclass Node{\npublic:\n    int data;\n    Node* left;\n    Node* right;\n\n    Node(int data){\n        this->data = data;\n        this->left = NULL;\n        this->right = NULL;\n    }\n};\n\nvoid in_order(Node* root){\n    if(root == NULL){\n        return;\n    }\n    in_order(root->left);\n    cout << root->data << \" \";\n    in_order(root->right);\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Lab Work/in_order.cpp",
    "post-order-traversal": "#include<iostream>\n#include<vector>\nusing namespace std;\n\nclass Node{\npublic:\n    int data;\n    Node* left;\n    Node* right;\n\n    Node(int data){\n        this->data = data;\n        this->left = NULL;\n        this->right = NULL;\n    }\n};\n\nvoid post_order(Node* root){\n    if(root == NULL){\n        return;\n    }\n    post_order(root->left);\n    post_order(root->right);\n    cout << root->data << \" \";\n}\n\n// Source: mihrub/Data-Structures-and-Algorithms/Lab Work/post_order.cpp"
}

_DSA_LINE_MAPS = {
    "linear-search": {
        "3": 10,
        "6": 10,
        "7": 8,
        "8": 8,
        "13": 9,
        "14": 10,
        "15": 11
    },
    "binary-search": {
        "3": 15,
        "6": 15,
        "7": 8,
        "8": 8,
        "13": 9,
        "14": 8,
        "15": 12,
        "16": 13,
        "17": 15,
        "18": 16
    },
    "lcs": {
        "3": 17,
        "4": 15,
        "5": 15,
        "6": 15,
        "7": 15,
        "8": 21,
        "9": 21,
        "10": 21,
        "11": 21,
        "12": 21,
        "14": 21
    },
    "0-1-knapsack": {
        "3": 13,
        "4": 8,
        "5": 8,
        "6": 8,
        "7": 9,
        "8": 10,
        "9": 10,
        "10": 11,
        "11": 13,
        "12": 14,
        "14": 12
    },
    "kruskal": {
        "6": 48,
        "8": 13,
        "9": 16,
        "10": 17,
        "11": 21,
        "12": 22,
        "14": 25,
        "15": 26,
        "16": 27,
        "17": 33,
        "19": 13,
        "20": 38,
        "21": 38,
        "22": 40,
        "23": 40,
        "25": 48,
        "26": 40,
        "27": 40,
        "28": 40,
        "29": 26,
        "30": 25,
        "31": 25
    },
    "prim": {
        "6": 9,
        "8": 10,
        "9": 14,
        "11": 16,
        "12": 17,
        "13": 17,
        "14": 17,
        "15": 25,
        "16": 26,
        "17": 27,
        "18": 27,
        "19": 28,
        "21": 19,
        "22": 22,
        "23": 23,
        "25": 31
    },
    "dijkstra": {
        "6": 10,
        "8": 11,
        "9": 16,
        "10": 14,
        "11": 14,
        "12": 15,
        "14": 17,
        "15": 18,
        "16": 18,
        "17": 18,
        "18": 19,
        "19": 20,
        "20": 19,
        "22": 17,
        "24": 21,
        "25": 21,
        "26": 21,
        "28": 22,
        "29": 26,
        "30": 27,
        "31": 28
    },
    "bubble-sort": {
        "3": 8,
        "4": 9,
        "5": 10,
        "6": 11,
        "7": 12
    },
    "counting-sort": {
        "3": 8,
        "4": 11,
        "5": 28,
        "6": 8,
        "7": 11,
        "9": 13,
        "10": 13,
        "11": 11,
        "13": 17,
        "14": 17,
        "16": 11,
        "17": 17,
        "18": 13,
        "19": 11,
        "20": 11,
        "22": 13,
        "23": 13
    },
    "radix-sort": {
        "3": 8,
        "4": 13,
        "5": 11,
        "7": 13,
        "8": 14,
        "9": 11,
        "11": 17,
        "12": 18,
        "14": 21,
        "15": 13,
        "16": 14,
        "17": 14,
        "18": 11,
        "19": 17,
        "21": 13,
        "22": 14,
        "25": 8,
        "26": 8,
        "27": 8,
        "28": 8,
        "29": 34,
        "30": 34,
        "31": 34,
        "32": 14
    },
    "n-queens": {
        "3": 28,
        "4": 23,
        "5": 12,
        "6": 22,
        "7": 23,
        "8": 12,
        "9": 28,
        "10": 23,
        "11": 12,
        "12": 12,
        "15": 37,
        "16": 12,
        "17": 10,
        "18": 42,
        "19": 44,
        "20": 42,
        "21": 12,
        "22": 8,
        "23": 12,
        "26": 11,
        "27": 37,
        "28": 10,
        "29": 36
    },
    "fractional-knapsack": {
        "3": 18,
        "4": 6,
        "5": 6,
        "6": 6,
        "7": 13,
        "9": 12,
        "10": 15,
        "11": 12,
        "13": 13,
        "15": 7,
        "16": 7,
        "18": 15,
        "19": 23,
        "20": 18,
        "21": 17,
        "22": 16,
        "23": 7,
        "25": 17,
        "26": 16,
        "27": 6,
        "28": 7,
        "29": 24
    },
    "huffman": {
        "5": 29,
        "6": 23,
        "7": 14,
        "9": 14,
        "10": 42,
        "12": 42,
        "13": 42,
        "15": 40,
        "16": 45,
        "17": 12,
        "18": 13,
        "20": 50,
        "21": 14,
        "22": 37,
        "24": 50,
        "26": 14
    },
    "bellman-ford": {
        "6": 18,
        "8": 20,
        "9": 22,
        "10": 22,
        "11": 22,
        "13": 23,
        "14": 24,
        "15": 24,
        "16": 28,
        "17": 29,
        "18": 29,
        "20": 33,
        "21": 33,
        "22": 33,
        "23": 33,
        "25": 33,
        "26": 33,
        "27": 33
    },
    "floyd-warshall": {
        "5": 8,
        "6": 8,
        "8": 8,
        "10": 8,
        "11": 8,
        "13": 8,
        "14": 8,
        "15": 8,
        "16": 8,
        "17": 8,
        "19": 9,
        "20": 10,
        "21": 14,
        "22": 15,
        "23": 18,
        "24": 18
    },
    "quick-sort": {
        "3": 10,
        "4": 9,
        "5": 11,
        "6": 12,
        "7": 9,
        "8": 14,
        "9": 14,
        "10": 19,
        "13": 8,
        "14": 12,
        "15": 14,
        "16": 27,
        "17": 27,
        "19": 27
    },
    "merge-sort": {
        "2": 8,
        "3": 9,
        "4": 9,
        "5": 9,
        "6": 9,
        "7": 9,
        "8": 9,
        "9": 9,
        "10": 9,
        "11": 10,
        "12": 11,
        "13": 10,
        "14": 12,
        "15": 13,
        "16": 14,
        "17": 14,
        "18": 16,
        "19": 17,
        "20": 17,
        "21": 12,
        "22": 20,
        "23": 21,
        "24": 21,
        "25": 21,
        "26": 23,
        "27": 24,
        "28": 24,
        "29": 24,
        "31": 31,
        "32": 31,
        "33": 32,
        "34": 35,
        "35": 36,
        "36": 37,
        "37": 38,
        "39": 31
    },
    "insertion-sort": {
        "2": 19,
        "3": 19,
        "4": 16,
        "5": 10,
        "6": 16,
        "7": 18,
        "8": 18,
        "9": 18,
        "10": 18
    },
    "selection-sort": {
        "2": 16,
        "3": 16,
        "4": 9,
        "5": 9,
        "6": 11,
        "7": 12,
        "8": 11,
        "9": 16
    },
    "bfs": {
        "5": 18,
        "6": 17,
        "7": 16,
        "9": 20,
        "10": 21,
        "11": 23,
        "12": 25,
        "13": 26,
        "14": 28,
        "15": 27
    },
    "dfs": {
        "5": 10,
        "6": 10,
        "8": 12,
        "9": 14,
        "10": 13,
        "11": 15,
        "12": 16,
        "13": 17,
        "15": 12
    },
    "pre-order-traversal": {
        "10": 18,
        "11": 18,
        "13": 18,
        "14": 19,
        "15": 22,
        "16": 23,
        "17": 23,
        "18": 23,
        "20": 18
    },
    "in-order-traversal": {
        "10": 18,
        "11": 18,
        "13": 18,
        "14": 19,
        "15": 19,
        "16": 19,
        "18": 22,
        "19": 22,
        "20": 22,
        "21": 22,
        "23": 23,
        "25": 24,
        "26": 24,
        "27": 24,
        "28": 24,
        "30": 18
    },
    "post-order-traversal": {
        "10": 18,
        "11": 18,
        "13": 18,
        "14": 19,
        "15": 22,
        "16": 22,
        "17": 22,
        "18": 24,
        "20": 18
    },
    "heap-sort": {
        "4": 34,
        "5": 32,
        "6": 36,
        "7": 37,
        "8": 49,
        "9": 51,
        "10": 53,
        "11": 55,
        "12": 57,
        "13": 50,
        "14": 34,
        "16": 10,
        "17": 12,
        "18": 12,
        "19": 29,
        "20": 30,
        "21": 34
    },
    "longest-increasing-subsequence": {
        "2": 24,
        "3": 24,
        "4": 19,
        "5": 15,
        "6": 20,
        "7": 22,
        "8": 23,
        "9": 24,
        "10": 24,
        "11": 30
    },
    "subset-sum": {
        "2": 12,
        "3": 21,
        "4": 13,
        "5": 8,
        "6": 22,
        "7": 22,
        "8": 12,
        "9": 22,
        "10": 22,
        "11": 21,
        "12": 22,
        "14": 22,
        "15": 14
    },
    "disjoint-set": {
        "4": 9,
        "5": 10,
        "6": 12,
        "7": 13,
        "8": 17,
        "9": 18,
        "10": 21,
        "11": 22,
        "12": 23,
        "13": 24,
        "14": 24,
        "15": 29,
        "16": 24,
        "17": 25,
        "18": 28,
        "19": 25,
        "20": 26,
        "22": 21,
        "23": 21,
        "24": 21,
        "25": 21,
        "26": 21,
        "27": 21,
        "28": 12,
        "29": 12,
        "30": 21
    },
    "graph-coloring": {
        "4": 4,
        "5": 4,
        "6": 4,
        "7": 6,
        "9": 8,
        "10": 9,
        "11": 10,
        "12": 10,
        "13": 11,
        "15": 14,
        "16": 15,
        "17": 15,
        "18": 16,
        "19": 17,
        "20": 18,
        "21": 19,
        "22": 19,
        "23": 20,
        "24": 23,
        "26": 14
    },
    "graham-scan": {
        "4": 57,
        "5": 57,
        "6": 46,
        "8": 16,
        "9": 19,
        "10": 18,
        "11": 19,
        "13": 16,
        "14": 19,
        "16": 16,
        "17": 19,
        "19": 57,
        "20": 57,
        "22": 47,
        "23": 51,
        "24": 87,
        "25": 47,
        "26": 47,
        "27": 19
    },
    "bucket-sort": {
        "2": 20,
        "3": 20,
        "4": 20,
        "5": 8,
        "6": 8,
        "7": 21,
        "8": 17,
        "9": 17,
        "10": 8,
        "11": 21,
        "12": 8,
        "13": 8,
        "14": 17,
        "15": 30,
        "16": 8,
        "17": 8,
        "18": 8
    },
    "min-max-finding": {
        "2": 12,
        "3": 17,
        "4": 9,
        "5": 12,
        "6": 14,
        "7": 17,
        "8": 18,
        "9": 9,
        "11": 9,
        "12": 29,
        "13": 29,
        "14": 32,
        "15": 14,
        "16": 18,
        "17": 14
    },
    "strassen-matrix": {
        "2": 29,
        "3": 29,
        "4": 5,
        "5": 10,
        "6": 7,
        "7": 5,
        "8": 5,
        "9": 7,
        "10": 5,
        "11": 5,
        "12": 5,
        "13": 10,
        "14": 62,
        "15": 63,
        "16": 64,
        "17": 65,
        "18": 62,
        "19": 13
    },
    "quick-hull": {
        "2": 20,
        "3": 24,
        "4": 51,
        "5": 11,
        "6": 11,
        "7": 12,
        "8": 15,
        "9": 16,
        "10": 19,
        "11": 20,
        "12": 23,
        "13": 24,
        "14": 25,
        "16": 29,
        "17": 35,
        "18": 32,
        "19": 34,
        "20": 38,
        "21": 38,
        "22": 41,
        "23": 45,
        "24": 46,
        "25": 55,
        "26": 56,
        "27": 58,
        "28": 61,
        "29": 65,
        "30": 34,
        "31": 68,
        "32": 38,
        "33": 38,
        "34": 79,
        "35": 80,
        "36": 12
    },
    "job-sequencing": {
        "2": 21,
        "3": 21,
        "4": 17,
        "5": 20,
        "6": 18,
        "7": 19,
        "8": 20,
        "9": 8,
        "10": 20,
        "11": 21,
        "12": 18,
        "13": 9,
        "14": 23,
        "15": 13
    },
    "unbounded-knapsack": {
        "2": 13,
        "3": 11,
        "4": 11,
        "5": 8,
        "6": 8,
        "7": 16,
        "8": 16,
        "9": 11,
        "10": 13,
        "11": 23,
        "12": 17
    },
    "matrix-chain-multiplication": {
        "2": 11,
        "3": 46,
        "4": 46,
        "5": 46,
        "6": 46,
        "7": 48,
        "8": 12,
        "9": 12,
        "10": 15,
        "11": 12,
        "12": 12,
        "13": 12,
        "14": 12
    },
    "rat-in-a-maze": {
        "2": 10,
        "3": 10,
        "4": 9,
        "5": 10,
        "6": 8,
        "7": 11,
        "8": 8,
        "9": 13,
        "10": 13,
        "11": 11,
        "12": 10,
        "13": 13,
        "14": 13,
        "15": 13,
        "16": 13,
        "19": 11,
        "20": 10,
        "21": 11
    }
}

for _algo in ALGORITHMS:
    _aid = _algo.get("id")
    if _aid in _DSA_CLEAN_CPP:
        _algo["cpp_code"] = _DSA_CLEAN_CPP[_aid]
        # Convert string line number keys to integer keys for tracer compatibility
        _algo["line_map"] = {int(k): v for k, v in _DSA_LINE_MAPS[_aid].items()}


# ─── mihrub/Data-Structures-and-Algorithms: the rest of the repository ──────
# Linked lists, stacks, queues, trees (incl. AVL), heaps, hashing and the
# algorithm variants not covered above. See app/registry/dsa/__init__.py.
from app.registry.dsa import DSA_ALGORITHMS as _DSA_ALGORITHMS  # noqa: E402

ALGORITHMS.extend(_DSA_ALGORITHMS)
