// Default input for every traced algorithm. Single source for the first
// trace, the offline fallback state and the custom-input dialog template.
export const DEFAULT_INPUTS: Record<string, any> = {
  // Sorting
  'bubble-sort': [5, 2, 9, 1, 5, 6, 8, 3],
  'quick-sort': [5, 2, 9, 1, 5, 6, 8, 3],
  'merge-sort': [5, 2, 9, 1, 5, 6, 8, 3],
  'insertion-sort': [5, 2, 9, 1, 5, 6, 8, 3],
  'selection-sort': [5, 2, 9, 1, 5, 6, 8, 3],
  'heap-sort': [5, 2, 8, 1, 9, 4, 7, 3],
  'counting-sort': [1, 4, 1, 2, 7, 5, 2],
  'radix-sort': [170, 45, 75, 90, 802, 24, 2, 66],
  'bucket-sort': [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51],

  // Searching
  'linear-search': { arr: [10, 20, 30, 40, 50], target: 30 },
  'binary-search': { arr: [10, 20, 30, 40, 50], target: 30 },

  // Dynamic Programming
  'lcs': { s1: "ABCDGH", s2: "AEDFHR" },
  '0-1-knapsack': { W: 8, wt: [2, 3, 4, 5], val: [3, 4, 5, 8] },
  'fractional-knapsack': { W: 8, wt: [2, 3, 4, 5], val: [3, 4, 5, 8] },
  'unbounded-knapsack': { W: 8, wt: [1, 3, 4, 5], val: [10, 40, 50, 70] },
  'coin-change': { coins: [1, 2, 5], amount: 11 },
  'edit-distance': { word1: "horse", word2: "ros" },
  'longest-increasing-subsequence': { arr: [10, 9, 2, 5, 3, 7, 101, 18] },
  'max-sum-non-adjacent': { arr: [5, 5, 10, 100, 10, 5] },
  'matrix-chain-multiplication': { p: [10, 20, 30, 40, 30] },
  'subset-sum': { arr: [3, 34, 4, 12, 5, 2], target_sum: 9 },

  // Graphs
  'bfs': { graph: { "A": {"B": 1, "C": 1}, "B": {"D": 1, "E": 1}, "C": {"F": 1}, "D": {}, "E": {"F": 1}, "F": {} }, start: "A" },
  'dfs': { graph: { "A": {"B": 1, "C": 1}, "B": {"D": 1, "E": 1}, "C": {"F": 1}, "D": {}, "E": {"F": 1}, "F": {} }, start: "A" },
  'dijkstra': {
    graph: { "A": {"B": 4, "C": 2}, "B": {"C": 5, "D": 10}, "C": {"E": 3}, "D": {"F": 11}, "E": {"D": 4}, "F": {} },
    start: "A"
  },
  'bellman-ford': { graph: { "A": {"B": -1, "C": 4}, "B": {"C": 3, "D": 2, "E": 2}, "C": {}, "D": {"B": 1, "C": 5}, "E": {"D": -3} }, start: "A" },
  'floyd-warshall': { graph: { "0": {"1": 3, "2": 8, "3": -4}, "1": {"3": 1, "4": 7}, "2": {"1": 4}, "3": {"0": 2, "2": -5}, "4": {"3": 6} } },
  'kruskal': {
    nodes: ["A", "B", "C", "D"],
    edges: [
      { u: "A", v: "B", w: 10 },
      { u: "A", v: "C", w: 6 },
      { u: "A", v: "D", w: 5 },
      { u: "B", v: "D", w: 15 },
      { u: "C", v: "D", w: 4 }
    ]
  },
  'prim': {
    graph: {
      "A": {"B": 10, "C": 6, "D": 5},
      "B": {"A": 10, "D": 15},
      "C": {"A": 6, "D": 4},
      "D": {"A": 5, "B": 15, "C": 4}
    },
    start: "A"
  },
  'topological-sort': { graph: { "5": {"2": 1, "0": 1}, "4": {"0": 1, "1": 1}, "2": {"3": 1}, "3": {"1": 1}, "1": {}, "0": {} } },
  'strongly-connected-components': { graph: { "0": {"2": 1, "3": 1}, "1": {"0": 1}, "2": {"1": 1}, "3": {"4": 1}, "4": {} } },
  'graph-coloring': { graph: { "0": {"1": 1, "2": 1, "3": 1}, "1": {"0": 1, "2": 1}, "2": {"0": 1, "1": 1, "3": 1}, "3": {"0": 1, "2": 1} }, m: 3 },
  'hamiltonian-cycle': { graph: { "0": {"1": 1, "3": 1}, "1": {"0": 1, "2": 1, "3": 1}, "2": {"1": 1, "3": 1}, "3": {"0": 1, "1": 1, "2": 1} } },
  'minimum-cut': { graph: { "0": {"1": 16, "2": 13}, "1": {"2": 10, "3": 12}, "2": {"1": 4, "4": 14}, "3": {"2": 9, "5": 20}, "4": {"3": 7, "5": 4}, "5": {} }, source: "0", sink: "5" },
  'pre-order-traversal': { graph: { "0": {"1": 1, "2": 1}, "1": {"3": 1, "4": 1}, "2": {"5": 1, "6": 1}, "3": {}, "4": {}, "5": {}, "6": {} }, start: "0" },
  'in-order-traversal': { graph: { "0": {"1": 1, "2": 1}, "1": {"3": 1, "4": 1}, "2": {"5": 1, "6": 1}, "3": {}, "4": {}, "5": {}, "6": {} }, start: "0" },
  'post-order-traversal': { graph: { "0": {"1": 1, "2": 1}, "1": {"3": 1, "4": 1}, "2": {"5": 1, "6": 1}, "3": {}, "4": {}, "5": {}, "6": {} }, start: "0" },

  // Maximum Flow
  'ford-fulkerson': { graph: { "0": {"1": 16, "2": 13}, "1": {"2": 10, "3": 12}, "2": {"1": 4, "4": 14}, "3": {"2": 9, "5": 20}, "4": {"3": 7, "5": 4}, "5": {} }, source: "0", sink: "5" },
  'edmonds-karp': { graph: { "0": {"1": 16, "2": 13}, "1": {"2": 10, "3": 12}, "2": {"1": 4, "4": 14}, "3": {"2": 9, "5": 20}, "4": {"3": 7, "5": 4}, "5": {} }, source: "0", sink: "5" },

  // Greedy
  'activity-selection': { start: [1, 3, 0, 5, 8, 5], finish: [2, 4, 6, 7, 9, 9] },
  'huffman': { chars: ["a", "b", "c", "d", "e", "f"], freqs: [5, 9, 12, 13, 16, 45] },
  'job-sequencing': { jobs: [["a", 2, 100], ["b", 1, 19], ["c", 2, 27], ["d", 1, 25], ["e", 3, 15]] },

  // Backtracking
  'n-queens': { board: [[0,0,0,0], [0,0,0,0], [0,0,0,0], [0,0,0,0]], n: 4 },
  'sudoku': { grid: [[5,3,4,6,7,8,9,1,0],[6,7,2,0,9,5,0,4,8],[1,9,8,3,4,0,5,6,7],[8,5,9,0,6,0,4,2,3],[0,2,6,8,5,3,7,0,1],[7,1,3,9,0,0,8,0,0],[9,6,0,0,3,7,2,8,4],[0,8,0,4,1,9,6,0,5],[3,4,5,2,8,0,1,7,9]] },
  'rat-in-a-maze': { grid: [[1, 0, 0, 0], [1, 1, 0, 1], [0, 1, 0, 0], [1, 1, 1, 1]] },

  // Branch and Bound
  'branch-and-bound-knapsack': { W: 10, wt: [2, 4, 6, 9], val: [10, 10, 12, 18] },

  // Divide and Conquer
  'min-max-finding': { arr: [1000, 11, 445, 1, 330, 3000] },
  'median-finding': { arr: [12, 3, 5, 7, 4, 19, 26], k: 3 },
  'karatsuba': { x: 1234, y: 5678 },
  'strassen-matrix': { A: [[1, 2], [3, 4]], B: [[5, 6], [7, 8]] },
  'quick-hull': { points: [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]] },

  // Strings
  'naive-string-matching': { text: "AABAACAADAABAABA", pattern: "AABA" },
  'kmp-string-matching': { text: "ABABDABACDABABCABAB", pattern: "ABABCABAB" },
  'rabin-karp': { text: "GEEKS FOR GEEKS", pattern: "GEEK" },

  // Advanced Data Structures
  'disjoint-set': { n: 5, operations: [[0, 1], [1, 2], [3, 4]] },
  'fenwick-tree': [3, 2, -1, 6, 5, 4, -3, 3],
  'segment-tree': [1, 3, 5, 7, 9, 11],
  'trie': { words: ["the", "a", "there", "answer", "any", "by", "their"], search: "there" },

  // Computational Geometry
  'graham-scan': { points: [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]] },
  'jarvis-march': { points: [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]] },
  'line-intersection': { l1: [[1, 1], [10, 1]], l2: [[1, 2], [10, 2]] },
  'point-in-polygon': { polygon: [[0, 0], [10, 0], [10, 10], [0, 10]], point: [5, 5] },

  // NP-Hard
  'clique-problem': { graph: { "0": {"1": 1, "2": 1}, "1": {"0": 1, "2": 1, "3": 1}, "2": {"0": 1, "1": 1, "3": 1}, "3": {"1": 1, "2": 1} } },
  'independent-set': { graph: { "0": {"1": 1, "2": 1}, "1": {"0": 1, "3": 1}, "2": {"0": 1, "3": 1}, "3": {"1": 1, "2": 1} } },
  'vertex-cover': { graph: { "0": {"1": 1, "2": 1}, "1": {"0": 1, "2": 1, "3": 1}, "2": {"0": 1, "1": 1, "3": 1}, "3": {"1": 1, "2": 1} } },
  'tsp': { graph: { "0": {"1": 10, "2": 15, "3": 20}, "1": {"0": 10, "2": 35, "3": 25}, "2": {"0": 15, "1": 35, "3": 30}, "3": {"0": 20, "1": 25, "2": 30} } }
}

export const FALLBACK_ARRAY = [5, 2, 9, 1, 5, 6, 8, 3]

/** The registry entry's own default (the data-structure set carries one)
 *  wins over nothing; the hand-kept table above covers the original 65 entries. */
export function defaultInputFor(id: string, algo?: { default_input?: any } | null): any {
  return DEFAULT_INPUTS[id] ?? algo?.default_input ?? FALLBACK_ARRAY
}
