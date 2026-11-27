# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Two audiences, weighted equally (confirmed 2026-11-26):

- **Students** in an Algorithm Analysis & Design course (CSE 2201) studying alone on a laptop, often in the evening, stepping through an algorithm to understand why each line runs, then checking themselves with the quiz.
- **Instructors** projecting the visualizer in a lecture hall or lab, scrubbing through steps while explaining. The screen must read from the back of a room on a washed-out projector.

## Product Purpose

AlgoBench runs real algorithm code through a Python `sys.settrace` tracer and plays the recorded execution back step by step: the data structure, the active source line (C++, Python or pseudocode), the variables that changed, and the running comparison and swap counts all move together on one timeline. Success is a student who can predict the next step before pressing →.

## Positioning

The steps are not hand-authored animations. Every frame comes from executing the algorithm's actual code on the actual input, including custom input the user types, so the visual, the highlighted line and the variable values cannot disagree.

## Operating Context

- Keyboard-driven playback: Space play/pause, ← → step, letter keys switch panels.
- Used beside lecture slides and course notes; the cheat sheet exports to Markdown for revision.
- Deployed on Vercel: Vite frontend, FastAPI backend under `/api`. The frontend falls back to a bundled catalog when the backend is unreachable.

## Capabilities and Constraints

- 211 algorithms across 20 categories (Arrays, Searching, Sorting, Linear-Time Sorting, Linked Lists, Stacks, Queues, Trees, Heaps & Hashing, Divide & Conquer, Greedy, Dynamic Programming, Backtracking, Branch and Bound, Graphs, Maximum Flow, String Matching, Advanced Data Structures, Computational Geometry, NP-Hard), served by `GET /api/algorithms`. 146 of them port the programs of the Data Structures and Algorithms repository (github.com/mihrub/Data-Structures-and-Algorithms), each tested against its compiled C++.
- Renderers: 1D arrays, 2D DP matrices, graphs, grids and mazes, linked lists, binary trees (BST and AVL), stacks, queues and deques, hash tables, point sets (convex hull), heap trees, segment and Fenwick trees, disjoint sets, Strassen and Karatsuba workspaces.
- Kept features: Visualize mode, Compare mode (two algorithms on the same timeline), custom input, a step caption over the stage (what the step did, plus running comparisons and writes; it replaced the separate execution ledger), variables and call stack with the run's input, notes with the empirical vs. theoretical complexity chart, quiz, cheat sheet export, keyboard shortcuts.
- Removed before launch: the Gemini AI tutor (its endpoints spent the server's API key for any caller). No API keys are used anywhere.
- Stack: React 19, Vite, Tailwind CSS v4, Framer Motion, Monaco, Recharts, Lucide.

## Brand Commitments

- Credit the source: the C++ comes from github.com/mihrub/Data-Structures-and-Algorithms, said in the README, on the landing page (FAQ and footer) and in every algorithm's Notes panel, with the repository file linked.

- Public copy (the landing page, titles, share text) describes what the tool does and never addresses students, courses or classrooms; the audience above is for product decisions, not for the page.

- Name: **AlgoBench**. No logo asset exists.

## Evidence on Hand

- The live product itself and its 211 traced algorithms are the only evidence. There are no testimonials, user counts, institutions or press; never invent them.

## Product Principles

1. The trace is the truth: the visual, the code line and the variables always show the same step.
2. Legible at projector distance and at a laptop at midnight; both are first-class.
3. The keyboard is the primary controller; every action has a visible, reachable control too.
4. Explain by showing state, not by decorating it.

## Accessibility & Inclusion

- Must hold contrast on low-quality projectors; color is never the only carrier of a state (pointer labels and shapes back it up).
- Full keyboard operation and visible focus; respects `prefers-reduced-motion`.
