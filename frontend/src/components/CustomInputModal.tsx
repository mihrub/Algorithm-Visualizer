import { useState, useEffect } from 'react'
import { X, Play, RefreshCw, Sliders, RotateCcw } from 'lucide-react'

interface CustomInputModalProps {
  algorithm: any
  isOpen: boolean
  onClose: () => void
  onApplyInput: (inputData: any) => void
}

const ALGO_TEMPLATES: Record<string, any> = {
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

export default function CustomInputModal({ algorithm, isOpen, onClose, onApplyInput }: CustomInputModalProps) {
  const [inputText, setInputText] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [arraySize, setArraySize] = useState(8)

  const defaultTmpl = algorithm ? (ALGO_TEMPLATES[algorithm.id] || [42, 17, 93, 8, 25, 61, 5, 84]) : [42, 17, 93, 8]
  const isArrayType = Array.isArray(defaultTmpl) || (typeof defaultTmpl === 'object' && defaultTmpl && 'arr' in defaultTmpl)
  const isGraphType = Boolean(defaultTmpl && typeof defaultTmpl === 'object' && ('graph' in defaultTmpl || 'nodes' in defaultTmpl || 'edges' in defaultTmpl))

  const isDirectedInJson = (): boolean => {
    try {
      const parsed = JSON.parse(inputText)
      return Boolean(parsed.directed || parsed.is_directed)
    } catch {
      return false
    }
  }

  const setGraphDirected = (directed: boolean) => {
    try {
      const parsed = JSON.parse(inputText)
      if (typeof parsed === 'object' && parsed !== null && !Array.isArray(parsed)) {
        parsed.directed = directed
        setInputText(JSON.stringify(parsed, null, 2))
      }
    } catch {
      // ignore parse error while editing JSON
    }
  }

  useEffect(() => {
    if (algorithm) {
      setError(null)
      const template = ALGO_TEMPLATES[algorithm.id] || [42, 17, 93, 8, 25, 61, 5, 84]
      setInputText(JSON.stringify(template, null, 2))
    }
  }, [algorithm?.id, isOpen])

  if (!isOpen || !algorithm) return null

  const handleApply = () => {
    try {
      const parsed = JSON.parse(inputText)
      setError(null)
      onApplyInput(parsed)
      onClose()
    } catch (err: any) {
      setError("Invalid JSON format: " + err.message)
    }
  }

  const resetToTemplate = () => {
    setError(null)
    setInputText(JSON.stringify(defaultTmpl, null, 2))
  }

  // Presets generators
  const updateArrayInInput = (newArr: number[]) => {
    if (Array.isArray(defaultTmpl)) {
      setInputText(JSON.stringify(newArr, null, 2))
    } else if (typeof defaultTmpl === 'object' && defaultTmpl && 'arr' in defaultTmpl) {
      const updated = { ...defaultTmpl, arr: newArr }
      if ('target' in defaultTmpl) {
        updated.target = newArr[Math.floor(newArr.length / 2)] ?? 30
      } else if ('target_sum' in defaultTmpl) {
        updated.target_sum = newArr.slice(0, 2).reduce((a, b) => a + b, 0)
      } else if ('k' in defaultTmpl) {
        updated.k = Math.max(1, Math.min(defaultTmpl.k, newArr.length))
      }
      setInputText(JSON.stringify(updated, null, 2))
    } else {
      setInputText(JSON.stringify(newArr, null, 2))
    }
  }

  const generateRandomArray = (size: number) => {
    const arr = Array.from({ length: size }, () => Math.floor(Math.random() * 90) + 10)
    updateArrayInInput(arr)
  }

  const generateSortedArray = (size: number) => {
    const arr = Array.from({ length: size }, (_, i) => (i + 1) * 10)
    updateArrayInInput(arr)
  }

  const generateReverseSortedArray = (size: number) => {
    const arr = Array.from({ length: size }, (_, i) => (size - i) * 10)
    updateArrayInInput(arr)
  }

  const generateNearlySortedArray = (size: number) => {
    const arr = Array.from({ length: size }, (_, i) => (i + 1) * 10)
    if (arr.length > 3) {
      const temp = arr[1]
      arr[1] = arr[arr.length - 2]
      arr[arr.length - 2] = temp
    }
    updateArrayInInput(arr)
  }

  return (
    <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-panel border border-token rounded-xl max-w-lg w-full overflow-hidden shadow-2xl flex flex-col">
        {/* Modal Header */}
        <div className="px-5 py-3 border-b border-token flex items-center justify-between bg-graphite/50">
          <div className="flex items-center gap-2 text-chalk font-display font-semibold text-sm">
            <Sliders size={16} className="text-amber" />
            <span>Custom Input for {algorithm.name}</span>
          </div>
          <button onClick={onClose} className="text-chalk-muted hover:text-chalk transition-colors">
            <X size={18} />
          </button>
        </div>

        {/* Content */}
        <div className="p-5 flex flex-col gap-4 font-sans">
          {/* Quick Presets section if algorithm accepts arrays */}
          {isArrayType ? (
            <div className="flex flex-col gap-2 bg-graphite/40 border border-token p-3 rounded-lg">
              <div className="flex items-center justify-between">
                <span className="text-xs font-mono text-chalk-muted">Array Presets</span>
                <div className="flex items-center gap-2 text-xs font-mono text-chalk-muted">
                  <span>Size:</span>
                  {[6, 8, 12, 16].map(s => (
                    <button
                      key={s}
                      onClick={() => { setArraySize(s); generateRandomArray(s) }}
                      className={`px-1.5 py-0.5 rounded transition-colors ${arraySize === s ? 'bg-amber text-graphite font-bold' : 'hover:text-chalk'}`}
                    >
                      {s}
                    </button>
                  ))}
                </div>
              </div>

              <div className="grid grid-cols-2 gap-2 mt-1">
                <button
                  onClick={() => generateRandomArray(arraySize)}
                  className="flex items-center justify-center gap-1.5 px-3 py-1.5 bg-graphite border border-token hover:border-amber text-chalk text-xs rounded font-mono transition-colors"
                >
                  <RefreshCw size={12} className="text-amber" /> Random
                </button>
                <button
                  onClick={() => generateSortedArray(arraySize)}
                  className="flex items-center justify-center gap-1.5 px-3 py-1.5 bg-graphite border border-token hover:border-teal text-chalk text-xs rounded font-mono transition-colors"
                >
                  ✓ Sorted
                </button>
                <button
                  onClick={() => generateReverseSortedArray(arraySize)}
                  className="flex items-center justify-center gap-1.5 px-3 py-1.5 bg-graphite border border-token hover:border-coral text-chalk text-xs rounded font-mono transition-colors"
                >
                  ⚡ Reverse
                </button>
                <button
                  onClick={() => generateNearlySortedArray(arraySize)}
                  className="flex items-center justify-center gap-1.5 px-3 py-1.5 bg-graphite border border-token hover:border-token-hover text-chalk text-xs rounded font-mono transition-colors"
                >
                  ≈ Nearly Sorted
                </button>
              </div>
            </div>
          ) : isGraphType ? (
            <div className="flex items-center justify-between bg-graphite/40 border border-token p-3 rounded-lg font-mono text-xs">
              <div className="flex flex-col gap-0.5">
                <span className="text-amber font-bold">Graph Edge Mode</span>
                <span className="text-[10px] text-chalk-muted">Choose directed (u → v) or undirected (u ↔ v)</span>
              </div>
              <div className="flex items-center gap-1.5 bg-black/40 p-1 rounded-md border border-white/10">
                <button
                  type="button"
                  onClick={() => setGraphDirected(false)}
                  className={`px-2.5 py-1 text-[11px] font-bold rounded transition-all ${!isDirectedInJson() ? 'bg-amber text-graphite shadow font-bold' : 'text-chalk-muted hover:text-chalk'}`}
                >
                  Undirected (u ↔ v)
                </button>
                <button
                  type="button"
                  onClick={() => setGraphDirected(true)}
                  className={`px-2.5 py-1 text-[11px] font-bold rounded transition-all ${isDirectedInJson() ? 'bg-amber text-graphite shadow font-bold' : 'text-chalk-muted hover:text-chalk'}`}
                >
                  Directed (u → v)
                </button>
              </div>
            </div>
          ) : (
            <div className="flex items-center justify-between bg-graphite/40 border border-token p-3 rounded-lg text-xs font-mono text-chalk-muted">
              <span>Template loaded for {algorithm.name}</span>
              <button
                onClick={resetToTemplate}
                className="flex items-center gap-1 text-amber hover:underline"
              >
                <RotateCcw size={12} /> Reset Template
              </button>
            </div>
          )}

          {/* JSON Textarea */}
          <div className="flex flex-col gap-1.5">
            <div className="flex items-center justify-between">
              <span className="text-xs font-mono text-chalk-muted">Input Data (JSON format):</span>
              {isArrayType && (
                <button
                  onClick={resetToTemplate}
                  className="flex items-center gap-1 text-[11px] font-mono text-amber hover:underline"
                >
                  <RotateCcw size={11} /> Reset Template
                </button>
              )}
            </div>
            <textarea
              rows={8}
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              className="w-full bg-graphite border border-token text-chalk font-mono text-xs p-3 rounded outline-none focus:border-amber transition-colors resize-none"
            />
            {error && (
              <span className="text-coral text-xs font-mono">{error}</span>
            )}
          </div>
        </div>

        {/* Modal Footer */}
        <div className="px-5 py-3 border-t border-token bg-graphite/40 flex justify-end gap-2">
          <button
            onClick={onClose}
            className="px-4 py-1.5 text-xs text-chalk-muted hover:text-chalk transition-colors font-mono"
          >
            Cancel
          </button>
          <button
            onClick={handleApply}
            className="flex items-center gap-1.5 px-4 py-1.5 bg-amber text-graphite text-xs font-semibold rounded hover:opacity-90 transition-opacity font-mono shadow"
          >
            <Play size={13} /> Apply &amp; Run
          </button>
        </div>
      </div>
    </div>
  )
}
