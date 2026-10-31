import { useEffect, useState, useRef } from 'react'
import './App.css'
import { API_BASE_URL } from './config'
import { FALLBACK_ALGORITHMS } from './data/algorithmsCatalog'
import NavBar from './components/NavBar'
import Sidebar from './components/Sidebar'
import TabPanel, { type Tab } from './components/TabPanel'
import TracePlayer from './player/TracePlayer'
import ComplexityChart from './components/ComplexityChart'
import CompareMetricsPanel from './components/CompareMetricsPanel'
import VariableTracker from './components/VariableTracker'
import AITutorPanel from './components/AITutorPanel'
import CustomInputModal from './components/CustomInputModal'
import CheatSheetModal from './components/CheatSheetModal'
import HelpShortcutsModal from './components/HelpShortcutsModal'
import LogTracer from './components/LogTracer'
import Editor from '@monaco-editor/react'
import { Sparkles, Lightbulb, BookOpen, Clock, Layers } from 'lucide-react'

const DEFAULT_ALGORITHM_INPUTS: Record<string, any> = {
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

function App() {
  const [algorithms, setAlgorithms] = useState<any[]>(FALLBACK_ALGORITHMS)
  const [selectedAlgos, setSelectedAlgos] = useState<any[]>([FALLBACK_ALGORITHMS[0]]) // up to 2
  const [traces, setTraces] = useState<Record<string, any>>({})
  const [loadingTraces, setLoadingTraces] = useState(false)
  const [complexityData, setComplexityData] = useState<any[]>([])

  // Playback state (lifted so tabs can read it)
  const [currentStepIdx, setCurrentStepIdx] = useState(0)
  const [isPlaying, setIsPlaying] = useState(false)
  const [speed, setSpeed] = useState(1)
  const [mode, setMode] = useState<'visualize' | 'compare'>('visualize')
  const [activeTab, setActiveTab] = useState('code')
  const [isTutorOpen, setIsTutorOpen] = useState(false)
  const [activeLang, setActiveLang] = useState<'python' | 'cpp' | 'pseudocode'>('cpp')

  // Sidebar collapse for mobile
  const [sidebarOpen, setSidebarOpen] = useState(true)

  // Monaco refs for line highlighting
  const editorRef = useRef<any>(null)
  const monacoRef = useRef<any>(null)
  const decorationsRef = useRef<string[]>([])
  const [editorMounted, setEditorMounted] = useState(false)

  // Resizable panel states
  const [sidebarWidth, setSidebarWidth] = useState(240)
  const [isSidebarCollapsed, setIsSidebarCollapsed] = useState(false)
  const [rightPanelWidth, setRightPanelWidth] = useState(460)
  const isDraggingRightPanelRef = useRef(false)
  const logScrollRef = useRef<HTMLDivElement>(null)

  // Auto scroll LogTracer on step change
  useEffect(() => {
    if (logScrollRef.current) {
      logScrollRef.current.scrollTop = logScrollRef.current.scrollHeight
    }
  }, [currentStepIdx])

  // Handle right panel dragging
  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (!isDraggingRightPanelRef.current) return
      const newWidth = Math.max(260, Math.min(800, window.innerWidth - e.clientX))
      setRightPanelWidth(newWidth)
    }

    const handleMouseUp = () => {
      if (isDraggingRightPanelRef.current) {
        isDraggingRightPanelRef.current = false
        document.body.style.cursor = 'default'
        document.body.style.userSelect = 'auto'
      }
    }

    window.addEventListener('mousemove', handleMouseMove)
    window.addEventListener('mouseup', handleMouseUp)
    return () => {
      window.removeEventListener('mousemove', handleMouseMove)
      window.removeEventListener('mouseup', handleMouseUp)
    }
  }, [])

  const handleMouseDownRightPanel = (e: React.MouseEvent) => {
    e.preventDefault()
    isDraggingRightPanelRef.current = true
    document.body.style.cursor = 'col-resize'
    document.body.style.userSelect = 'none'
  }

  // Modals state
  const [isCustomInputOpen, setIsCustomInputOpen] = useState(false)
  const [isCheatSheetOpen, setIsCheatSheetOpen] = useState(false)
  const [isShortcutsOpen, setIsShortcutsOpen] = useState(false)

  const handleApplyCustomInput = (inputData: any) => {
    if (!primaryAlgo) return
    setLoadingTraces(true)
    setCurrentStepIdx(0)
    setIsPlaying(false)

    fetch(`${API_BASE_URL}/api/trace`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ algorithm_id: primaryAlgo.id, input_data: inputData })
    })
      .then(async r => {
        const data = await r.json()
        if (!r.ok || data.error || data.detail) {
          const errMsg = data.error || (typeof data.detail === 'string' ? data.detail : JSON.stringify(data.detail)) || 'Failed to trace with custom input'
          alert(`Custom Input Error: ${errMsg}`)
        } else if (data.steps && data.steps.length > 0) {
          setTraces(prev => ({ ...prev, [primaryAlgo.id]: data }))
          setCurrentStepIdx(0)
        }
        setLoadingTraces(false)
      })
      .catch(err => {
        console.error(err)
        alert("Failed to reach backend server. Please make sure the backend is running.")
        setLoadingTraces(false)
      })
  }

  useEffect(() => {
    const initialAlgo = FALLBACK_ALGORITHMS[0]
    const initialInput = DEFAULT_ALGORITHM_INPUTS[initialAlgo.id] || [10, 20, 30, 40, 50]
    setLoadingTraces(true)
    fetch(`${API_BASE_URL}/api/trace`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ algorithm_id: initialAlgo.id, input_data: initialInput })
    })
      .then(r => r.json())
      .then(traceData => {
        if (traceData && traceData.steps) {
          setTraces({ [initialAlgo.id]: traceData })
        }
        setLoadingTraces(false)
      })
      .catch(() => setLoadingTraces(false))

    fetch(`${API_BASE_URL}/api/complexity/${initialAlgo.id}`)
      .then(r => r.json())
      .then(compData => setComplexityData(compData.data || []))
      .catch(() => {})

    fetch(`${API_BASE_URL}/api/algorithms`)
      .then(res => res.json())
      .then(data => {
        if (Array.isArray(data) && data.length > 0) {
          setAlgorithms(data)
        }
      })
      .catch(err => console.error("Error fetching remote algorithms list", err))
  }, [])

  const handleSelectAlgo = (algo: any) => {
    let newSelection = [...selectedAlgos]
    
    if (mode === 'visualize') {
      newSelection = [algo]
    } else {
      if (newSelection.find(a => a.id === algo.id)) {
        newSelection = newSelection.filter(a => a.id !== algo.id)
      } else {
        if (newSelection.length < 2) newSelection.push(algo)
        else {
          newSelection.shift()
          newSelection.push(algo)
        }
      }
    }

    setSelectedAlgos(newSelection)

    if (newSelection.length > 0) {
      setLoadingTraces(true)
      setCurrentStepIdx(0)
      setIsPlaying(false)
      setActiveTab('code')

      const defaultInputs = DEFAULT_ALGORITHM_INPUTS

      Promise.all(newSelection.map(a => {
        const inputData = defaultInputs[a.id] || [5, 2, 9, 1, 5, 6, 8, 3]
        return fetch(`${API_BASE_URL}/api/trace`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ algorithm_id: a.id, input_data: inputData })
        }).then(r => r.json()).then(data => ({ id: a.id, data }))
      }))
      .then(results => {
        const newTraces: Record<string, any> = {}
        results.forEach(r => newTraces[r.id] = r.data)
        setTraces(newTraces)
        setLoadingTraces(false)
      })
      .catch(err => { console.error(err); setLoadingTraces(false) })

      if (mode === 'visualize') {
        fetch(`${API_BASE_URL}/api/complexity/${newSelection[0].id}`)
          .then(res => res.json())
          .then(data => setComplexityData(data.data || []))
          .catch(err => console.error(err))
      }
    } else {
      setTraces({})
    }
  }

  // Effect to reset selection when switching modes
  useEffect(() => {
    if (mode === 'visualize' && selectedAlgos.length > 1) {
      handleSelectAlgo(selectedAlgos[0])
    }
  }, [mode])

  // Get primary data for tabs (always use first selected algo)
  const primaryAlgo = selectedAlgos[0]
  const rawTrace = primaryAlgo ? traces[primaryAlgo.id] : null

  const getDefaultInitialDataType = (algo: any): string => {
    if (!algo) return '1d_array'
    const id = algo.id
    const cat = algo.category

    if (id === 'heap-sort') return 'heap_tree'
    if (id === 'segment-tree') return 'segment_tree'
    if (id === 'fenwick-tree') return 'fenwick_tree'
    if (id === 'disjoint-set') return 'disjoint_set'
    if (id === 'karatsuba') return 'karatsuba_multiplication'
    if (id === 'strassen-matrix') return 'matrix_multiplication'
    if (cat === 'Computational Geometry' || id === 'quick-hull') return 'points'
    if (
      cat === 'Graphs' ||
      cat === 'Maximum Flow' ||
      id === 'kruskal' ||
      id === 'prim' ||
      id === 'dijkstra' ||
      id === 'bellman-ford' ||
      id === 'graph-coloring' ||
      id === 'hamiltonian-cycle' ||
      id === 'clique-problem' ||
      id === 'independent-set' ||
      id === 'vertex-cover' ||
      id === 'tsp'
    ) {
      return 'graph'
    }
    if (cat === 'Dynamic Programming') {
      if (id === 'coin-change' || id === 'longest-increasing-subsequence' || id === 'max-sum-non-adjacent' || id === 'unbounded-knapsack') {
        return '1d_array'
      }
      return '2d_matrix'
    }
    if (id === 'n-queens' || id === 'sudoku' || id === 'rat-in-a-maze') return '2d_matrix'
    return '1d_array'
  }

  // Helper to generate proper visualizer initial state for any algorithm
  const getDefaultArrayState = (algo: any) => {
    if (!algo) return [5, 2, 9, 1, 5, 6, 8, 3]
    const id = algo.id
    const cat = algo.category
    const rawInput = DEFAULT_ALGORITHM_INPUTS[id]

    if (id === 'heap-sort') return [5, 2, 8, 1, 9, 4, 7, 3]
    if (id === 'segment-tree') return [1, 3, 5, 7, 9, 11]
    if (id === 'fenwick-tree') return [3, 2, -1, 6, 5, 4, -3, 3]
    if (id === 'disjoint-set') return [0, 1, 2, 3, 4]
    if (id === 'karatsuba') return { x: 1234, y: 5678 }
    if (id === 'strassen-matrix') return { matrix_A: [[1, 2], [3, 4]], matrix_B: [[5, 6], [7, 8]], result: [[0, 0], [0, 0]] }

    if (cat === 'Computational Geometry' || id === 'quick-hull') {
      return { points: [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]], hull: [] }
    }

    if (
      cat === 'Graphs' ||
      cat === 'Maximum Flow' ||
      id === 'kruskal' ||
      id === 'prim' ||
      id === 'dijkstra' ||
      id === 'bellman-ford' ||
      id === 'graph-coloring' ||
      id === 'hamiltonian-cycle' ||
      id === 'clique-problem' ||
      id === 'independent-set' ||
      id === 'vertex-cover' ||
      id === 'tsp'
    ) {
      if (rawInput && typeof rawInput === 'object' && rawInput.graph) {
        return {
          nodes: Object.keys(rawInput.graph).reduce((acc: any, k, idx, arr) => {
            const angle = (idx / arr.length) * 2 * Math.PI - Math.PI / 2
            acc[k] = [260 + 140 * Math.cos(angle), 150 + 80 * Math.sin(angle)]
            return acc
          }, {}),
          edges: rawInput.graph,
          visited: [],
          path: [],
          result: []
        }
      }
      return {
        nodes: { "0": [120, 100], "1": [260, 70], "2": [180, 220], "3": [340, 190] },
        edges: { "0": {"1": 4, "2": 2}, "1": {"2": 5, "3": 10}, "2": {"3": 3}, "3": {} },
        visited: [],
        path: [],
        result: []
      }
    }

    if (id === 'n-queens') {
      return [[0,0,0,0], [0,0,0,0], [0,0,0,0], [0,0,0,0]]
    }
    if (id === 'sudoku') {
      return rawInput?.grid || [[0,0,0],[0,0,0],[0,0,0]]
    }
    if (id === 'rat-in-a-maze') {
      return [[1, 0, 0, 0], [1, 1, 0, 1], [0, 1, 0, 0], [1, 1, 1, 1]]
    }

    if (cat === 'Dynamic Programming') {
      if (Array.isArray(rawInput) && Array.isArray(rawInput[0])) return rawInput
      return [
        [0, 0, 0, 0, 0, 0],
        [0, 3, 3, 3, 3, 3],
        [0, 3, 4, 5, 5, 5],
        [0, 3, 4, 5, 8, 8]
      ]
    }

    if (Array.isArray(rawInput)) return rawInput
    if (rawInput && typeof rawInput === 'object' && Array.isArray(rawInput.arr)) return rawInput.arr
    return [5, 2, 9, 1, 5, 6, 8, 3]
  }

  // Safe effective trace with fallback for standalone deployment
  const primaryTrace = (rawTrace && rawTrace.steps && rawTrace.steps.length > 0) ? rawTrace : (primaryAlgo ? {
    code: primaryAlgo.code || '',
    cpp_code: primaryAlgo.cpp_code || '',
    pseudocode: primaryAlgo.pseudocode || '',
    line_map: {},
    steps: [{
      step_index: 0,
      data_type: getDefaultInitialDataType(primaryAlgo),
      array_state: getDefaultArrayState(primaryAlgo),
      pointers: {},
      comparisons: 0,
      swaps: 0,
      description: `Initial state for ${primaryAlgo.name}.`,
      line_no: 1,
      call_stack: []
    }]
  } : null)

  const step = primaryTrace?.steps?.[Math.min(currentStepIdx, (primaryTrace.steps?.length || 1) - 1)] || null
  const lineMap = primaryTrace?.line_map || {}
  const pseudoLineMap = primaryTrace?.pseudo_line_map || {}

  // Compute exact active line for current language view with fallback
  const getActiveLineNo = () => {
    if (!step?.line_no) return undefined
    if (activeLang === 'python') return step.line_no
    // C++ and pseudocode are different code texts with different line
    // counts, so they each need their own line_no -> line_no mapping —
    // reusing the C++ map for pseudocode (or vice versa) points at the
    // wrong line as soon as the two texts diverge in length.
    const activeMap = activeLang === 'pseudocode' ? pseudoLineMap : lineMap
    const mapped = activeMap[String(step.line_no)]
    if (mapped) return mapped
    
    // Nearest mapped line in the active map
    const keys = Object.keys(activeMap).map(Number).sort((a, b) => a - b)
    if (keys.length > 0) {
      const nearestKey = keys.reduce((prev, curr) => Math.abs(curr - step.line_no!) < Math.abs(prev - step.line_no!) ? curr : prev, keys[0])
      if (activeMap[String(nearestKey)]) return activeMap[String(nearestKey)]
    }
    return step.line_no
  }
  const currentLineNo = getActiveLineNo()

  // Previous step for variable change detection
  const prevStepIdx = Math.max(0, Math.min(currentStepIdx, (primaryTrace?.steps?.length || 1) - 1) - 1)
  const prevStep = primaryTrace?.steps?.[prevStepIdx] || null

  // Determine max steps across all selected algorithms for the global timeline
  const maxSteps = selectedAlgos.reduce((max, algo) => {
    const t = traces[algo.id]
    return Math.max(max, t?.steps?.length || 0)
  }, 0)

  // Auto-play for global timeline
  useEffect(() => {
    let interval: number
    if (isPlaying && currentStepIdx < maxSteps - 1) {
      const ms = Math.round(800 / speed)
      interval = setInterval(() => {
        setCurrentStepIdx(prev => prev + 1)
      }, ms)
    } else if (currentStepIdx >= maxSteps - 1 && isPlaying) {
      setIsPlaying(false)
    }
    return () => clearInterval(interval)
  }, [isPlaying, currentStepIdx, maxSteps, speed])

  // Monaco line highlighting
  useEffect(() => {
    if (editorRef.current && monacoRef.current && step?.line_no && activeTab === 'code' && mode === 'visualize') {
      const targetLine = getActiveLineNo() || step.line_no
      const modelLineCount = editorRef.current.getModel()?.getLineCount() || 1
      const boundedLine = Math.max(1, Math.min(targetLine, modelLineCount))

      decorationsRef.current = editorRef.current.deltaDecorations(
        decorationsRef.current,
        [{
          range: new monacoRef.current.Range(boundedLine, 1, boundedLine, 1),
          options: {
            isWholeLine: true,
            className: 'active-line-highlight',
            marginClassName: 'active-line-margin'
          }
        }]
      )
      editorRef.current.revealLineInCenter(boundedLine)
    }
  }, [step?.line_no, currentStepIdx, activeLang, lineMap, pseudoLineMap, activeTab, mode, editorMounted])

  const handleEditorDidMount = (editor: any, monaco: any) => {
    editorRef.current = editor
    monacoRef.current = monaco
    setEditorMounted(true)

    monaco.editor.defineTheme('algobench', {
      base: 'vs-dark',
      inherit: true,
      rules: [],
      colors: {
        'editor.background': '#10141A',
        'editor.lineHighlightBackground': '#1B212B',
      }
    })
    monaco.editor.setTheme('algobench')
  }

  // Keyboard shortcuts
  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (isTutorOpen || isCustomInputOpen || isCheatSheetOpen || isShortcutsOpen) return // don't capture if modal open
      const target = e.target as HTMLElement
      const tag = target?.tagName

      // Ignore if user is actively typing in modal inputs (not Monaco read-only editor)
      const isTyping = (tag === 'INPUT' || tag === 'TEXTAREA') && !target.classList?.contains('inputarea')
      if (isTyping || tag === 'SELECT') return

      const key = e.key ? e.key.toLowerCase() : ''
      const code = e.code || ''

      if (key === ' ' || code === 'Space') {
        e.preventDefault()
        setIsPlaying(p => !p)
      } else if (key === 'arrowright' || code === 'ArrowRight') {
        e.preventDefault()
        setCurrentStepIdx(prev => Math.min(prev + 1, Math.max(0, maxSteps - 1)))
        setIsPlaying(false)
      } else if (key === 'arrowleft' || code === 'ArrowLeft') {
        e.preventDefault()
        setCurrentStepIdx(prev => Math.max(prev - 1, 0))
        setIsPlaying(false)
      } else if (key === 'c' || code === 'KeyC') {
        setActiveTab('code')
      } else if (key === 'e' || code === 'KeyE') {
        setActiveTab('explanation')
      } else if (key === 'o' || code === 'KeyO') {
        setActiveTab('complexity')
      } else if (key === 'q' || code === 'KeyQ') {
        setActiveTab('quiz')
      } else if (key === 'v' || code === 'KeyV') {
        setActiveTab('variables')
      } else if (key === 'b' || code === 'KeyB' || key === '[' || key === ']') {
        setIsSidebarCollapsed(p => !p)
      }
    }
    window.addEventListener('keydown', handleKey)
    return () => window.removeEventListener('keydown', handleKey)
  }, [isTutorOpen, isCustomInputOpen, isCheatSheetOpen, isShortcutsOpen, maxSteps])

  // Extract current variables from the call stack top frame
  const currentVars = step?.call_stack?.length
    ? step.call_stack[step.call_stack.length - 1]?.locals || {}
    : {}
  const previousVars = prevStep?.call_stack?.length
    ? prevStep.call_stack[prevStep.call_stack.length - 1]?.locals || {}
    : {}

  // Normalize time_complexity: may be a string "O(n²)" or a dict {best, avg, worst}
  const getTc = (algo: any) => {
    const tc = algo?.time_complexity || algo?.timeComplexity
    if (!tc) return { best: '?', avg: '?', worst: '?' }
    if (typeof tc === 'string') return { best: tc, avg: tc, worst: tc }
    return { best: tc.best || '?', avg: tc.avg || '?', worst: tc.worst || '?' }
  }
  const tc = getTc(primaryAlgo)

  const tabs: Tab[] = [
    {
      id: 'code',
      label: 'Code',
      shortcut: 'C',
      content: (primaryTrace || primaryAlgo) ? (
        <div className="flex flex-col h-full min-h-0">
          {/* Language toggle */}
          <div className="flex items-center gap-2 mb-1">
            <button
              onClick={() => setActiveLang('cpp')}
              className={`text-[11px] font-mono px-2 py-1 transition-colors ${activeLang === 'cpp' ? 'text-chalk bg-graphite font-semibold' : 'text-chalk-muted hover:text-chalk'}`}
              style={{ borderRadius: 'var(--radius-sm)' }}
            >
              C++
            </button>
            <button
              onClick={() => setActiveLang('python')}
              className={`text-[11px] font-mono px-2 py-1 transition-colors ${activeLang === 'python' ? 'text-chalk bg-graphite font-semibold' : 'text-chalk-muted hover:text-chalk'}`}
              style={{ borderRadius: 'var(--radius-sm)' }}
            >
              Python
            </button>
            <button
              onClick={() => setActiveLang('pseudocode')}
              className={`text-[11px] font-mono px-2 py-1 transition-colors ${activeLang === 'pseudocode' ? 'text-chalk bg-graphite font-semibold' : 'text-chalk-muted hover:text-chalk'}`}
              style={{ borderRadius: 'var(--radius-sm)' }}
            >
              Pseudocode
            </button>
            <span className="flex-1" />
            <span className="text-[11px] font-mono text-amber font-semibold">
              Line {currentLineNo ?? '-'}
            </span>
          </div>
          <div className="flex-1 h-full min-h-0" style={{ borderRadius: 'var(--radius-md)', overflow: 'hidden' }}>
            <Editor
              height="100%"
              language={activeLang === 'cpp' ? 'cpp' : 'python'}
              theme="algobench"
              value={activeLang === 'python' ? primaryTrace.code : (activeLang === 'cpp' ? primaryTrace.cpp_code : primaryTrace.pseudocode)}
              onMount={handleEditorDidMount}
              options={{
                readOnly: true,
                minimap: { enabled: false },
                fontSize: 12,
                fontFamily: "'JetBrains Mono', monospace",
                lineNumbersMinChars: 3,
                padding: { top: 12 },
                scrollBeyondLastLine: false,
                smoothScrolling: true,
                renderLineHighlight: 'none'
              }}
            />
          </div>
        </div>
      ) : <div className="text-chalk-muted text-sm">Select an algorithm to view code.</div>
    },
    {
      id: 'explanation',
      label: 'Key Ideas',
      shortcut: 'E',
      content: primaryAlgo ? (
        <div className="flex flex-col gap-4 overflow-y-auto custom-scrollbar pr-1 pb-4 max-h-full">
          {/* Header Card */}
          <div className="bg-gradient-to-r from-amber-500/10 via-amber-500/5 to-transparent p-3.5 rounded-xl border border-amber-500/20 flex items-center justify-between shadow-xs">
            <div className="flex items-center gap-2.5">
              <div className="w-8 h-8 rounded-lg bg-amber/20 border border-amber/30 flex items-center justify-center shrink-0">
                <Sparkles size={16} className="text-amber" />
              </div>
              <div>
                <h3 className="font-display text-sm sm:text-base text-chalk font-bold tracking-tight">{primaryAlgo.name}</h3>
                <span className="text-[10px] font-mono text-amber bg-amber-dim px-2 py-0.5 rounded border border-amber/30">
                  {primaryAlgo.category}
                </span>
              </div>
            </div>
            <button
              onClick={() => setIsTutorOpen(true)}
              className="flex items-center gap-1.5 px-2.5 py-1.5 bg-amber text-graphite font-bold text-xs font-mono rounded-lg hover:opacity-90 transition-opacity shadow-sm shrink-0"
              title="Open AI Tutor Key Ideas & Chat"
            >
              <BookOpen size={13} />
              <span>AI Notes</span>
            </button>
          </div>

          {/* Core Intuition Callout */}
          {primaryAlgo.algorithm_desc && primaryAlgo.algorithm_desc.length > 0 && (
            <div className="bg-gradient-to-r from-amber-500/15 via-amber-500/5 to-transparent border-l-4 border-amber p-3.5 rounded-r-xl text-xs text-amber-100/90 leading-relaxed flex items-start gap-2.5 shadow-sm">
              <Lightbulb size={16} className="text-amber shrink-0 mt-0.5" />
              <div>
                <span className="font-bold text-amber font-mono uppercase tracking-wider text-[10px] block mb-0.5">Core Intuition</span>
                <p className="text-[12.5px] leading-relaxed">{primaryAlgo.algorithm_desc[0]}</p>
              </div>
            </div>
          )}

          {/* Complexity Cards Grid */}
          <div className="grid grid-cols-2 gap-2">
            <div className="bg-graphite/80 border border-token p-2.5 rounded-lg flex flex-col gap-1">
              <div className="flex items-center justify-between text-[10px] font-mono text-chalk-muted">
                <span className="flex items-center gap-1"><Clock size={11} /> Best Case</span>
              </div>
              <span className="text-xs font-mono font-bold text-teal bg-teal-dim px-2 py-1 rounded w-fit">{tc.best}</span>
            </div>
            <div className="bg-graphite/80 border border-token p-2.5 rounded-lg flex flex-col gap-1">
              <div className="flex items-center justify-between text-[10px] font-mono text-chalk-muted">
                <span className="flex items-center gap-1"><Clock size={11} /> Average Case</span>
              </div>
              <span className="text-xs font-mono font-bold text-amber bg-amber-dim px-2 py-1 rounded w-fit">{tc.avg}</span>
            </div>
            <div className="bg-graphite/80 border border-token p-2.5 rounded-lg flex flex-col gap-1">
              <div className="flex items-center justify-between text-[10px] font-mono text-chalk-muted">
                <span className="flex items-center gap-1"><Clock size={11} /> Worst Case</span>
              </div>
              <span className="text-xs font-mono font-bold text-coral bg-coral-dim px-2 py-1 rounded w-fit">{tc.worst}</span>
            </div>
            <div className="bg-graphite/80 border border-token p-2.5 rounded-lg flex flex-col gap-1">
              <div className="flex items-center justify-between text-[10px] font-mono text-chalk-muted">
                <span className="flex items-center gap-1"><Layers size={11} /> Space</span>
              </div>
              <span className="text-xs font-mono font-bold text-indigo-400 bg-indigo-500/10 px-2 py-1 rounded border border-indigo-500/20 w-fit">
                {primaryAlgo.space_complexity || primaryAlgo.spaceComplexity || 'O(1)'}
              </span>
            </div>
          </div>

          {/* Algorithm Steps Cards */}
          <div className="bg-graphite/90 border border-token p-3.5 rounded-xl flex flex-col gap-2">
            <h4 className="text-[11px] font-mono font-bold text-amber uppercase tracking-wider flex items-center gap-1.5">
              <span>Step-by-Step Execution Plan</span>
            </h4>
            <div className="flex flex-col gap-2 mt-1">
              {(primaryAlgo.algorithm_desc || []).map((descStep: string, idx: number) => (
                <div key={idx} className="flex items-start gap-2.5 p-2.5 rounded-lg bg-panel/60 border border-token/60 hover:border-amber/40 transition-colors">
                  <span className="w-5 h-5 rounded-md bg-amber/15 text-amber text-[10px] font-mono font-bold flex items-center justify-center shrink-0 border border-amber/30">
                    {idx + 1}
                  </span>
                  <p className="text-[12px] text-chalk font-body leading-relaxed flex-1">{descStep}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      ) : <div className="text-chalk-muted text-sm p-4">Select an algorithm to view Key Ideas.</div>
    },
    {
      id: 'variables',
      label: 'Variables',
      shortcut: 'V',
      content: (
        <VariableTracker 
          variables={currentVars} 
          previousVariables={previousVars}
        />
      )
    },
    {
      id: 'complexity',
      label: 'Complexity',
      shortcut: 'O',
      content: (
        <div className="h-[280px]">
          {complexityData.length > 0 ? (
            <ComplexityChart title="Empirical vs Theoretical" data={complexityData} />
          ) : (
            <div className="flex items-center justify-center h-full text-chalk-muted text-xs">
              {primaryAlgo ? 'Loading complexity data...' : 'Select an algorithm.'}
            </div>
          )}
        </div>
      )
    },
    {
      id: 'quiz',
      label: 'Quiz',
      shortcut: 'Q',
      content: (
        <QuizPanel algo={primaryAlgo} step={step} />
      )
    }
  ]
  return (
    <div className="h-screen w-screen flex flex-col bg-graphite text-chalk overflow-hidden font-sans select-none">
      {/* Top Header Navbar with Embedded Playback Controls */}
      <NavBar
        mode={mode}
        onModeChange={setMode}
        speed={speed}
        onSpeedChange={setSpeed}
        onAITutor={() => setIsTutorOpen(true)}
        selectedAlgoId={primaryAlgo?.id}
        categoryName={primaryAlgo?.category}
        algorithmName={primaryAlgo?.name}
        currentStepIdx={currentStepIdx}
        maxSteps={maxSteps}
        isPlaying={isPlaying}
        onPlayPause={() => setIsPlaying(p => !p)}
        onStepChange={setCurrentStepIdx}
        onOpenCustomInput={() => setIsCustomInputOpen(true)}
        onOpenCheatSheet={() => setIsCheatSheetOpen(true)}
        onOpenShortcuts={() => setIsShortcutsOpen(true)}
      />

      {/* Main 3-Panel Content Area */}
      <div className="flex-1 flex flex-row overflow-hidden min-h-0">
        {/* Mobile Sidebar toggle button */}
        <button
          onClick={() => setSidebarOpen(p => !p)}
          className="fixed bottom-4 left-4 z-40 md:hidden w-10 h-10 bg-panel border border-token rounded-full flex items-center justify-center text-chalk shadow-lg"
          aria-label="Toggle sidebar"
        >
          ☰
        </button>

        {/* Panel 1: Sidebar (Algorithm Tree & Search) */}
        <div 
          style={{ width: isSidebarCollapsed ? '44px' : `${sidebarWidth}px` }} 
          className={`${sidebarOpen ? 'block' : 'hidden'} md:block h-full shrink-0 transition-all duration-150`}
        >
          <Sidebar
            algorithms={algorithms}
            selectedIds={selectedAlgos.map(a => a.id)}
            onSelect={(algo) => { handleSelectAlgo(algo); if (window.innerWidth < 768) setSidebarOpen(false) }}
            mode={mode}
            sidebarWidth={isSidebarCollapsed ? 44 : sidebarWidth}
            onWidthChange={setSidebarWidth}
            isCollapsed={isSidebarCollapsed}
            onToggleCollapse={() => setIsSidebarCollapsed(p => !p)}
          />
        </div>

        {/* Main Body */}
        {selectedAlgos.length > 0 && !loadingTraces ? (
          mode === 'visualize' ? (
            /* VISUALIZE MODE: 3-PANEL HORIZONTAL LAYOUT */
            <div className="flex-1 flex flex-row overflow-hidden min-h-0 min-w-0">
              {/* Panel 2: Center Panel (Visualization Canvas + Log Tracer) */}
              <div className="flex-1 flex flex-col overflow-hidden border-r border-token min-w-0">
                {/* Top: Canvas Renderer */}
                <div className="flex-1 flex flex-col min-h-0 bg-graphite relative overflow-hidden">
                  <TracePlayer
                    steps={traces[selectedAlgos[0].id]?.steps || []}
                    currentStepIdx={Math.min(currentStepIdx, (traces[selectedAlgos[0].id]?.steps?.length || 1) - 1)}
                    onStepChange={setCurrentStepIdx}
                    isPlaying={isPlaying}
                    onPlayPause={() => setIsPlaying(p => !p)}
                    speed={speed}
                  />
                </div>

                {/* Bottom: LogTracer (Text execution output & current action trace) */}
                <LogTracer
                  steps={primaryTrace?.steps || []}
                  currentStepIdx={currentStepIdx}
                  maxSteps={maxSteps}
                  onStepChange={setCurrentStepIdx}
                  activeLang={activeLang}
                  lineMap={primaryTrace?.line_map || {}}
                  pseudoLineMap={primaryTrace?.pseudo_line_map || {}}
                  cppCode={primaryTrace?.cpp_code}
                  pseudocode={primaryTrace?.pseudocode}
                  pythonCode={primaryTrace?.code}
                  activeLineNo={currentLineNo}
                  onOpenCustomInput={() => setIsCustomInputOpen(true)}
                />
              </div>

              {/* Drag Splitter Handle between Center and Right Panel */}
              <div
                onMouseDown={handleMouseDownRightPanel}
                className="w-1.5 h-full bg-border hover:bg-amber/70 cursor-col-resize shrink-0 transition-colors z-20"
                title="Drag to resize code editor vs visualizer"
              />

              {/* Panel 3: Right Panel (Monaco Code Editor & Tabs) */}
              <div
                style={{ width: `${rightPanelWidth}px` }}
                className="shrink-0 h-full flex flex-col overflow-hidden min-h-0 relative"
              >
                <TabPanel
                  tabs={tabs}
                  activeTab={activeTab}
                  onTabChange={setActiveTab}
                />
              </div>
            </div>
          ) : (
            /* COMPARE MODE: Side-by-side Canvases */
            <div className="flex-1 flex flex-col overflow-hidden min-h-0">
              <div className="flex-1 flex flex-row overflow-hidden min-h-0">
                {/* Left Canvas */}
                <div className="flex-1 flex flex-col border-r border-token overflow-hidden">
                  <div className="px-4 py-2 border-b border-token bg-panel flex items-center justify-between shrink-0">
                    <h2 className="font-display text-sm font-bold text-chalk">{selectedAlgos[0]?.name}</h2>
                    <span className="text-[10px] font-mono text-chalk-muted bg-graphite px-2 py-0.5 rounded">{selectedAlgos[0]?.category}</span>
                  </div>
                  <div className="flex-1 overflow-hidden bg-graphite relative">
                    <TracePlayer
                      steps={traces[selectedAlgos[0].id]?.steps || []}
                      currentStepIdx={Math.min(currentStepIdx, (traces[selectedAlgos[0].id]?.steps?.length || 1) - 1)}
                      onStepChange={setCurrentStepIdx}
                      isPlaying={isPlaying}
                      onPlayPause={() => setIsPlaying(p => !p)}
                      speed={speed}
                    />
                  </div>
                </div>

                {/* Right Canvas */}
                {selectedAlgos.length > 1 ? (
                  <div className="flex-1 flex flex-col overflow-hidden">
                    <div className="px-4 py-2 border-b border-token bg-panel flex items-center justify-between shrink-0">
                      <h2 className="font-display text-sm font-bold text-chalk">{selectedAlgos[1]?.name}</h2>
                      <span className="text-[10px] font-mono text-chalk-muted bg-graphite px-2 py-0.5 rounded">{selectedAlgos[1]?.category}</span>
                    </div>
                    <div className="flex-1 overflow-hidden bg-graphite relative">
                      <TracePlayer
                        steps={traces[selectedAlgos[1].id]?.steps || []}
                        currentStepIdx={Math.min(currentStepIdx, (traces[selectedAlgos[1].id]?.steps?.length || 1) - 1)}
                        onStepChange={setCurrentStepIdx}
                        isPlaying={isPlaying}
                        onPlayPause={() => setIsPlaying(p => !p)}
                        speed={speed}
                      />
                    </div>
                  </div>
                ) : (
                  <div className="flex-1 flex items-center justify-center border-l border-token bg-panel/20 text-chalk-muted font-mono text-xs">
                    Select a 2nd algorithm from the sidebar to compare
                  </div>
                )}
              </div>

              {/* Bottom Metrics Comparison Panel */}
              {selectedAlgos.length > 1 && (
                <div className="shrink-0 border-t border-token">
                  <CompareMetricsPanel
                    algos={selectedAlgos}
                    traces={traces}
                    currentStepIdx={currentStepIdx}
                  />
                </div>
              )}
            </div>
          )
        ) : loadingTraces ? (
          <div className="flex-1 flex items-center justify-center">
            <div className="flex flex-col items-center gap-3">
              <div className="w-7 h-7 border-2 rounded-full animate-spin border-amber border-t-transparent" />
              <span className="text-chalk-muted text-xs font-mono uppercase tracking-widest">Loading algorithm traces...</span>
            </div>
          </div>
        ) : (
          /* Empty state */
          <div className="flex-1 flex items-center justify-center p-6 overflow-y-auto">
            <div className="flex flex-col items-center gap-5 max-w-md text-center">
              <div className="w-14 h-14 bg-amber-dim border border-amber/30 rounded-2xl flex items-center justify-center">
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="var(--signal-amber)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                  <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" />
                </svg>
              </div>
              <div>
                <h1 className="font-display text-2xl text-chalk font-bold tracking-tight">AlgoBench</h1>
                <p className="text-xs text-chalk-muted font-body leading-relaxed mt-1">
                  Select an algorithm from the sidebar to visualize its execution, traced code, call stack, and complexity in real-time.
                </p>
              </div>
              <div className="grid grid-cols-3 gap-3 w-full">
                <div className="p-2.5 bg-panel border border-token rounded flex flex-col items-center gap-1">
                  <span className="text-amber text-base">▶</span>
                  <span className="text-[10px] text-chalk-muted font-mono">Step Visualizer</span>
                </div>
                <div className="p-2.5 bg-panel border border-token rounded flex flex-col items-center gap-1">
                  <span className="text-teal text-base">⟺</span>
                  <span className="text-[10px] text-chalk-muted font-mono">Compare Mode</span>
                </div>
                <div className="p-2.5 bg-panel border border-token rounded flex flex-col items-center gap-1">
                  <span className="text-coral text-base">📊</span>
                  <span className="text-[10px] text-chalk-muted font-mono">Complexity Chart</span>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* AI Tutor drawer */}
      {primaryAlgo && (
        <AITutorPanel
          algorithmId={primaryAlgo.id}
          algorithmName={primaryAlgo.name}
          isOpen={isTutorOpen}
          onClose={() => setIsTutorOpen(false)}
        />
      )}

      {/* Custom Input Modal */}
      {primaryAlgo && (
        <CustomInputModal
          algorithm={primaryAlgo}
          isOpen={isCustomInputOpen}
          onClose={() => setIsCustomInputOpen(false)}
          onApplyInput={handleApplyCustomInput}
        />
      )}

      {/* Cheat Sheet Modal */}
      <CheatSheetModal
        algorithms={algorithms}
        isOpen={isCheatSheetOpen}
        onClose={() => setIsCheatSheetOpen(false)}
      />

      {/* Keyboard Shortcuts Modal */}
      <HelpShortcutsModal
        isOpen={isShortcutsOpen}
        onClose={() => setIsShortcutsOpen(false)}
      />

      {/* Monaco active line highlight CSS injected via style tag */}
      <style>{`
        .active-line-highlight {
          background: rgba(232, 162, 61, 0.15) !important;
          border-left: 3px solid var(--signal-amber) !important;
        }
        .active-line-margin {
          background: rgba(232, 162, 61, 0.08) !important;
        }
      `}
      </style>
    </div>
  )
}

// ─── Quiz Panel (dynamic, works for any algorithm) ──────────────────────────
function QuizPanel({ algo }: { algo: any; step?: any }) {
  const [selectedAnswer, setSelectedAnswer] = useState<number | null>(null)
  const [quizData, setQuizData] = useState<{ question: string; options: string[]; correct: number } | null>(null)

  useEffect(() => {
    if (algo) {
      // Generate a dynamic quiz based on the algorithm metadata
      setSelectedAnswer(null)
      setQuizData(generateQuiz(algo))
    }
  }, [algo?.id])

  if (!algo) {
    return (
      <div className="flex flex-col gap-3">
        <p className="text-chalk-muted text-xs font-body italic">
          Test your understanding of the execution trace.
        </p>
        <div className="bg-graphite border p-4 min-h-[160px] text-sm text-chalk-muted font-body flex items-center justify-center" style={{ borderColor: 'var(--border)', borderRadius: 'var(--radius-md)' }}>
          Select an algorithm to begin the quiz.
        </div>
      </div>
    )
  }

  if (!quizData) return null

  return (
    <div className="flex flex-col gap-3">
      <p className="text-chalk-muted text-xs font-body italic">
        Test your understanding of {algo.name}.
      </p>
      <div className="bg-graphite border p-4 min-h-[160px] text-sm font-body" style={{ borderColor: 'var(--border)', borderRadius: 'var(--radius-md)' }}>
        <p className="font-medium text-chalk mb-3">{quizData.question}</p>
        <div className="flex flex-col gap-2">
          {quizData.options.map((opt, idx) => {
            const isCorrect = idx === quizData.correct
            const isSelected = selectedAnswer === idx
            
            let borderClass = 'border-token hover:border-amber'
            let bgClass = 'hover:bg-amber-dim'
            
            if (selectedAnswer !== null) {
              if (isCorrect) {
                borderClass = 'border-teal'
                bgClass = 'bg-teal-dim'
              } else if (isSelected && !isCorrect) {
                borderClass = 'border-coral'
                bgClass = 'bg-coral-dim'
              } else {
                borderClass = 'border-token'
                bgClass = ''
              }
            }

            return (
              <button
                key={idx}
                onClick={() => setSelectedAnswer(idx)}
                disabled={selectedAnswer !== null}
                className={`text-left px-3 py-2 border rounded-md transition-colors text-chalk ${borderClass} ${bgClass}`}
              >
                {opt}
                {selectedAnswer !== null && isCorrect && (
                  <span className="ml-2 text-teal text-xs font-mono">✓ Correct</span>
                )}
                {selectedAnswer !== null && isSelected && !isCorrect && (
                  <span className="ml-2 text-coral text-xs font-mono">✗ Incorrect</span>
                )}
              </button>
            )
          })}
        </div>
        {selectedAnswer !== null && (
          <button
            onClick={() => { setSelectedAnswer(null); setQuizData(generateQuiz(algo)) }}
            className="mt-3 text-xs text-amber font-mono hover:underline"
          >
            → Next question
          </button>
        )}
      </div>
    </div>
  )
}

// Generate a quiz question dynamically from algorithm metadata
function generateQuiz(algo: any): { question: string; options: string[]; correct: number } {
  const name = algo.name || 'Algorithm'
  const category = algo.category || 'General CS'
  
  // Extract time complexity safely
  const tcRaw = algo.time_complexity || algo.timeComplexity
  let best = 'O(N)'
  let avg = 'O(N)'
  let worst = 'O(N)'
  
  if (typeof tcRaw === 'string') {
    best = tcRaw
    avg = tcRaw
    worst = tcRaw
  } else if (tcRaw && typeof tcRaw === 'object') {
    best = tcRaw.best || 'O(N)'
    avg = tcRaw.avg || 'O(N)'
    worst = tcRaw.worst || 'O(N)'
  }

  const space = algo.space_complexity || algo.spaceComplexity || 'O(1)'
  const descList: string[] = algo.algorithm_desc || (typeof algo.description === 'string' ? [algo.description] : algo.description) || []
  const firstStep = descList.length > 0 ? descList[0] : ''

  // Pool of standard CS complexities for distractors
  const complexityPool = ['O(1)', 'O(log N)', 'O(N)', 'O(N log N)', 'O(N²)', 'O(N³)', 'O(2^N)', 'O(V + E)', 'O(E log V)']

  const getDistractors = (target: string, count: number = 3): string[] => {
    const choices = complexityPool.filter(c => c.toLowerCase() !== target.toLowerCase())
    const shuffled = [...choices].sort(() => 0.5 - Math.random())
    return shuffled.slice(0, count)
  }

  const questionGenerators = [
    () => {
      const question = `What is the best-case time complexity of ${name}?`
      const distractors = getDistractors(best)
      const options = [best, ...distractors]
      return { question, target: best, options }
    },
    () => {
      const question = `What is the average-case time complexity of ${name}?`
      const distractors = getDistractors(avg)
      const options = [avg, ...distractors]
      return { question, target: avg, options }
    },
    () => {
      const question = `What is the worst-case time complexity of ${name}?`
      const distractors = getDistractors(worst)
      const options = [worst, ...distractors]
      return { question, target: worst, options }
    },
    () => {
      const question = `What is the auxiliary space complexity of ${name}?`
      const distractors = getDistractors(space)
      const options = [space, ...distractors]
      return { question, target: space, options }
    },
    () => {
      const question = `Which algorithmic paradigm or category does ${name} belong to?`
      const allCategories = ['Sorting', 'Dynamic Programming', 'Greedy Algorithms', 'Backtracking', 'Divide & Conquer', 'Graph Algorithms', 'Linear-Time Sorting']
      const catDistractors = allCategories.filter(c => c.toLowerCase() !== category.toLowerCase()).sort(() => 0.5 - Math.random()).slice(0, 3)
      const options = [category, ...catDistractors]
      return { question, target: category, options }
    }
  ]

  if (firstStep && firstStep.length > 10) {
    questionGenerators.push(() => {
      const question = `Which of the following describes the key operational step of ${name}?`
      const fakeSteps = [
        `Randomly shuffles input elements until sorted in ascending order.`,
        `Transforms input into a balanced search tree before iterating.`,
        `Computes pairwise differences and sorts by absolute variance.`
      ]
      const options = [firstStep, ...fakeSteps]
      return { question, target: firstStep, options }
    })
  }

  // Pick a random question template
  const chosenGen = questionGenerators[Math.floor(Math.random() * questionGenerators.length)]
  const { question, target, options } = chosenGen()

  // Ensure target is preserved during deduplication
  const uniqueOptions = Array.from(new Set(options))
  if (!uniqueOptions.includes(target)) {
    uniqueOptions[0] = target
  }

  // Fisher-Yates Shuffle
  for (let i = uniqueOptions.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [uniqueOptions[i], uniqueOptions[j]] = [uniqueOptions[j], uniqueOptions[i]]
  }

  const correctIndex = uniqueOptions.indexOf(target)

  return {
    question,
    options: uniqueOptions,
    correct: correctIndex >= 0 ? correctIndex : 0
  }
}

export default App
