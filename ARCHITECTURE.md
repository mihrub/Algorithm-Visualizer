# AlgoBench — System Architecture & Agent Technical Guide

> **Technical Architecture Guide for AI Agents & Developers.** This document outlines the inner mechanics of AlgoBench, how the frontend and backend interact, state data contracts, visualizer renderers, execution tracing, and step-by-step instructions for extending the codebase.

---

## 🏗️ High-Level System Architecture

```
                                 ┌──────────────────────────────────────────────┐
                                 │              React Frontend                  │
                                 │           (Vite + Tailwind CSS)              │
                                 └──────────────────────┬───────────────────────┘
                                                        │
                                    REST API HTTP Requests (fetch / axios)
                                                        │
                                                        ▼
                                 ┌──────────────────────────────────────────────┐
                                 │             FastAPI Backend                  │
                                 │           (Python 3.11+ Uvicorn)             │
                                 └──────────────────────┬───────────────────────┘
                                                        │
                                                        ▼
                     ┌──────────────────────────────────┴──────────────────────────────────┐
                     │                                                                     │
                     ▼                                                                     ▼
     ┌──────────────────────────────┐                                      ┌──────────────────────────────┐
     │    Tracer Execution Engine   │                                      │     Gemini AI Client         │
     │      (sys.settrace AST)      │                                      │      (google.genai SDK)      │
     └───────────────┬──────────────┘                                      └──────────────┬───────────────┘
                     │                                                                    │
                     ▼                                                                    ▼
     ┌──────────────────────────────┐                                      ┌──────────────────────────────┐
     │ 65 Algorithm Registry        │                                      │ AI Key Ideas & Notes         │
     │ (Python, C++, Pseudocode)    │                                      │ Contextual Chat Responses    │
     └──────────────────────────────┘                                      └──────────────────────────────┘
```

---

## 🔄 Core Data Flow

1. **Algorithm Selection**: User selects an algorithm from `Sidebar.tsx`. Frontend requests algorithm metadata via `GET /api/algorithms`.
2. **Execution Tracing**: When an algorithm loads, Frontend calls `POST /api/trace` with `{ algorithm_id, input_data }`.
3. **AST Trace Engine**: FastAPI passes the Python algorithm code to `Tracer` (`backend/app/tracer/engine.py`). Using Python's `sys.settrace`, the engine executes the code in a sandboxed frame, capturing line numbers, local variables (`f_locals`), call stack frames, comparison counts, swap counts, and human-readable step descriptions.
4. **Playback & Rendering**: Backend returns a structured JSON payload containing `steps`. Frontend's `TracePlayer` controls step index playback (`step_index`), rendering active state on the dynamic visualization canvas, active line in Monaco Editor (`App.tsx`), live variables in `VariableTracker.tsx`, and current call stack in `CallStackLedger.tsx`.
5. **Empirical Plotting**: Frontend calls `GET /api/complexity/{algorithm_id}`. Backend executes the algorithm across input sizes ($N = 10, 20, 50, 100$), computes operation counts, and calculates theoretical curves.

---

## 📋 Data Contracts & Schemas

### 1. Algorithm Metadata Schema (`backend/app/registry/algorithms.py`)
```typescript
interface AlgorithmDef {
  id: string;               // e.g. "dijkstra", "quick-sort"
  name: string;             // e.g. "Dijkstra's Shortest Path"
  category: string;         // e.g. "Greedy Algorithms"
  time_complexity: string | { best: string; avg: string; worst: string };
  space_complexity: string; // e.g. "O(V + E)" or "O(1)"
  code: string;             // Python code string executed by Tracer
  cpp_code: string;         // C++ implementation for code tab
  pseudocode: string;       // Academic pseudocode string
  algorithm_desc: string[]; // List of step-by-step intuition sentences
}
```

### 2. Execution Step Schema (`backend/app/tracer/engine.py`)
```typescript
interface TraceStep {
  step_index: number;
  data_type: '1d_array' | '2d_matrix' | 'graph' | 'points' | 'heap_tree' | 'object';
  array_state: any;         // Renderable state (Array, 2D Array, Graph Dict, Point Dict)
  pointers: Record<string, any>; // Active indices (e.g. { i: 2, j: 5, low: 0, high: 9 })
  comparisons: number;     // Cumulative comparison operations count
  swaps: number;           // Cumulative swap/mutation operations count
  description: string;     // Human-readable step explanation
  line_no: number;         // Active Python code line number (1-indexed)
  call_stack: CallFrame[]; // Recursion stack frames
}

interface CallFrame {
  func_name: string;
  depth: number;
  locals: Record<string, any>; // Filtered local variables at this frame
}
```

---

## 🎨 Visualization Renderer Mapping

The visualization canvas dynamically picks a renderer based on `step.data_type`:

| Data Type | Primary Visualizer Component | Used For |
|---|---|---|
| `1d_array` | Array bar / cell renderer | Sorting, Selection, Min-Max, Linear DP |
| `2d_matrix` | 2D Cell Grid Matrix | DP Tables (LCS, Knapsack, Edit Distance, Grid pathing) |
| `graph` | Node-Edge Graph Renderer | Dijkstra, Kruskal, Prim, Bellman-Ford, BFS/DFS |
| `points` | 2D Cartesian Coordinate Plane | QuickHull, Graham Scan, Jarvis March, Geometry |
| `heap_tree` | Binary Tree Node Hierarchy | Heap Sort, Priority Queue |

---

## 🧩 Key API Endpoints (`backend/app/main.py`)

- `GET /api/algorithms`: Returns listing of all 65 registered algorithms with metadata.
- `POST /api/trace`: Traces algorithm code execution against `input_data` and returns step trajectory JSON.
- `GET /api/complexity/{algorithm_id}`: Runs empirical input scaling benchmark and computes Big-O theoretical curves.
- `POST /api/tutor/chat`: Context-aware Gemini AI tutoring chat endpoint.
- `GET /api/tutor/notes/{algorithm_id}`: Generates AI Key Ideas cheat sheet notes.

---

## ➕ How to Add a New Algorithm

To add a new algorithm to AlgoBench:

1. Open [`backend/app/registry/algorithms.py`](file:///d:/Algorithm%20Visualizer/backend/app/registry/algorithms.py).
2. Append a new dictionary to the `ALGORITHMS` list with:
   - `id`, `name`, `category`, `time_complexity`, `space_complexity`
   - `code` (Python function named `execute(arr)` or `execute(params)`)
   - `cpp_code`, `pseudocode`, `algorithm_desc`
3. If the algorithm requires custom input payload structure, add a sample input mapping in [`backend/tests/test_algorithms.py`](file:///d:/Algorithm%20Visualizer/backend/tests/test_algorithms.py) (`get_sample_input`).
4. Run tests: `cd backend && .\venv\Scripts\python -m pytest`.
