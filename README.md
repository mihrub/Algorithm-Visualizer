# AlgoBench — Interactive Algorithm Visualizer & Comparison Engine

> **Visualize, step through, analyze, and compare algorithms interactively.** Built to cover a complete CSE 2201 (Algorithm Analysis & Design) syllabus and every program in the [Data Structures and Algorithms](https://github.com/mihrub/Data-Structures-and-Algorithms) repository: 211 algorithms with real-time data structure animations, active code tracing, live variable tracking, empirical complexity plotting and dynamic trace quizzes.

> **Code credit:** the C++ programs come from **[mihrub/Data-Structures-and-Algorithms](https://github.com/mihrub/Data-Structures-and-Algorithms)**. The few algorithms that repository does not cover use C++ written for AlgoBench.

![AlgoBench visualizing Dijkstra's shortest path, with the C++ line highlighted](docs/screenshots/visualize.png)

---

## 🌟 Key Features

### 1. 🎨 Multi-Data-Structure Animated Visualization
- **Dynamic Renderers**: Dedicated visualizers for arrays, DP tables, graphs, grids and mazes, linked lists (singly, doubly, circular, with cycles), binary trees and BSTs (with AVL heights and balance factors), stacks, queues and deques, hash tables, heaps, union-find forests, segment trees, Fenwick trees, tries, Karatsuba and Strassen workspaces, and convex hulls.
- **Step Captions**: A sentence above the stage says what each step did, with facts like depth or sizes and running counts of comparisons and writes.
- **Legend**: Marks the live pointer, what was written this step, and what was compared.
- **Program Output**: What the program prints, with the last step saying what came out.

### 2. ▶️ Playback Controls
- Play / pause, first, previous, next and last step.
- A timeline you can drag to any step, with marks where values were written.
- Six speeds from 0.25× to 4×.

### 3. ⚡ Real-Time Code Tracing & Line Highlighting
- **Multi-Language Support**: View every algorithm in **C++**, **Python**, and **Pseudocode**, with the running line and its number highlighted as you step.
- **Monaco Editor Integration**: The same editor as VS Code, for clear syntax highlighting.
- **Copy Button**: Copy the code in the chosen language; your language choice is remembered.

### 4. 🔍 Variable & Call-Stack Inspector
- **Run Input**: The input of the current run, with a **Change input** button.
- **Live Local Variables**: Every variable's value at every step; a changed value shows the old one struck through.
- **Recursion Call Stack**: The waiting calls with their arguments (e.g., Quick Sort, Merge Sort, N-Queens, tree traversals).

### 5. 🧠 Notes
- Best, average and worst case time, extra space, and the numbered steps of the algorithm.
- **Where the code comes from**: a link to the C++ file in the Data Structures and Algorithms repository.

### 6. 📊 Empirical vs. Theoretical Complexity Plotting
- Count real operations (comparisons + writes) across growing input sizes.
- Plot them against the algorithm's expected Big-O curve.

### 7. ❓ Concept Quizzes
- Auto-generated questions on best, average and worst case time, extra space, categories, and the order of each algorithm's steps, for all 211 algorithms.
- Instant feedback that shows the right answer, a running score, and a **Next question** button.

### 8. ⚔️ Side-by-Side Comparison Mode
- Pick any two algorithms (e.g. **Kruskal's vs. Prim's** or **Dijkstra vs. Bellman-Ford**) and step through them on one shared timeline.
- A table of steps, comparisons, writes, average time and extra space on every step, marking which one does less work.

### 9. 🛠️ Custom Input Support
- Edit the input as JSON, checked before it runs, with a clear message when something is wrong.
- **Fill with** Random, Sorted, Reversed or Nearly sorted arrays of any size.
- Edit graph edges and switch between directed and undirected.
- **Reset** back to the default input.

### 10. 📋 Cheat Sheet & Markdown Export
- Best, average and worst case time, extra space and steps for the whole catalog, copied in one click or downloaded as Markdown (`AlgoBench_Cheat_Sheet.md`).

### 11. 🧭 Navigation & Shortcuts
- 211 algorithms in 20 numbered sections, with search and a list you can hide.
- A direct link to every algorithm (`/app/#merge-sort`).
- Keyboard shortcuts for everything, with a help dialog (`?`).

### 12. 🌓 Themes, Phones & Offline
- Light and dark themes.
- Layouts for phones and tablets, with the algorithm list in a drawer.
- The algorithm list and code still load when the backend is down; stepping through a run needs the backend.
- A landing page at `/` that introduces the app.

---

## 📸 Screenshots

| Variables & call stack | Notes & measured growth |
|---|---|
| ![Variables tab during Merge Sort, with the call stack](docs/screenshots/variables.png) | ![Notes tab with steps, source link and growth chart](docs/screenshots/notes.png) |
| **Quiz** | **Compare mode** |
| ![Quiz tab with an answered question](docs/screenshots/quiz.png) | ![Bubble Sort and Insertion Sort compared side by side](docs/screenshots/compare.png) |
| **Custom input** | **Dark theme** |
| ![Custom input dialog with fill presets](docs/screenshots/custom-input.png) | ![AVL tree insertion in the dark theme](docs/screenshots/dark-mode.png) |

---

## 📚 Algorithm Catalog (211 Algorithms)

AlgoBench covers 211 algorithms across 20 categories:

### 1. Arrays

| # | Algorithm | Average Time |
|---|---|---|
| 1.1 | Array Traversal | `O(n)` |
| 1.2 | Array Reverse Traversal | `O(n)` |
| 1.3 | Array Insertion (Shift Right) | `O(n)` |
| 1.4 | Array Insertion into a New Array | `O(n)` |
| 1.5 | Array Deletion (Shift Left) | `O(n)` |
| 1.6 | Array Deletion by Value | `O(n)` |
| 1.7 | Array Deletion into a New Array | `O(n)` |
| 1.8 | Merge Two Arrays (Sort, Then Merge) | `O(n² + m²)` |

### 2. Searching

| # | Algorithm | Average Time |
|---|---|---|
| 2.1 | Linear Search | `O(N)` |
| 2.2 | Binary Search | `O(log N)` |
| 2.3 | Binary Search (Recursive) | `O(log n)` |
| 2.4 | Binary Search Queries | `O(n log n + q log n)` |
| 2.5 | Ternary Search | `O(log n)` |
| 2.6 | Linear Search: All Indices and Frequency | `O(n)` |
| 2.7 | Linear Search and Replace | `O(n)` |

### 3. Sorting

| # | Algorithm | Average Time |
|---|---|---|
| 3.1 | Bubble Sort | `O(n^2)` |
| 3.2 | Insertion Sort | `O(N^2)` |
| 3.3 | Selection Sort | `O(N^2)` |
| 3.4 | Heap Sort | `O(N log N)` |
| 3.5 | Quick Sort (First Element as Pivot) | `O(n log n)` |
| 3.6 | Quick Sort (Middle Element as Pivot) | `O(n log n)` |
| 3.7 | Adaptive Sort (Counting or Insertion) | `O(n + r) or O(n²)` |

### 4. Linear-Time Sorting

| # | Algorithm | Average Time |
|---|---|---|
| 4.1 | Counting Sort | `O(n+k)` |
| 4.2 | Radix Sort | `O(nk)` |
| 4.3 | Bucket Sort | `O(N + K)` |
| 4.4 | Counting Sort with Negative Numbers | `O(n + k)` |

### 5. Linked Lists

| # | Algorithm | Average Time |
|---|---|---|
| 5.1 | Linked List: Insert at Head and Tail | `O(1)` |
| 5.2 | Linked List: Insert at a Position | `O(n)` |
| 5.3 | Linked List: Delete Head and Tail | `O(n)` |
| 5.4 | Linked List: Free the Whole List (Destructors) | `O(n)` |
| 5.5 | Linked List: Search (All Positions) | `O(n)` |
| 5.6 | Linked List: Recursive Search | `O(n)` |
| 5.7 | Linked List: Count the Nodes | `O(n)` |
| 5.8 | Reverse a Linked List | `O(n)` |
| 5.9 | Linked List: Sort (Swap Values) | `O(n²)` |
| 5.10 | Linked List: Merge Sort | `O(n log n)` |
| 5.11 | Linked List: Remove Duplicates | `O(n²)` |
| 5.12 | Linked List: Remove a Node Counted from the End | `O(n)` |
| 5.13 | Linked List: Zig-Zag Rearrangement | `O(n)` |
| 5.14 | Linked List: Detect a Cycle (Floyd's Algorithm) | `O(n)` |
| 5.15 | Linked List: Remove a Cycle | `O(n)` |
| 5.16 | Linked List: Insert and Delete Queries | `O(n)` |
| 5.17 | Doubly Linked List | `O(n)` |
| 5.18 | Circular Linked List | `O(n)` |
| 5.19 | Browser History (Doubly Linked List) | `O(n)` |

### 6. Stacks

| # | Algorithm | Average Time |
|---|---|---|
| 6.1 | Stack (Array) | `O(1)` |
| 6.2 | Stack (Linked List) | `O(1)` |
| 6.3 | Valid Parentheses | `O(n)` |
| 6.4 | Infix to Postfix | `O(n)` |
| 6.5 | Infix to Postfix and Prefix (Polish Notation) | `O(n)` |
| 6.6 | Evaluate a Postfix Expression | `O(n)` |
| 6.7 | Next Greater Element | `O(n)` |
| 6.8 | Stock Span | `O(n)` |
| 6.9 | Reverse a String with a Stack | `O(n)` |
| 6.10 | Insert at the Bottom of a Stack | `O(n)` |
| 6.11 | Reverse a Stack with Recursion | `O(n²)` |
| 6.12 | Backspace String Compare | `O(n + m)` |
| 6.13 | Tower of Hanoi | `O(2ⁿ)` |
| 6.14 | Check Two Stacks Are the Same | `O(n)` |
| 6.15 | Copy a Stack in Insertion Order | `O(n)` |
| 6.16 | Compare a Stack and a Queue | `O(n)` |
| 6.17 | Reverse a Queue with a Stack | `O(n)` |

### 7. Queues

| # | Algorithm | Average Time |
|---|---|---|
| 7.1 | Queue (Linked List) | `O(1)` |
| 7.2 | Circular Queue (Array) | `O(1)` |
| 7.3 | Deque (Double-Ended Queue) | `O(1)` |
| 7.4 | Queue Using Two Stacks | `O(n)` |
| 7.5 | Stack Using Queues (Costly Pop) | `O(n)` |
| 7.6 | Stack Using Two Queues (Costly Push) | `O(n)` |
| 7.7 | Reverse a Queue | `O(n)` |
| 7.8 | Interleave the Halves of a Queue | `O(n)` |
| 7.9 | First Non-Repeating Character in a Stream | `O(n)` |
| 7.10 | Ackermann Function | `O(A(m,n))` |

### 8. Trees

| # | Algorithm | Average Time |
|---|---|---|
| 8.1 | Build a Binary Tree (Level-Order Input) | `O(n)` |
| 8.2 | Level-Order Traversal (BFS) | `O(n)` |
| 8.3 | Level-Order Traversal, One Level per Line | `O(n)` |
| 8.4 | Count the Nodes (BFS) | `O(n)` |
| 8.5 | Count the Nodes (Recursive) | `O(n)` |
| 8.6 | Height of a Binary Tree | `O(n)` |
| 8.7 | Count the Leaf Nodes | `O(n)` |
| 8.8 | Sum of All Nodes | `O(n)` |
| 8.9 | Print the Leaf Nodes | `O(n)` |
| 8.10 | Print the Nodes at a Level | `O(n)` |
| 8.11 | Outer View of a Binary Tree | `O(n)` |
| 8.12 | Sum of the Non-Leaf Nodes | `O(n)` |
| 8.13 | Search a Binary Tree | `O(n)` |
| 8.14 | Largest and Smallest Value in a Binary Tree | `O(n)` |
| 8.15 | Sum of the Leaf Nodes | `O(n)` |
| 8.16 | BST Search | `O(log n)` |
| 8.17 | BST Insertion | `O(log n)` |
| 8.18 | Sorted Array to Balanced BST | `O(n)` |
| 8.19 | AVL Tree Insertion | `O(log n)` |
| 8.20 | AVL Tree Deletion | `O(log n)` |

### 9. Heaps & Hashing

| # | Algorithm | Average Time |
|---|---|---|
| 9.1 | Max-Heap Insertion | `O(log n)` |
| 9.2 | Min-Heap Insertion | `O(log n)` |
| 9.3 | Max-Heap Deletion (Remove the Root) | `O(log n)` |
| 9.4 | Min-Heap Deletion (Remove the Root) | `O(log n)` |
| 9.5 | Hash Table (Separate Chaining) | `O(1)` |

### 10. Divide & Conquer

| # | Algorithm | Average Time |
|---|---|---|
| 10.1 | Quick Sort | `O(n log n)` |
| 10.2 | Merge Sort | `O(n log n)` |
| 10.3 | Min-Max Finding (D&C) | `O(N)` |
| 10.4 | Median Finding (QuickSelect) | `O(N) avg` |
| 10.5 | Karatsuba Multiplication | `O(N^1.585)` |
| 10.6 | Strassen's Matrix Multiplication | `O(N^2.807)` |
| 10.7 | Quick Hull | `O(N log N) avg` |
| 10.8 | Merge Sort: the Divide Step | `O(n log n)` |
| 10.9 | Merge Sort: the Conquer Step (Merge Two Sorted Arrays) | `O(n + m)` |
| 10.10 | Count Inversions (Merge Sort) | `O(n log n)` |
| 10.11 | 3-Way Merge Sort (Pairwise Merges) | `O(n log n)` |
| 10.12 | 3-Way Merge Sort (One Three-Way Merge) | `O(n log n)` |
| 10.13 | 4-Way Merge Sort (Pairwise Merges) | `O(n log n)` |
| 10.14 | 4-Way Merge Sort (One Four-Way Merge) | `O(n log n)` |
| 10.15 | Matrix Multiplication (Iterative) | `O(n·m·p)` |
| 10.16 | Matrix Multiplication (Divide and Conquer) | `O(n³)` |

### 11. Greedy Algorithms

| # | Algorithm | Average Time |
|---|---|---|
| 11.1 | Kruskal's MST | `O(E log V)` |
| 11.2 | Prim's MST | `O(E log V)` |
| 11.3 | Dijkstra's Shortest Path | `O(E log V)` |
| 11.4 | Fractional Knapsack | `O(N log N)` |
| 11.5 | Huffman Codes | `O(N log N)` |
| 11.6 | Activity Selection | `O(N log N)` |
| 11.7 | Job Sequencing with Deadlines | `O(N^2)` |
| 11.8 | Optimal Merge Pattern | `O(n log n)` |

### 12. Dynamic Programming

| # | Algorithm | Average Time |
|---|---|---|
| 12.1 | Longest Common Subsequence | `O(m*n)` |
| 12.2 | 0-1 Knapsack | `O(n*W)` |
| 12.3 | Bellman-Ford | `O(VE)` |
| 12.4 | Floyd-Warshall | `O(V^3)` |
| 12.5 | Coin Change | `O(amount * coins)` |
| 12.6 | Edit Distance | `O(N * M)` |
| 12.7 | Longest Increasing Subsequence | `O(N^2)` |
| 12.8 | Subset Sum | `O(N * sum)` |
| 12.9 | Unbounded Knapsack | `O(W * N)` |
| 12.10 | Max Sum Without Adjacent (House Robber) | `O(N)` |
| 12.11 | Matrix Chain Multiplication (MCM) | `O(N^3)` |
| 12.12 | Fibonacci (Bottom-Up Table) | `O(n)` |
| 12.13 | Fibonacci (Top-Down Memoization) | `O(n)` |
| 12.14 | Climbing Stairs | `O(n)` |
| 12.15 | Frog 1 (Jump 1 or 2) | `O(n)` |
| 12.16 | Frog 2 (Jump Up to K) | `O(n·k)` |
| 12.17 | Vacation (No Activity Twice in a Row) | `O(n)` |
| 12.18 | Grid 1 (Paths Around Walls) | `O(h·w)` |
| 12.19 | 0/1 Knapsack (Plain Recursion) | `O(2ⁿ)` |
| 12.20 | 0/1 Knapsack (Top-Down Memoization) | `O(n·W)` |
| 12.21 | Knapsack 2 (DP over Value) | `O(n·V)` |
| 12.22 | Count Subsets with a Given Sum | `O(n·S)` |
| 12.23 | Equal Sum Partition | `O(n·S)` |
| 12.24 | Subset Sum (Top-Down Memoization) | `O(n·S)` |
| 12.25 | Coins (Probability of More Heads) | `O(n²)` |
| 12.26 | Sushi (Expected Operations) | `O(n³)` |
| 12.27 | Longest Path in a DAG | `O(V + E)` |
| 12.28 | Shortest Common Supersequence | `O(m·n)` |
| 12.29 | Make It (Reach N by +3 or ×2) | `O(n)` |
| 12.30 | Grid Coins (Coin Counts on Monotone Paths) | `O(n²)` |
| 12.31 | All Longest Common Subsequences | `O(m·n + output)` |
| 12.32 | All Longest Increasing Subsequences (DNA) | `O(n² + output)` |

### 13. Backtracking

| # | Algorithm | Average Time |
|---|---|---|
| 13.1 | N-Queens | `O(N!)` |
| 13.2 | Sudoku Solver | `O(9^(n*n))` |
| 13.3 | M-Coloring Problem | `O(M^V)` |
| 13.4 | Rat in a Maze | `O(2^(N^2))` |
| 13.5 | Hamiltonian Cycle | `O(N!)` |
| 13.6 | Backtracking on an Array (Set, Recurse, Undo) | `O(n)` |
| 13.7 | Validate a Knight's Tour | `O(8ⁿ²)` |
| 13.8 | Graph Coloring: Fewest Colors (Branch and Bound) | `O(V^V)` |

### 14. Branch and Bound

| # | Algorithm | Average Time |
|---|---|---|
| 14.1 | 0-1 Knapsack (Branch & Bound) | `O(2^N)` |

### 15. Graphs

| # | Algorithm | Average Time |
|---|---|---|
| 15.1 | Breadth-First Search (BFS) | `O(V+E)` |
| 15.2 | Depth-First Search (DFS) | `O(V+E)` |
| 15.3 | Pre-Order Traversal | `O(V+E)` |
| 15.4 | In-Order Traversal | `O(V+E)` |
| 15.5 | Post-Order Traversal | `O(V+E)` |
| 15.6 | Topological Sort | `O(V+E)` |
| 15.7 | Strongly Connected Components | `O(V+E)` |
| 15.8 | Graph as an Adjacency Matrix | `O(V² + E)` |
| 15.9 | Graph as an Adjacency List | `O(V + E)` |
| 15.10 | Graph as an Edge List | `O(E)` |
| 15.11 | Count Connected Components | `O(V + E)` |
| 15.12 | Are Two Nodes Connected? (BFS) | `O(V + E)` |
| 15.13 | Shortest Distance in an Unweighted Graph (BFS) | `O(V + E)` |
| 15.14 | Print a Shortest Path (BFS Parents) | `O(V + E)` |
| 15.15 | Detect a Cycle in a Directed Graph (DFS) | `O(V + E)` |
| 15.16 | Detect a Cycle in an Undirected Graph (BFS) | `O(V + E)` |
| 15.17 | Detect a Cycle in an Undirected Graph (DFS) | `O(V + E)` |
| 15.18 | Detect a Negative Cycle (Floyd-Warshall) | `O(V³)` |
| 15.19 | Detect a Negative Cycle (Bellman-Ford) | `O(V·E)` |
| 15.20 | Dijkstra's Algorithm (Priority Queue) | `O((V + E) log V)` |
| 15.21 | Detect a Cycle with Union-Find | `O(E α(V))` |
| 15.22 | BFS on a 2D Grid | `O(n·m)` |
| 15.23 | DFS on a 2D Grid | `O(n·m)` |
| 15.24 | Shortest Distance on a Grid with Walls (BFS) | `O(n·m)` |
| 15.25 | Knight Moves (BFS on a Board) | `O(n·m)` |
| 15.26 | Escape a Maze (BFS Path) | `O(n·m)` |
| 15.27 | Can You Go from Room A to Room B? (BFS) | `O(n·m)` |
| 15.28 | Are Two Cells in the Same Component? (DFS) | `O(n·m)` |
| 15.29 | Room Sizes (Connected Floor Areas) | `O(n·m)` |
| 15.30 | Count Apartments (Connected Components) | `O(n·m)` |
| 15.31 | Smallest Component Area | `O(n·m)` |

### 16. Maximum Flow

| # | Algorithm | Average Time |
|---|---|---|
| 16.1 | Ford-Fulkerson (Max Flow) | `O(E * max_flow)` |
| 16.2 | Edmonds-Karp (Max Flow) | `O(V * E^2)` |
| 16.3 | Minimum Cut Problem | `O(V * E^2)` |

### 17. String Matching

| # | Algorithm | Average Time |
|---|---|---|
| 17.1 | Naive String Matching | `O(N * M)` |
| 17.2 | KMP String Matching | `O(N + M)` |
| 17.3 | Rabin-Karp String Matching | `O(N + M)` |

### 18. Advanced Data Structures

| # | Algorithm | Average Time |
|---|---|---|
| 18.1 | Disjoint Set (Union-Find) | `O(α(N))` |
| 18.2 | Fenwick Tree (Binary Indexed Tree) | `O(log N)` |
| 18.3 | Segment Tree | `O(log N)` |
| 18.4 | Trie (Prefix Tree) | `O(L)` |

### 19. Computational Geometry

| # | Algorithm | Average Time |
|---|---|---|
| 19.1 | Graham Scan (Convex Hull) | `O(N log N)` |
| 19.2 | Jarvis March (Convex Hull) | `O(N * H)` |
| 19.3 | Line Intersection | `O(1)` |
| 19.4 | Point in Polygon | `O(N)` |

### 20. NP-Hard Algorithms

| # | Algorithm | Average Time |
|---|---|---|
| 20.1 | Vertex Cover (Approx) | `O(V + E)` |
| 20.2 | Traveling Salesman Problem (DP) | `O(N^2 * 2^N)` |
| 20.3 | Maximum Clique (Branch & Bound) | `O(3^(V/3))` |
| 20.4 | Maximum Independent Set | `O(2^V)` |

---

## ⚔️ Comparisons to Try

| Comparison Group | Algorithms Compared | Key Trade-Off Analyzed |
|---|---|---|
| **MST Algorithms** | Kruskal's vs. Prim's | Edge-centric (sparse graphs) vs. Node-centric (dense graphs) |
| **Shortest Path** | Dijkstra vs. Bellman-Ford vs. Floyd-Warshall | Non-negative edges vs. Negative edges vs. All-pairs DP |
| **Knapsack Variants** | Fractional (Greedy) vs. 0-1 (DP) | Item divisibility ($O(N \log N)$) vs. Discrete choices ($O(N \cdot W)$) |
| **Linear-Time Sorts** | Radix vs. Bucket vs. Counting | Digit-by-digit vs. Uniform range buckets vs. Key frequency counting |
| **Matrix Multiplication** | Iterative ($O(N^3)$) vs. Strassen ($O(N^{2.807})$) | Eight vs. seven recursive sub-products |
| **Graph Traversal** | BFS vs. DFS | Shortest path unweighted vs. Deep path exploration |

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|:---:|---|
| `Space` | Play / Pause |
| `→` / `←` | Next / previous step |
| `Home` / `End` | First / last step |
| `C` | **Code** panel |
| `V` | **Variables** and call stack |
| `E` | **Notes** and measured growth |
| `Q` | **Quiz** |
| `/` | Search algorithms |
| `B` | Show or hide the algorithm list |
| `?` | Keyboard shortcuts |

---

## 🏗️ Architecture & Technology Stack

```
AlgoBench/
├── frontend/             # React 19 + Vite + Tailwind CSS Frontend
│   ├── src/
│   │   ├── components/   # TopBar, Sidebar, Transport, CodeView, VariableTracker, Notes, Quiz, dialogs
│   │   ├── player/       # Trace player and visualizers
│   │   └── App.tsx       # Main application layout & state orchestrator
├── backend/              # FastAPI + Python 3.11 Backend
│   ├── app/
│   │   ├── registry/     # 211 algorithm definitions (Python, C++, Pseudocode, Metadata)
│   │   ├── tracer/       # Custom Python sys.settrace execution tracer
│   │   └── main.py       # FastAPI REST endpoints
└── vercel.json           # Deployment: /api to the backend, everything else to the frontend
```

### Stack Components
- **Frontend**: React 19, Vite, Tailwind CSS, Framer Motion, Monaco Editor, Lucide Icons, Recharts.
- **Backend Engine**: Python 3.11+, FastAPI, Uvicorn, `sys.settrace` execution engine.

---

## 🚀 Getting Started

### Prerequisites
- **Node.js** (v20.19+ or v22.12+, required by Vite 8)
- **Python** (v3.11+ recommended)

---

### Quick Start (Local Development)

#### 1. Start Backend API Server
```bash
cd backend
python -m venv venv

# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
The FastAPI backend server will run at `http://127.0.0.1:8000`.

#### 2. Start Frontend Dev Server
Open a new terminal window:
```bash
cd frontend
npm install
npm run dev
```
The landing page opens at `http://localhost:5173/` and the visualizer at `http://localhost:5173/app/`.

---

### 🚢 Deployment
`vercel.json` deploys both parts: `/api/*` goes to the backend, everything else to the frontend.

---

## 🧪 Testing & Quality Assurance

### Run Backend Unit Tests
```bash
cd backend
.\venv\Scripts\python -m pytest
```

### Run Frontend Production Build Check
```bash
cd frontend
npm run build
```

---

## 📜 License

This project is open source and available under the **MIT License**.
