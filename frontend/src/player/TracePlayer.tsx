import { useMemo, useState } from 'react'
import type { TraceStep } from '../lib/algo'
import { narrativeOf } from '../lib/algo'
import { CaptionContext, type CaptionSlots } from './viz/common'
import ArrayView from './viz/ArrayView'
import MatrixView from './viz/MatrixView'
import GraphView from './viz/GraphView'
import PointsView from './viz/PointsView'
import { HeapView, SegmentTreeView, FenwickView, DisjointSetView, TrieView } from './viz/TreeViews'
import { StrassenView, KaratsubaView, ObjectView } from './viz/WorkspaceViews'
import { LinkedListView, linkedListOrder, ExtrasRows } from './viz/StructViews'
import { BinaryTreeView } from './viz/TreeView'
import { ContainersView, HashTableView, GridView } from './viz/ContainerViews'

interface Props {
  steps: TraceStep[]
  currentStepIdx: number
  algoId?: string
  /** The live source line in the language being read, used when a step has no sentence of its own. */
  fallbackLine?: string
  /** Running totals in the caption. Compare mode has its own table for them. */
  showCounts?: boolean
}

const PRIORITY = [
  'linked_list', 'binary_tree', 'hash_table', 'containers', 'grid',
  'matrix_multiplication', 'karatsuba_multiplication', 'heap_tree', 'segment_tree', 'fenwick_tree',
  'disjoint_set', 'points', 'graph', '2d_matrix', '1d_array',
]

/** Algorithms whose phases each deserve their own view (KMP builds the lps
 *  array, then matches on the text grid). Everything else keeps one view. */
const PHASED = new Set(['kmp-string-matching'])

/** Views that draw their own output rows; for the rest the player draws them. */
const SELF_EXTRAS = new Set(['linked_list', 'binary_tree', 'containers', 'hash_table', 'grid'])

const norm = (t?: string) => (t === 'tree' ? 'heap_tree' : t === 'convex_hull' ? 'points' : t)

/** The view a trace is drawn in: its most frequent structural type. Short
 *  warm-ups of another type (the weights list before a knapsack table, the
 *  graph before Floyd-Warshall's matrix) and alternating helper states never
 *  flip the stage to a different picture. */
function primaryType(steps: TraceStep[]): string {
  const count = new Map<string, number>()
  for (const s of steps) {
    const t = norm(s.data_type)
    if (!t || t === 'object' || s.array_state == null) continue
    count.set(t, (count.get(t) || 0) + 1)
  }
  if (count.size === 0) return steps.some(s => s.data_type === 'object') ? 'object' : '1d_array'
  return [...count.entries()].sort((a, b) => b[1] - a[1] || PRIORITY.indexOf(a[0]) - PRIORITY.indexOf(b[0]))[0][0]
}

interface Resolved { type: string; state: any }

function resolveStates(steps: TraceStep[], algoId?: string): Resolved[] {
  // The trie lives in a plain dict, which the tracer reports as 'object'.
  if (algoId === 'trie') {
    let last: any = {}
    return steps.map(s => {
      if (s.array_state && typeof s.array_state === 'object' && !Array.isArray(s.array_state)) last = s.array_state
      return { type: 'trie', state: last }
    })
  }
  const primary = primaryType(steps)
  const phased = algoId ? PHASED.has(algoId) : false
  const firstOf: Record<string, any> = {}
  for (const s of steps) {
    const t = norm(s.data_type)
    if (t && t !== 'object' && s.array_state != null && !(t in firstOf)) firstOf[t] = s.array_state
  }
  const latest: Record<string, any> = {}
  let lastType = primary
  // A helper frame can expose a smaller graph (SCC's transposed copy, an empty
  // stub): keep drawing the richest graph seen so far, with this step's marks.
  let richGraph: any = null
  const graphSize = (g: any) => {
    const e = g?.edges
    if (Array.isArray(e)) return e.length
    if (!e || typeof e !== 'object') return 0
    const keys = new Set(Object.keys(e))
    for (const u in e) for (const v in (e[u] || {})) keys.add(v)
    return keys.size
  }
  return steps.map(s => {
    const t = norm(s.data_type)
    const real = t && t !== 'object' && s.array_state != null
    if (real && t === 'graph') {
      if (!richGraph || graphSize(s.array_state) >= graphSize(richGraph)) richGraph = s.array_state
      else s = { ...s, array_state: { ...richGraph, visited: s.array_state.visited ?? richGraph.visited, path: s.array_state.path ?? richGraph.path, result: s.array_state.result ?? richGraph.result } }
    }
    if (real) latest[t!] = s.array_state
    let type = primary
    if (phased && real) type = t!
    else if (phased) type = lastType
    if (primary === 'object' && !real) return { type: 'object', state: s.array_state }
    lastType = type
    return { type, state: latest[type] ?? firstOf[type] ?? s.array_state }
  })
}

// Gives each 1D element an identity that follows its value across steps, so
// a swap slides two cells instead of relabelling them in place.
function stableKeys(resolved: Resolved[]): (number[] | null)[] {
  const out: (number[] | null)[] = []
  let prevArr: any[] | null = null
  let prevIds: number[] | null = null
  let next = 0
  for (const r of resolved) {
    const arr = r.type === '1d_array' && Array.isArray(r.state) && r.state.every((v: any) => typeof v !== 'object') ? r.state : null
    if (!arr) { out.push(null); prevArr = null; prevIds = null; continue }
    if (!prevArr || !prevIds || prevArr.length !== arr.length) {
      const ids = arr.map(() => next++)
      out.push(ids); prevArr = arr; prevIds = ids; continue
    }
    const used = new Array(prevArr.length).fill(false)
    const ids = new Array(arr.length).fill(-1)
    for (let j = 0; j < arr.length; j++) if (prevArr[j] === arr[j]) { ids[j] = prevIds[j]; used[j] = true }
    for (let j = 0; j < arr.length; j++) {
      if (ids[j] !== -1) continue
      const m = prevArr.findIndex((v, k) => !used[k] && v === arr[j])
      if (m !== -1) { ids[j] = prevIds[m]; used[m] = true } else ids[j] = next++
    }
    out.push(ids); prevArr = arr; prevIds = ids
  }
  return out
}

export default function TracePlayer({ steps, currentStepIdx, algoId, fallbackLine, showCounts = true }: Props) {
  const resolved = useMemo(() => resolveStates(steps, algoId), [steps, algoId])
  const keys = useMemo(() => stableKeys(resolved), [resolved])
  const [lead, setLead] = useState<HTMLElement | null>(null)
  const [facts, setFacts] = useState<HTMLElement | null>(null)
  const slots = useMemo<CaptionSlots>(() => ({ lead, facts }), [lead, facts])
  // Whole-trace layout for views whose boxes must not jump between steps.
  const llOrder = useMemo(() => linkedListOrder(resolved.filter(r => r.type === 'linked_list').map(r => r.state)), [resolved])
  const idx = Math.max(0, Math.min(currentStepIdx, steps.length - 1))
  const step = steps[idx]
  if (!step) return null

  return (
    <div className="flex h-full w-full flex-col">
      <StageCaption step={step} fallbackLine={fallbackLine} showCounts={showCounts} leadRef={setLead} factsRef={setFacts} />
      <CaptionContext.Provider value={slots}>
        <div className="relative min-h-0 flex-1" data-stage>{renderView(resolved, keys, steps, idx, algoId, llOrder)}</div>
        {!SELF_EXTRAS.has(resolved[idx]?.type) && (step.extras?.length || resolved[idx]?.state?.extras?.length) ? (
          <div className="shrink-0 border-t border-rule bg-sheet/70 py-2"><ExtrasRows extras={step.extras ?? resolved[idx].state.extras} /></div>
        ) : null}
      </CaptionContext.Provider>
    </div>
  )
}

/** One strip above the stage that says what this step did. The view's own
 *  headline wins (it describes the picture); otherwise the tracer's sentence;
 *  otherwise the line being run. The second row holds the view's facts and
 *  the running totals. Fixed height, so the drawing never jumps. */
function StageCaption({ step, fallbackLine, showCounts, leadRef, factsRef }: {
  step: TraceStep; fallbackLine?: string; showCounts: boolean
  leadRef: (el: HTMLElement | null) => void; factsRef: (el: HTMLElement | null) => void
}) {
  const narrative = narrativeOf(step)
  const cmp = step.comparisons ?? 0
  const wr = step.swaps ?? 0
  return (
    <div className="shrink-0 border-b-[1.5px] border-rule bg-surface px-4 py-2 sm:px-5" aria-live="polite">
      <p className="h-[22px] truncate text-[15.5px] font-semibold leading-[22px] text-ink" title={narrative ?? fallbackLine}>
        <span ref={leadRef} className="peer" />
        {narrative ? (
          <span className="peer-[:not(:empty)]:hidden">{narrative}</span>
        ) : fallbackLine ? (
          <span className="peer-[:not(:empty)]:hidden"><span className="font-sans font-normal text-pencil">Running </span><code className="font-mono text-[14.5px]">{fallbackLine}</code></span>
        ) : null}
      </p>
      <div className="mt-0.5 flex h-[19px] items-center gap-x-4 font-mono text-[13px] leading-[19px] text-pencil">
        <span ref={factsRef} className="flex min-w-0 flex-1 items-center gap-x-3 overflow-hidden whitespace-nowrap [mask-image:linear-gradient(to_right,black_calc(100%-28px),transparent)]" />
        {showCounts && (
          <span className="shrink-0">
            <b className="font-bold text-ink">{cmp}</b> {cmp === 1 ? 'comparison' : 'comparisons'} · <b className="font-bold text-ink">{wr}</b> {wr === 1 ? 'write' : 'writes'}
          </span>
        )}
      </div>
    </div>
  )
}

function renderView(resolved: Resolved[], keys: (number[] | null)[], steps: TraceStep[], idx: number, algoId: string | undefined, llOrder: number[]) {
  const step = steps[idx]
  const { type, state } = resolved[idx]
  const prev = idx > 0 && resolved[idx - 1].type === type ? resolved[idx - 1].state : null
  const common = { step, stepIdx: idx }

  if (state == null) {
    return <div className="grid h-full place-items-center px-6 text-center text-pencil">Nothing to draw for this step.</div>
  }

  switch (type) {
    case 'linked_list': return <LinkedListView data={state} prevData={prev} order={llOrder} stepIdx={idx} />
    case 'binary_tree': return <BinaryTreeView data={state} prevData={prev} stepIdx={idx} />
    case 'containers': return <ContainersView data={state} prevData={prev} />
    case 'hash_table': return <HashTableView data={state} prevData={prev} stepIdx={idx} />
    case 'grid': return <GridView data={state} pointers={step.pointers || {}} stepIdx={idx} />
    case 'trie': return <TrieView data={state} {...common} />
    case 'matrix_multiplication': return <StrassenView data={state} />
    case 'karatsuba_multiplication': return <KaratsubaView data={state} />
    case 'heap_tree': return Array.isArray(state) ? <HeapView arr={state} prevArr={prev} {...common} /> : null
    case 'segment_tree': return Array.isArray(state) ? <SegmentTreeView arr={state} prevArr={prev} {...common} /> : null
    case 'fenwick_tree': return Array.isArray(state) ? <FenwickView arr={state} prevArr={prev} {...common} /> : null
    case 'disjoint_set': return Array.isArray(state) ? <DisjointSetView arr={state} prevArr={prev} {...common} /> : null
    case 'points': return <PointsView data={state} allSteps={steps} algoId={algoId} {...common} />
    case 'graph': return <GraphView data={state} {...common} />
    case '2d_matrix':
      return Array.isArray(state) && Array.isArray(state[0])
        ? <MatrixView matrix={state} prevMatrix={Array.isArray(prev) ? prev : null} algoId={algoId} {...common} />
        : <ObjectView data={state} />
    case '1d_array':
      return Array.isArray(state)
        ? <ArrayView arr={state} prevArr={Array.isArray(prev) ? prev : null} keyIds={keys[idx]} {...common} />
        : <ObjectView data={state} />
    default:
      return <ObjectView data={state} />
  }
}
