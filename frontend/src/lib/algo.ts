import { DEFAULT_INPUTS, FALLBACK_ARRAY } from './defaultInputs'

export interface Algorithm {
  id: string
  name: string
  category: string
  time_complexity?: string | { best?: string; avg?: string; worst?: string }
  timeComplexity?: string | { best?: string; avg?: string; worst?: string }
  space_complexity?: string
  spaceComplexity?: string
  algorithm_desc?: string[]
  code?: string
  cpp_code?: string
  pseudocode?: string
  line_map?: Record<string, number>
  pseudo_line_map?: Record<string, number>
  /** The registry's starting input (the data-structure entries carry one). */
  default_input?: any
  /** Repository path of the C++ file the entry mirrors. */
  source?: string
  [k: string]: any
}

export interface TraceStep {
  step_index: number
  array_state: any
  data_type?: string
  pointers: Record<string, any>
  comparisons: number
  swaps: number
  description: string
  line_no?: number
  call_stack?: { func_name: string; locals: Record<string, any>; depth: number }[]
  /** Output tapes for views that do not draw their own (arrays, tables, graphs). */
  extras?: { label: string; values: any; kind?: string }[]
}

export interface Trace {
  code: string
  cpp_code: string
  pseudocode: string
  line_map: Record<string, number>
  pseudo_line_map: Record<string, number>
  steps: TraceStep[]
  offline?: boolean
}

export type Lang = 'cpp' | 'python' | 'pseudocode'

/** Course order, so the rail reads like the syllabus. Unknown categories go last. */
export const CATEGORY_ORDER = [
  'Arrays',
  'Searching',
  'Sorting',
  'Linear-Time Sorting',
  'Linked Lists',
  'Stacks',
  'Queues',
  'Trees',
  'Heaps & Hashing',
  'Divide & Conquer',
  'Greedy Algorithms',
  'Dynamic Programming',
  'Backtracking',
  'Branch and Bound',
  'Graphs',
  'Maximum Flow',
  'String Matching',
  'Advanced Data Structures',
  'Computational Geometry',
  'NP-Hard Algorithms',
]

export interface CatalogGroup { category: string; number: number; items: { algo: Algorithm; index: string }[] }

/** Groups the catalog in course order and numbers it like exam questions: 4.2 = second algorithm of section 4. */
export function buildCatalog(algos: Algorithm[]): CatalogGroup[] {
  const byCat = new Map<string, Algorithm[]>()
  for (const a of algos) {
    if (!byCat.has(a.category)) byCat.set(a.category, [])
    byCat.get(a.category)!.push(a)
  }
  const cats = [...byCat.keys()].sort((a, b) => {
    const ia = CATEGORY_ORDER.indexOf(a), ib = CATEGORY_ORDER.indexOf(b)
    return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib) || a.localeCompare(b)
  })
  return cats.map((category, ci) => ({
    category,
    number: ci + 1,
    items: byCat.get(category)!.map((algo, ai) => ({ algo, index: `${ci + 1}.${ai + 1}` })),
  }))
}

export function indexOf(catalog: CatalogGroup[], id?: string): string | undefined {
  if (!id) return undefined
  for (const g of catalog) for (const it of g.items) if (it.algo.id === id) return it.index
  return undefined
}

export interface Complexity { best: string; avg: string; worst: string; space: string }

const SUP: Record<string, string> = { '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' }

/** One notation everywhere: lower-case n, whole-number exponents as
 *  superscripts (n², 2ⁿ), fractional ones left as written (n^1.585). */
export function prettyComplexity(c: string): string {
  return c
    .replace(/\bN\b/g, 'n')
    .replace(/\^\(?([nN])\)?(?![\w.])/g, 'ⁿ')
    .replace(/\^(\d+)(?![\d.])/g, (_, d: string) => d.split('').map(x => SUP[x]).join(''))
    .replace(/\s*\*\s*/g, '·')
    .trim()
}

export function complexityOf(algo?: Algorithm | null): Complexity {
  const tc = algo?.time_complexity ?? algo?.timeComplexity
  const space = prettyComplexity(algo?.space_complexity ?? algo?.spaceComplexity ?? '—')
  if (!tc) return { best: '—', avg: '—', worst: '—', space }
  if (typeof tc === 'string') { const t = prettyComplexity(tc); return { best: t, avg: t, worst: t, space } }
  return { best: prettyComplexity(tc.best || '—'), avg: prettyComplexity(tc.avg || '—'), worst: prettyComplexity(tc.worst || '—'), space }
}

/** Registry steps carry their own "1. " numbering; the UI numbers them itself. */
export function stripStepNumber(s: string): string {
  return s.replace(/^\s*\d+[.)]\s*/, '')
}

/** The tracer's generic fallback is "L13 [execute]: <python source>". That is
 *  Python text, so it must not be shown as the narrative of a C++ view. */
export function narrativeOf(step?: TraceStep | null): string | null {
  const d = step?.description?.trim()
  if (!d) return null
  if (/^L\d+(\s*\[[^\]]+\])?:\s/.test(d)) return null
  // "Updated matrix grid cell at L14: …" names a Python line; the reader may be in C++.
  return d.replace(/\s+at L\d+:/, ':')
}

/** The function a step runs in, as the reader knows it. `execute` is the
 *  tracer's harness around every algorithm, never a name to show. */
export function readerFunction(step?: TraceStep | null): string | null {
  const fn = step?.call_stack?.[step.call_stack.length - 1]?.func_name
  return fn && fn !== 'execute' ? fn : null
}

/** Resolves the source line to highlight in the chosen language. Returns
 *  undefined when that language has no mapping for this step, so the UI
 *  never highlights a guessed line. */
export function activeLineFor(step: TraceStep | null | undefined, lang: Lang, trace: Pick<Trace, 'line_map' | 'pseudo_line_map'> | null): number | undefined {
  if (!step?.line_no) return undefined
  if (lang === 'python') return step.line_no
  const map = (lang === 'pseudocode' ? trace?.pseudo_line_map : trace?.line_map) || {}
  const keys = Object.keys(map)
  if (keys.length === 0) return undefined
  const direct = map[String(step.line_no)]
  if (direct) return direct
  // Nearest earlier mapped line: an unmapped Python line usually continues
  // the statement above it (a wrapped expression, an else branch).
  const nums = keys.map(Number).filter(n => n <= step.line_no!).sort((a, b) => b - a)
  return nums.length ? map[String(nums[0])] : undefined
}

export function hasLineMap(lang: Lang, trace: Pick<Trace, 'line_map' | 'pseudo_line_map'> | null): boolean {
  if (lang === 'python') return true
  const map = lang === 'pseudocode' ? trace?.pseudo_line_map : trace?.line_map
  return Boolean(map && Object.keys(map).length)
}

export function sourceFor(trace: Trace | null, lang: Lang): string {
  if (!trace) return ''
  return lang === 'python' ? trace.code : lang === 'cpp' ? trace.cpp_code : trace.pseudocode
}

// ─── Offline fallback (backend unreachable) ──────────────────────────────────

const GRAPH_IDS = new Set(['kruskal', 'prim', 'dijkstra', 'bellman-ford', 'graph-coloring', 'hamiltonian-cycle', 'clique-problem', 'independent-set', 'vertex-cover', 'tsp'])
const ONE_D_DP = new Set(['coin-change', 'longest-increasing-subsequence', 'max-sum-non-adjacent', 'unbounded-knapsack'])

/** Ported entries draw lists, trees, grids… that only the tracer can build, so
 *  offline they show their real input as a readout, never a stand-in array. */
const isPorted = (algo: Algorithm) => !(algo.id in DEFAULT_INPUTS) && algo.default_input !== undefined

export function offlineDataType(algo: Algorithm): string {
  const { id, category: cat } = algo
  if (isPorted(algo)) return 'input'
  if (id === 'heap-sort') return 'heap_tree'
  if (id === 'segment-tree') return 'segment_tree'
  if (id === 'fenwick-tree') return 'fenwick_tree'
  if (id === 'disjoint-set') return 'disjoint_set'
  if (id === 'karatsuba') return 'karatsuba_multiplication'
  if (id === 'strassen-matrix') return 'matrix_multiplication'
  if (cat === 'Computational Geometry' || id === 'quick-hull') return 'points'
  if (cat === 'Graphs' || cat === 'Maximum Flow' || GRAPH_IDS.has(id)) return 'graph'
  if (ONE_D_DP.has(id)) return '1d_array'
  if (cat === 'Dynamic Programming') return '2d_matrix'
  if (id === 'n-queens' || id === 'sudoku' || id === 'rat-in-a-maze') return '2d_matrix'
  return '1d_array'
}

export function offlineArrayState(algo: Algorithm): any {
  const { id } = algo
  if (isPorted(algo)) return algo.default_input
  const raw = DEFAULT_INPUTS[id]
  const type = offlineDataType(algo)

  if (id === 'disjoint-set') return [0, 1, 2, 3, 4]
  if (id === 'karatsuba') return { num1: raw?.x ?? 1234, num2: raw?.y ?? 5678 }
  if (id === 'strassen-matrix') return { matrix_A: raw?.A, matrix_B: raw?.B, result: [[0, 0], [0, 0]] }
  if (type === 'points') return { points: raw?.points ?? [[0, 0], [4, 4], [0, 4], [4, 0]], hull: [] }
  if (type === 'graph') {
    let edges: Record<string, Record<string, number>> = raw?.graph ?? {}
    if (!raw?.graph && Array.isArray(raw?.edges)) {
      edges = {}
      for (const e of raw.edges) {
        edges[e.u] = { ...(edges[e.u] || {}), [e.v]: e.w }
      }
    }
    return { edges, visited: [], path: [], result: [] }
  }
  if (type === '2d_matrix') {
    const grid = raw?.grid ?? raw?.board
    if (Array.isArray(grid)) return grid
    return null
  }
  // 1D: the input array itself, never a DP placeholder table.
  if (Array.isArray(raw) && !Array.isArray(raw[0])) return raw
  if (Array.isArray(raw?.arr)) return raw.arr
  if (id === 'coin-change') return Array(((raw?.amount ?? 11) as number) + 1).fill(0)
  if (Array.isArray(raw?.val)) return raw.val
  return FALLBACK_ARRAY
}

export function offlineTrace(algo: Algorithm): Trace {
  return {
    code: algo.code || algo.python_code || '',
    cpp_code: algo.cpp_code || '',
    pseudocode: algo.pseudocode || '',
    line_map: algo.line_map || {},
    pseudo_line_map: algo.pseudo_line_map || {},
    offline: true,
    steps: [{
      step_index: 0,
      data_type: offlineDataType(algo),
      array_state: offlineArrayState(algo),
      pointers: {},
      comparisons: 0,
      swaps: 0,
      description: isPorted(algo)
        ? 'The backend is unreachable, so only the input is shown.'
        : 'The backend is unreachable, so only the starting state is shown.',
      line_no: undefined,
      call_stack: [],
    }],
  }
}

// ─── Value formatting ────────────────────────────────────────────────────────

export function formatValue(v: any, depth = 0): string {
  if (v === null || v === undefined) return 'None'
  if (v === 999999) return '∞'
  if (v === -999999) return '−∞'
  if (typeof v === 'boolean') return v ? 'True' : 'False'
  if (typeof v === 'number') return Number.isInteger(v) ? String(v) : String(Math.round(v * 1000) / 1000)
  if (typeof v === 'string') return `"${v}"`
  if (Array.isArray(v)) {
    if (depth > 1) return `[…${v.length}]`
    const shown = v.slice(0, 10).map(x => formatValue(x, depth + 1))
    return `[${shown.join(', ')}${v.length > 10 ? `, … ${v.length - 10} more` : ''}]`
  }
  if (typeof v === 'object') {
    const entries = Object.entries(v)
    if (depth > 1) return `{…${entries.length}}`
    const shown = entries.slice(0, 6).map(([k, x]) => `${k}: ${formatValue(x, depth + 1)}`)
    return `{${shown.join(', ')}${entries.length > 6 ? `, … ${entries.length - 6} more` : ''}}`
  }
  return String(v)
}

export function topLocals(step?: TraceStep | null): Record<string, any> {
  const cs = step?.call_stack
  return cs && cs.length ? cs[cs.length - 1]?.locals || {} : {}
}

export function rootLocals(step?: TraceStep | null): Record<string, any> {
  const cs = step?.call_stack
  return cs && cs.length ? cs[0]?.locals || {} : {}
}

// ─── Where the code comes from ───────────────────────────────────────────────

export const REPO_URL = 'https://github.com/mihrub/Data-Structures-and-Algorithms'

/** The repository file an algorithm's C++ comes from, or null when the
 *  repository has none (AlgoBench wrote that C++ itself). */
export function repoPath(algo: Algorithm): string | null {
  if (algo.source && algo.source !== 'AlgoBench') return algo.source
  const m = /Source: mihrub\/Data-Structures-and-Algorithms\/(.+?)\s*$/m.exec(algo.cpp_code || '')
  return m ? m[1].trim() : null
}
