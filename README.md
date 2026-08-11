# AlgoBench — Interactive Algorithm Visualizer & Comparison Engine

> **Visualize, step through, analyze, and compare algorithms interactively.** Built to cover a complete CSE 2201 (Algorithm Analysis & Design) syllabus with real-time data structure animations, active code tracing, live variable ledgers, empirical complexity plotting, dynamic trace quizzes, and Gemini AI tutoring.

---

## 🌟 Key Features

### 1. 🎨 Multi-Data-Structure Animated Visualization
- **Dynamic Renderers**: Dedicated visualizers for 1D arrays, 2D DP matrices, graph node/edge networks, point-cloud geometry (Convex Hull), binary heap trees, and state-space decision trees.
- **State-Color Encoding**: Color-coded element states for **Comparison** (Signal Amber), **Mutation/Swap** (Signal Coral), and **Resolution** (Signal Teal).

### 2. ⚡ Real-Time Code Tracing & Line Highlighting
- **Multi-Language Support**: View algorithms in **Python**, **C++**, and **Pseudocode** side by side with active line highlighting synced directly to execution steps.
- **Monaco Editor Integration**: Embedded VS Code-grade code editor for crisp syntax highlighting and clear line tracking.

### 3. 🔍 Variable & Call-Stack Inspector
- **Live Local Variables**: Tracks every local variable at every line of execution, with real-time change diffs (`changed` / `isNew`).
- **Recursion Call-Stack Tree**: Visualizes stack frames pushed and popped during recursive executions (e.g., Quick Sort, Merge Sort, N-Queens, Divide & Conquer), scrubbable independently of main state.

### 4. 🧠 Key Ideas & Gemini AI Tutor
- **Core Intuition Callouts**: Quick high-level explanations and step-by-step execution plans for every topic.
- **Gemini-Powered AI Notes**: Generate rich interactive CS notes, key takeaways, complexity breakdowns, and common implementation gotchas via Gemini 3.0 Flash.
- **Context-Aware AI Q&A Chat**: Ask questions directly to the AI Tutor about whichever algorithm you are currently exploring.

### 5. ⚔️ Side-by-Side Dual Comparison Mode
- Pick two algorithms that solve the same class of problem (e.g. **Kruskal's vs. Prim's** or **Dijkstra vs. Bellman-Ford**).
- Run them simultaneously on **identical input data** with live operation counters (comparisons, swaps, total steps, time & space complexities).

### 6. 📊 Empirical vs. Theoretical Complexity Plotting
- Measure real execution operation counts (comparisons + swaps) across increasing input sizes ($N = 10, 20, 50, 100$).
- Plot empirical runtime data against theoretical Big-O curves for **Exponential** ($O(2^N)$), **Factorial** ($O(N!)$), **Cubic** ($O(N^3)$), **Quadratic** ($O(N^2)$), **Linearithmic** ($O(N \log N)$), **Logarithmic** ($O(\log N)$), and **Linear** ($O(N)$) complexities.

### 7. ❓ Dynamic Trace & Concept Quizzes
- Auto-generated trace questions, time/space complexity tests, and conceptual comprehension questions for all 65 algorithms.
- Instant feedback and auto-grading with Fisher-Yates shuffled choices.

### 8. 📋 Cheat Sheet & Markdown Export
- Export single algorithms or the entire syllabus catalog into a clean, markdown cheat sheet with one-click copy or file download (`AlgoBench_Cheat_Sheet.md`).

### 9. 🛠️ Custom Input Support
- Input your own custom arrays, graph structures, target values, capacities, or matrix dimensions to test edge cases on the sandbox execution engine.

---

## 📚 Syllabus & Algorithm Catalog (65 Algorithms)

AlgoBench covers 65 topics across 10 computer science algorithm categories:

### 1. Complexity Analysis
- Substitution Method
- Iteration Method
- Master Method
- Amortized Analysis

### 2. Linear-Time & Comparison Sorting
- Radix Sort
- Bucket Sort
- Counting Sort
- Quick Sort
- Merge Sort
- Heap Sort
- Insertion Sort
- Selection Sort
- Bubble Sort

### 3. Divide & Conquer
- Min-Max Finding
- Median Finding (Selection)
- Karatsuba Multiplication
- Strassen's Matrix Multiplication
- QuickHull (Convex Hull)

### 4. Greedy Algorithms
- Job Sequencing with Deadlines
- Huffman Coding
- Fractional Knapsack
- Kruskal's Minimum Spanning Tree
- Prim's Minimum Spanning Tree
- Dijkstra's Shortest Path
- Activity Selection

### 5. Dynamic Programming
- Longest Common Subsequence (LCS)
- 0-1 Knapsack Problem
- Unbounded Knapsack
- Maximum Sum Without Adjacent Elements
- Matrix Chain Multiplication
- Bellman-Ford Shortest Path
- Floyd-Warshall All-Pairs Shortest Path
- Travelling Salesperson Problem (TSP Bitmask DP)
- Coin Change Problem
- Edit Distance (Levenshtein)
- Longest Increasing Subsequence (LIS)
- Subset Sum Problem

### 6. Backtracking
- N-Queens Problem
- Graph M-Coloring
- Rat in a Maze
- Sudoku Solver
- Hamiltonian Cycle Problem

### 7. Branch and Bound
- LC Branch and Bound (Knapsack)
- FIFO Branch and Bound (Knapsack)

### 8. Flow Networks & Graph Algorithms
- Ford-Fulkerson (Max Flow / Min Cut)
- Edmonds-Karp Max Flow
- Minimum Cut Problem
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Topological Sort (Kahn's / DFS)
- Strongly Connected Components (Kosaraju / Tarjan)
- Disjoint Set Union (DSU with Path Compression)

### 9. Computational Geometry & String Matching
- Graham Scan (Convex Hull)
- Jarvis March (Gift Wrapping)
- Line Segment Intersection
- Point in Polygon
- Naive String Matching
- Knuth-Morris-Pratt (KMP) String Matching
- Rabin-Karp String Matching
- Trie Data Structure
- Fenwick Tree (Binary Indexed Tree)
- Segment Tree

### 10. NP-Completeness & Approximation Algorithms
- Vertex Cover (2-Approximation)
- Clique Problem
- Independent Set Problem
- TSP Approximation

---

## ⚔️ Built-In Comparison Sets

| Comparison Group | Algorithms Compared | Key Trade-Off Analyzed |
|---|---|---|
| **MST Algorithms** | Kruskal's vs. Prim's | Edge-centric (sparse graphs) vs. Node-centric (dense graphs) |
| **Shortest Path** | Dijkstra vs. Bellman-Ford vs. Floyd-Warshall | Non-negative edges vs. Negative edges vs. All-pairs DP |
| **Knapsack Variants** | Fractional (Greedy) vs. 0-1 (DP) | Item divisibility ($O(N \log N)$) vs. Discrete choices ($O(N \cdot W)$) |
| **Branch & Bound** | LC (Least Cost) vs. FIFO | Priority queue bounding vs. Queue breadth exploration |
| **Linear-Time Sorts** | Radix vs. Bucket vs. Counting | Digit-by-digit vs. Uniform range buckets vs. Key frequency counting |
| **Multiplication** | Naive ($O(N^3)$) vs. Karatsuba ($O(N^{1.585})$) vs. Strassen ($O(N^{2.807})$) | Divide-and-conquer subproblem reduction trade-offs |
| **Graph Traversal** | BFS vs. DFS | Shortest path unweighted vs. Deep path exploration |

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|:---:|---|
| `Space` | Play / Pause visualization execution |
| `→` | Step Forward (Next step) |
| `←` | Step Backward (Previous step) |
| `C` | Switch to **Code** tab |
| `E` | Switch to **Key Ideas** tab |
| `V` | Switch to **Variables** tab |
| `O` | Switch to **Complexity** tab |
| `Q` | Switch to **Quiz** tab |

---

## 🏗️ Architecture & Technology Stack

```
AlgoBench/
├── frontend/             # React 18 + Vite + Tailwind CSS Frontend
│   ├── src/
│   │   ├── components/   # Visualizers, VariableTracker, ComplexityChart, AITutor, Quiz
│   │   ├── player/       # Trace player controller
│   │   └── App.tsx       # Main application layout & state orchestrator
├── backend/              # FastAPI + Python 3.11 Backend
│   ├── app/
│   │   ├── registry/     # 65 Algorithm definitions (Python, C++, Pseudocode, Metadata)
│   │   ├── tracer/       # Custom Python AST sys.settrace execution tracer
│   │   ├── ai/           # Gemini API Client for AI Notes & Tutoring
│   │   └── main.py       # FastAPI REST endpoints
└── docker-compose.yml    # Sandboxed container deployment
```

### Stack Components
- **Frontend**: React 18, Vite, Tailwind CSS, Framer Motion, Monaco Editor, Lucide Icons, Recharts.
- **Backend Engine**: Python 3.11+, FastAPI, Uvicorn, `sys.settrace` execution engine.
- **AI Tutoring**: Google Gemini API (`google.genai` SDK).

---

## 🚀 Getting Started

### Prerequisites
- **Node.js** (v18+ recommended)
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
The FastAPI backend server will run at `http://localhost:8000`.

#### 2. Start Frontend Dev Server
Open a new terminal window:
```bash
cd frontend
npm install
npm run dev
```
The frontend application will open at `http://localhost:5173`.

---

### 🔑 (Optional) Gemini AI Key Setup
To enable live AI-powered custom notes and interactive Q&A tutoring:
1. Obtain a free API key from [Google AI Studio](https://aistudio.google.com/).
2. Create a `.env` file inside the `backend/` directory:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
   *(Alternatively, click the **Settings** icon inside the AI Tutor panel in the app to enter your key locally).*

---

### 🐳 Docker Deployment
To run the entire app sandboxed via Docker:
```bash
docker-compose up --build
```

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
