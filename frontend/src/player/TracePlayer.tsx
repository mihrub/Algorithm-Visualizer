import { motion } from 'framer-motion'
import { useMemo } from 'react'

interface TraceStep {
  step_index: number
  array_state: any
  data_type?: string
  pointers: Record<string, any>
  comparisons: number
  swaps: number
  description: string
  line_no?: number
  call_stack?: any[]
}

interface TracePlayerProps {
  steps: TraceStep[]
  currentStepIdx: number
  onStepChange: (idx: number) => void
  isPlaying: boolean
  onPlayPause: () => void
  speed: number
}

// Assigns each 1D-array element a stable identity that follows its value
// across steps, instead of the flat array index. Without this, keying cells
// by index means a swap just edits two cells' text in place — framer-motion's
// `layout` animation has nothing to actually move, so swaps never slide.
// With stable ids, the element that moves keeps its key, so `layout` sees a
// real position change and animates it.
function computeStableArrayKeys(steps: TraceStep[]): number[][] {
  const table: number[][] = []
  let prevArr: number[] | null = null
  let prevIds: number[] | null = null
  let nextId = 0

  for (const s of steps) {
    const arr = Array.isArray(s?.array_state) && s.array_state.every((v: any) => typeof v === 'number')
      ? (s.array_state as number[])
      : null

    if (!arr) {
      table.push([])
      prevArr = null
      prevIds = null
      continue
    }

    if (!prevArr || !prevIds || prevArr.length !== arr.length) {
      const ids = arr.map(() => nextId++)
      table.push(ids)
      prevArr = arr
      prevIds = ids
      continue
    }

    const used = new Array(prevArr.length).fill(false)
    const ids = new Array(arr.length).fill(-1)

    // Pass 1: positions whose value didn't change keep their existing id.
    for (let j = 0; j < arr.length; j++) {
      if (prevArr[j] === arr[j]) {
        ids[j] = prevIds[j]
        used[j] = true
      }
    }
    // Pass 2: everything else — follow the value to wherever it moved.
    for (let j = 0; j < arr.length; j++) {
      if (ids[j] !== -1) continue
      let matchIdx = -1
      for (let k = 0; k < prevArr.length; k++) {
        if (!used[k] && prevArr[k] === arr[j]) { matchIdx = k; break }
      }
      if (matchIdx !== -1) {
        ids[j] = prevIds[matchIdx]
        used[matchIdx] = true
      } else {
        ids[j] = nextId++
      }
    }

    table.push(ids)
    prevArr = arr
    prevIds = ids
  }

  return table
}

export default function TracePlayer({ steps, currentStepIdx }: TracePlayerProps) {
  const stableKeysByStep = useMemo(() => computeStableArrayKeys(steps), [steps])
  const step = steps[currentStepIdx] || null

  if (!step) return null

  // Extract custom string & item labels for 2D Dynamic Programming matrices (inspired by algorithm-visualizer Matrix2DTracer)
  const getDPHeaders = (matrix: any[][]) => {
    const rootLocals = step?.call_stack?.length ? step.call_stack[0]?.locals || {} : {}
    const topLocals = step?.call_stack?.length ? step.call_stack[step.call_stack.length - 1]?.locals || {} : {}

    const s1 = rootLocals.s1 || topLocals.s1 || rootLocals.word1 || topLocals.word1 || rootLocals.text || topLocals.text
    const s2 = rootLocals.s2 || topLocals.s2 || rootLocals.word2 || topLocals.word2 || rootLocals.pattern || topLocals.pattern
    const wt = rootLocals.wt || topLocals.wt
    const coins = rootLocals.coins || topLocals.coins
    const graph = rootLocals.graph || topLocals.graph || (step?.array_state && typeof step.array_state === 'object' && step.array_state.graph)

    const numRows = matrix.length
    const numCols = matrix[0] ? matrix[0].length : 0

    let rowLabels: string[] = []
    let colLabels: string[] = []

    if (typeof s1 === 'string' && s1.length === numRows - 1) {
      rowLabels = ['Ø', ...s1.split('')]
    } else if (typeof s1 === 'string' && s1.length === numRows) {
      rowLabels = s1.split('')
    } else if (Array.isArray(wt) && wt.length === numRows - 1) {
      rowLabels = ['Ø', ...wt.map(w => `w=${w}`)]
    } else if (Array.isArray(wt) && wt.length === numRows) {
      rowLabels = wt.map(w => `w=${w}`)
    } else if (Array.isArray(coins) && coins.length === numRows) {
      rowLabels = coins.map(c => `c=${c}`)
    } else if (graph && typeof graph === 'object' && Object.keys(graph).length === numRows) {
      rowLabels = Object.keys(graph)
    } else {
      rowLabels = Array.from({ length: numRows }, (_, r) => String(r))
    }

    if (typeof s2 === 'string' && s2.length === numCols - 1) {
      colLabels = ['Ø', ...s2.split('')]
    } else if (typeof s2 === 'string' && s2.length === numCols) {
      colLabels = s2.split('')
    } else if (graph && typeof graph === 'object' && Object.keys(graph).length === numCols) {
      colLabels = Object.keys(graph)
    } else {
      colLabels = Array.from({ length: numCols }, (_, c) => String(c))
    }

    return { rowLabels, colLabels }
  }

  const render1DArrayBoxes = (overrideArr?: number[]) => {
    const arr = (overrideArr || step.array_state) as number[]
    if (!arr || !Array.isArray(arr)) return null
    const ptrs = step.pointers || {}
    // Stable per-element identity so swapped values slide to their new slot
    // instead of just having their label edited in place. Only meaningful
    // for the live step (overrideArr is a frozen "initial state" snapshot
    // that never actually reorders, so index keys are fine there).
    const keyIds = overrideArr ? null : stableKeysByStep[currentStepIdx]

    // Extract D&C ranges
    const low = ptrs.low ?? ptrs.l
    const high = ptrs.high ?? ptrs.r
    const mid = ptrs.mid ?? ptrs.m
    const pivot = ptrs.pivot ?? ptrs.pi
    const kPtr = ptrs.k

    // Callstack depth & active function checks
    const depth = step.call_stack?.length || 1
    const activeFn = step.call_stack?.[step.call_stack.length - 1]?.func_name || ''
    const isMergePhase = activeFn.toLowerCase().includes('merge') || (typeof kPtr === 'number')

    const isDCRange = (ptrs.low !== undefined || ptrs.l !== undefined || ptrs.mid !== undefined || ptrs.pivot !== undefined || isMergePhase)
    const hasRange = typeof low === 'number' && typeof high === 'number' && isDCRange
    const hasDivide = hasRange && typeof mid === 'number' && mid >= low && mid < high

    return (
      <div className="flex flex-col items-center justify-center h-full w-full p-4 overflow-auto custom-scrollbar select-none gap-4">
        {/* Divide & Conquer Phase Header Banner */}
        {hasRange && (
          <motion.div 
            initial={{ opacity: 0, y: -8 }}
            animate={{ opacity: 1, y: 0 }}
            className={`flex items-center gap-2 px-3.5 py-1.5 rounded-lg border text-xs font-mono font-bold shadow-md ${
              isMergePhase 
                ? 'bg-teal-500/20 text-teal-300 border-teal-500/40 shadow-[0_0_12px_rgba(45,212,191,0.2)]'
                : (hasDivide 
                    ? 'bg-amber-500/20 text-amber-300 border-amber-500/40 shadow-[0_0_12px_rgba(245,158,11,0.2)]'
                    : 'bg-graphite border-token text-chalk-muted')
            }`}
          >
            {isMergePhase ? (
              <>
                <span className="text-sm">⚔️</span>
                <span>CONQUER & MERGE: Sub-arrays [{low}..{mid !== undefined ? mid : ' '}] + [{mid !== undefined ? mid + 1 : ' '}..{high}] ➔ [{low}..{high}]</span>
                {typeof kPtr === 'number' && (
                  <span className="px-1.5 py-0.5 bg-teal-500/30 text-teal-200 rounded text-[10px] ml-1">Merging k=[{kPtr}]</span>
                )}
              </>
            ) : hasDivide ? (
              <>
                <span className="text-sm">✂️</span>
                <span>DIVIDE STEP: Partitioning [{low}..{high}] at mid={mid} ➔ Left [{low}..{mid}] & Right [{mid+1}..{high}]</span>
              </>
            ) : (
              <>
                <span className="text-sm font-semibold">🔍</span>
                <span>Active Sub-array Scope: [{low}..{high}]</span>
              </>
            )}

            {depth > 1 && (
              <span className="ml-auto text-[10px] font-mono px-2 py-0.5 rounded bg-black/40 text-chalk-muted border border-white/10">
                Recursion Depth {depth - 1}
              </span>
            )}
          </motion.div>
        )}

        {/* Array Cards Container */}
        <div className="flex items-center gap-2.5 flex-wrap justify-center py-6 px-5 bg-graphite/40 border border-token rounded-xl shadow-lg max-w-full relative">
          {arr.map((val, idx) => {
            const isMid = mid === idx || pivot === idx
            const isLow = isDCRange && low === idx
            const isHigh = isDCRange && high === idx
            const isComparing = ptrs.left === idx || ptrs.right === idx || ptrs.min_idx === idx
            const isCurrent = ptrs.i === idx || ptrs.j === idx || ptrs.target === idx || ptrs.curr === idx || kPtr === idx || isComparing
            const isSwap = ptrs.swap === true && (isLow || isHigh || isMid || isCurrent)

            const isOutOfRange = hasRange && (idx < low || idx > high)
            const isLeftHalf = hasDivide && idx >= low && idx <= mid
            const isRightHalf = hasDivide && idx > mid && idx <= high

            const labels: string[] = []
            if (isDCRange) {
              if (low === idx) labels.push('LOW')
              if (mid === idx) labels.push('MID')
              else if (pivot === idx) labels.push('PIVOT')
              if (high === idx) labels.push('HIGH')
            }
            if (ptrs.min_idx === idx) labels.push('MIN')
            if (ptrs.left === idx && !labels.includes('LOW')) labels.push(ptrs.right !== undefined ? 'L' : 'LEFT')
            if (ptrs.right === idx && !labels.includes('HIGH')) labels.push(ptrs.left !== undefined ? 'R' : 'RIGHT')
            if (ptrs.i === idx && !labels.includes('LOW') && !labels.includes('L')) labels.push('i')
            if (ptrs.j === idx && !labels.includes('HIGH') && !labels.includes('R')) labels.push('j')
            if (kPtr === idx) labels.push('k (MERGE)')

            let cellBg = 'bg-graphite border-white/15 text-chalk'

            if (kPtr === idx && isMergePhase) {
              cellBg = 'bg-teal-500/35 border-teal-400 text-teal-200 font-bold shadow-[0_0_16px_rgba(45,212,191,0.5)] ring-2 ring-teal-400 animate-pulse scale-110 z-20'
            } else if (isMid) {
              cellBg = 'bg-teal-500/25 border-teal-400 text-teal-300 font-bold shadow-[0_0_12px_rgba(45,212,191,0.4)] ring-2 ring-teal-400/50 scale-105 z-10'
            } else if (isSwap) {
              cellBg = 'bg-coral-500/25 border-coral-400 text-coral-300 font-bold shadow-[0_0_12px_rgba(226,96,79,0.4)] ring-2 ring-coral-400/50 scale-105 z-10'
            } else if (isLeftHalf) {
              cellBg = 'bg-amber-500/20 border-amber-400/80 text-amber-300 font-bold shadow-[0_0_10px_rgba(232,162,61,0.25)]'
            } else if (isRightHalf) {
              cellBg = 'bg-purple-500/20 border-purple-400/80 text-purple-300 font-bold shadow-[0_0_10px_rgba(192,132,252,0.25)]'
            } else if (isLow || isCurrent) {
              cellBg = 'bg-amber-500/25 border-amber-400 text-amber-300 font-bold shadow-[0_0_10px_rgba(232,162,61,0.3)]'
            } else if (isHigh) {
              cellBg = 'bg-pink-500/25 border-pink-400 text-pink-300 font-bold'
            }

            // Visual divide separator gap right after mid element
            const isDivideBoundary = hasDivide && idx === mid

            return (
              <div key={keyIds?.[idx] ?? idx} className="flex items-center">
                <div
                  className={`flex flex-col items-center gap-1 transition-all duration-300 ${
                    isOutOfRange ? 'opacity-30 scale-95' : 'opacity-100'
                  }`}
                >
                  {/* Pointer Badges above cell */}
                  <div className="h-6 flex items-center justify-center font-mono text-[9px] font-bold gap-0.5 shrink-0">
                    {labels.map((lbl, i) => (
                      <span
                        key={i}
                        className={`px-1.5 py-0.5 rounded text-[9px] tracking-tight font-bold shadow-xs ${
                          lbl.includes('MERGE') ? 'bg-teal-500/30 text-teal-200 border border-teal-400 animate-pulse' :
                          lbl === 'MID' || lbl === 'PIVOT' ? 'bg-teal/20 text-teal border border-teal/40 animate-pulse' :
                          lbl === 'LOW' || lbl === 'L' || lbl === 'i' ? 'bg-amber/20 text-amber border border-amber/40' :
                          'bg-pink-500/20 text-pink-400 border border-pink-500/40'
                        }`}
                      >
                        {lbl}
                      </span>
                    ))}
                  </div>

                  {/* Cell Box */}
                  <motion.div
                    layout
                    transition={{ type: 'spring', stiffness: 350, damping: 25 }}
                    className={`w-12 h-12 rounded-lg border-2 flex items-center justify-center font-mono text-base transition-all duration-200 ${cellBg}`}
                  >
                    {val}
                  </motion.div>

                  {/* Index below cell */}
                  <span className="font-mono text-[10px] text-chalk-muted/70 font-semibold mt-0.5">
                    [{idx}]
                  </span>
                </div>

                {/* Divide Split Visual Line / Spacer between Left and Right sub-arrays */}
                {isDivideBoundary && (
                  <div className="flex flex-col items-center mx-2 h-16 justify-center">
                    <div className="w-0.5 h-10 bg-gradient-to-b from-amber-400/80 via-teal-400/80 to-purple-400/80 rounded-full shadow-[0_0_8px_rgba(45,212,191,0.6)] animate-pulse" />
                    <span className="font-mono text-[8px] font-bold text-teal-300 mt-1 uppercase tracking-tighter bg-black/50 px-1 rounded border border-teal-500/30">DIVIDE</span>
                  </div>
                )}
              </div>
            )
          })}
        </div>
      </div>
    )
  }




  const render2DMatrix = () => {
    const matrix = step.array_state as any[][]
    if (!matrix || !Array.isArray(matrix) || matrix.length === 0) return null

    const ptrs = step.pointers || {}
    const ptrRow = ptrs.row ?? ptrs.i ?? ptrs.left
    const ptrCol = ptrs.col ?? ptrs.j ?? ptrs.w ?? ptrs.c ?? ptrs.right

    const { rowLabels, colLabels } = getDPHeaders(matrix)
    const numCols = matrix[0] ? matrix[0].length : 0
    const isLarge = numCols > 18
    const cellClass = isLarge 
      ? 'w-7 h-7 min-w-[28px] min-h-[28px] text-[10px]' 
      : 'w-9 h-9 min-w-[36px] min-h-[36px] text-xs'

    return (
      <div className="flex flex-col items-center justify-start h-full w-full overflow-auto custom-scrollbar p-3 m-auto max-h-full">
        {/* Column Header Labels */}
        <div className="flex gap-1 mb-1">
          <div className={`${cellClass} shrink-0`} />
          {Array.from({ length: numCols }).map((_, cIdx) => {
            const isColActive = ptrCol === cIdx
            const labelText = colLabels[cIdx] !== undefined ? colLabels[cIdx] : String(cIdx)
            return (
              <div 
                key={cIdx} 
                className={`${cellClass} shrink-0 flex items-center justify-center font-mono font-semibold transition-colors ${
                  isColActive ? 'text-amber font-bold' : 'text-chalk-muted/60'
                }`}
                title={`Col ${cIdx}: ${labelText}`}
              >
                {labelText}
              </div>
            )
          })}
        </div>

        {/* Matrix Rows */}
        {matrix.map((row, rIdx) => {
          const isRowActive = ptrRow === rIdx
          const rowLabelText = rowLabels[rIdx] !== undefined ? rowLabels[rIdx] : String(rIdx)
          return (
            <div key={rIdx} className="flex gap-1 mb-1">
              {/* Row Header Label */}
              <div 
                className={`${cellClass} shrink-0 flex items-center justify-center font-mono font-semibold transition-colors ${
                  isRowActive ? 'text-amber font-bold' : 'text-chalk-muted/60'
                }`}
                title={`Row ${rIdx}: ${rowLabelText}`}
              >
                {rowLabelText}
              </div>

              {/* Matrix Cells */}
              {row.map((val, cIdx) => {
                let isActive = false
                if (ptrRow === rIdx && ptrCol === cIdx) {
                  isActive = true
                }
                for (const p of Object.values(ptrs)) {
                  if (Array.isArray(p) && p.length === 2 && p[0] === rIdx && p[1] === cIdx) isActive = true
                  if (typeof p === 'string' && p === `${rIdx},${cIdx}`) isActive = true
                }
                
                const displayVal = typeof val === 'boolean' ? (val ? 'T' : 'F') : (val !== null && val !== undefined ? String(val) : '')
                const isTrue = val === true || (typeof val === 'number' && val > 0)

                let bgStyle = 'bg-graphite border-white/10 text-chalk'
                if (isActive) {
                  bgStyle = 'bg-amber/30 border-amber text-amber font-bold shadow-[0_0_10px_rgba(232,162,61,0.5)] ring-2 ring-amber/50 scale-105 z-10'
                } else if (isTrue) {
                  bgStyle = 'bg-emerald-500/20 border-emerald-500/40 text-emerald-300 font-bold'
                } else if (val === false) {
                  bgStyle = 'bg-graphite/80 border-white/10 text-chalk-muted/60'
                }

                return (
                  <div 
                    key={cIdx}
                    className={`${cellClass} shrink-0 flex items-center justify-center font-mono rounded border transition-all duration-200 ${bgStyle}`}
                  >
                    {displayVal}
                  </div>
                )
              })}
            </div>
          )
        })}
      </div>
    )
  }

  const renderObject = () => {
    const obj = step.array_state
    if (!obj || typeof obj !== 'object') return null
    return (
      <div className="flex flex-col items-center justify-center h-full w-full overflow-auto p-4">
        <div className="bg-panel border border-token rounded-lg p-4 max-w-md w-full shadow-lg">
          <h4 className="text-xs font-mono text-amber uppercase tracking-wider mb-2">State Variables</h4>
          <pre className="text-xs font-mono text-chalk whitespace-pre-wrap bg-graphite p-3 rounded border border-white/5">
            {JSON.stringify(obj, null, 2)}
          </pre>
        </div>
      </div>
    )
  }

  const renderGraph = () => {
    const graphData = activeArrayState || step.array_state || {}
    const nodes = graphData.nodes || {}
    const edges = graphData.edges || {}
    const mst = graphData.mst || []
    const resultList = graphData.result || []

    // Helper to get array of [targetNodeStr, weight] for edges[u]
    const getEdgeTargets = (u: string): Array<[string, any]> => {
      const neighborVal = edges[u]
      if (!neighborVal) return []
      if (Array.isArray(neighborVal)) {
        return neighborVal.map(v => [String(v), 1])
      }
      if (typeof neighborVal === 'object') {
        return Object.entries(neighborVal).map(([v, w]) => [String(v), w])
      }
      return []
    }

    // Detect if graph is unweighted (all edge weights are 1)
    let isUnweighted = true
    for (const u in edges) {
      for (const [, w] of getEdgeTargets(u)) {
        if (w !== 1) { isUnweighted = false; break }
      }
      if (!isUnweighted) break
    }
    
    const nodeKeys = Object.keys(nodes)
    if (nodeKeys.length === 0 && Object.keys(edges).length > 0) {
      const tempNodes = new Set<string>()
      for (const u in edges) {
        tempNodes.add(String(u))
        for (const [v] of getEdgeTargets(u)) {
          tempNodes.add(v)
        }
      }
      for (const n of tempNodes) nodeKeys.push(n)
    }

    const n = nodeKeys.length
    const center = { x: 260, y: 150 }
    
    // Dynamically calculate wide horizontal (rx) and vertical (ry) spread based on number of nodes
    const rx = Math.min(200, Math.max(140, 110 + n * 14))
    const ry = Math.min(115, Math.max(85, 70 + n * 7))
    
    const nodePositions: Record<string, {x: number, y: number}> = {}
    nodeKeys.forEach((key, i) => {
      const angle = (i / n) * 2 * Math.PI - Math.PI / 2
      nodePositions[key] = {
        x: center.x + rx * Math.cos(angle),
        y: center.y + ry * Math.sin(angle)
      }
    })

    // Extract visited and active stack sets for state transitions
    const locals = step.call_stack?.length ? step.call_stack[step.call_stack.length - 1]?.locals || {} : {}
    const visitedSet = new Set<string>()
    const stackSet = new Set<string>()

    if (Array.isArray(locals.visited)) {
      locals.visited.forEach((v: any) => visitedSet.add(String(v)))
    } else if (typeof locals.visited === 'object' && locals.visited !== null) {
      Object.keys(locals.visited).forEach(v => visitedSet.add(v))
    }
    if (Array.isArray(graphData.visited)) {
      graphData.visited.forEach((v: any) => visitedSet.add(String(v)))
    }

    if (Array.isArray(locals.path)) {
      locals.path.forEach((v: any) => stackSet.add(String(v)))
    }
    if (Array.isArray(locals.stack)) {
      locals.stack.forEach((v: any) => stackSet.add(String(v)))
    }
    if (Array.isArray(locals.q) || Array.isArray(locals.queue)) {
      const qArr = Array.isArray(locals.q) ? locals.q : locals.queue
      qArr.forEach((v: any) => stackSet.add(String(v)))
    }
    // Also track result list for traversal order display
    if (Array.isArray(locals.result)) {
      locals.result.forEach((v: any) => stackSet.add(String(v)))
    }
    if (Array.isArray(resultList)) {
      resultList.forEach((v: any) => stackSet.add(String(v)))
    }

    const rootLocals = step.call_stack?.length ? step.call_stack[0]?.locals || {} : {}
    const paramsDict = (typeof rootLocals.params === 'object' && rootLocals.params) ? rootLocals.params : rootLocals

    const isDirected = Boolean(
      graphData.directed || 
      graphData.is_directed || 
      paramsDict.directed ||
      paramsDict.is_directed ||
      graphData.type === 'directed'
    )

    const edgeLines: any[] = []
    const edgeBadges: any[] = []
    const drawnEdges = new Set<string>()
    let edgeIndex = 0

    for (const u in edges) {
      for (const [v, weight] of getEdgeTargets(u)) {
        const edgeKey = isDirected ? `${u}->${v}` : (u < v ? `${u}-${v}` : `${v}-${u}`)
        if (drawnEdges.has(edgeKey)) continue
        drawnEdges.add(edgeKey)
        edgeIndex++
        
        const isMst = mst.some((e: any) => (e[0] == u && e[1] == v) || (e[0] == v && e[1] == u))
        const isComparing = (step.pointers?.u == u && step.pointers?.v == v) || (step.pointers?.u == v && step.pointers?.v == u)
        const isBothVisited = visitedSet.has(u) && visitedSet.has(v)
        const isBothBacktracked = isBothVisited && !stackSet.has(u) && !stackSet.has(v) && step.pointers?.u != u && step.pointers?.v != u

        let strokeColor = 'rgba(255,255,255,0.2)'
        let strokeDash = 'none'
        let strokeWidth = 1.5

        if (isComparing) {
          strokeColor = '#f59e0b'
          strokeWidth = 3.5
        } else if (isMst || isBothVisited) {
          if (isBothBacktracked) {
            strokeColor = '#a855f7' // Backtracked edge color
            strokeDash = '3 3'
            strokeWidth = 1.5
          } else {
            strokeColor = 'var(--signal-teal)' // Active visited edge
            strokeWidth = 2.5
          }
        }

        if (nodePositions[u] && nodePositions[v]) {
          const dx = nodePositions[v].x - nodePositions[u].x
          const dy = nodePositions[v].y - nodePositions[u].y
          const dist = Math.sqrt(dx * dx + dy * dy) || 1
          
          // Offset line start and end by nodeRadius (17px) so line never enters node circle or overlaps node text
          const nodeRadius = 17
          const startX = nodePositions[u].x + (dx / dist) * nodeRadius
          const startY = nodePositions[u].y + (dy / dist) * nodeRadius
          const targetX = nodePositions[v].x - (dx / dist) * nodeRadius
          const targetY = nodePositions[v].y - (dy / dist) * nodeRadius

          // Stagger weight label positions (32% vs 68%) so badges never crowd central line crossings
          const posFactor = (edgeIndex % 2 === 0) ? 0.32 : 0.68
          const posX = startX + (targetX - startX) * posFactor
          const posY = startY + (targetY - startY) * posFactor
          
          // Skip weight badge rendering for unweighted graphs
          const showWeightBadge = !isUnweighted
          const labelText = `${weight}`
          const badgeWidth = Math.max(22, String(weight).length * 8 + 10)

          const markerId = isComparing ? 'url(#arrow-amber)' : (isBothBacktracked ? 'url(#arrow-purple)' : (isBothVisited ? 'url(#arrow-teal)' : 'url(#arrow-default)'))

          // 1. Add edge line to Layer 1
          edgeLines.push(
            <line 
              key={`line-${edgeKey}`}
              x1={startX} y1={startY} 
              x2={targetX} y2={targetY} 
              stroke={strokeColor} 
              strokeWidth={strokeWidth}
              strokeDasharray={strokeDash}
              markerEnd={isDirected ? markerId : undefined}
              className="transition-all duration-500 ease-out hover:stroke-amber hover:stroke-[3.5px] cursor-pointer"
            >
              <title>{`Edge ${u} ${isDirected ? '→' : '↔'} ${v} (Weight: ${weight})`}</title>
            </line>
          )

          // 2. Add badge pill to Layer 2 (rendered on top of all lines) — only for weighted graphs
          if (showWeightBadge) {
            edgeBadges.push(
              <g key={`badge-${edgeKey}`} className="group cursor-pointer">
                <rect
                  x={posX - badgeWidth / 2}
                  y={posY - 8.5}
                  width={badgeWidth}
                  height="17"
                  fill="#0d1117"
                  stroke={isComparing ? '#f59e0b' : (isBothBacktracked ? '#a855f7' : (isBothVisited ? 'var(--signal-teal)' : 'rgba(255,255,255,0.25)'))}
                  strokeWidth={isComparing || isBothVisited ? "1.5" : "1"}
                  rx="4.5"
                  className="transition-colors duration-200 ease-out group-hover:stroke-amber group-hover:stroke-2 cursor-pointer"
                >
                  <title>{`Edge ${u} ${isDirected ? '→' : '↔'} ${v} (Weight: ${weight})`}</title>
                </rect>

                <text 
                  x={posX} 
                  y={posY + 3.5}
                  fill={isComparing ? '#f59e0b' : (isBothBacktracked ? '#e9d5ff' : (isBothVisited ? 'var(--signal-teal)' : 'var(--chalk)'))} 
                  fontSize="10" 
                  textAnchor="middle" 
                  fontFamily="monospace"
                  fontWeight="bold"
                  className="transition-all duration-500 ease-out pointer-events-none"
                >
                  {labelText}
                </text>
              </g>
            )
          }
        }
      }
    }

    const badgeText = isDirected ? 'Graph: Directed (u → v)' : 'Graph: Undirected (u ↔ v)'
    const badgeRectWidth = Math.max(160, badgeText.length * 7 + 16)
    
    // Check if any node in the graph is currently in a backtracked state
    const hasAnyBacktracked = nodeKeys.some(key => {
      const isCurrent = step.pointers?.u === key || step.pointers?.v === key || step.pointers?.current === key || step.pointers?.start === key || step.pointers?.node === key || step.pointers?.neighbor === key || step.pointers?.nbr === key
      const isVisited = visitedSet.has(key)
      return isVisited && stackSet.size > 0 && !stackSet.has(key) && !isCurrent
    })

    const colorMap = (locals.color && typeof locals.color === 'object') ? locals.color : ((rootLocals.color && typeof rootLocals.color === 'object') ? rootLocals.color : ((graphData && typeof graphData.color === 'object') ? graphData.color : {}))
    const hasAssignedColors = Object.values(colorMap).some((c: any) => typeof c === 'number' && c > 0)
    const COLOR_PALETTE = [
      { fill: 'rgba(6, 182, 212, 0.35)', stroke: '#06b6d4', text: '#22d3ee' },
      { fill: 'rgba(168, 85, 247, 0.35)', stroke: '#a855f7', text: '#c084fc' },
      { fill: 'rgba(16, 185, 129, 0.35)', stroke: '#10b981', text: '#34d399' },
      { fill: 'rgba(244, 63, 94, 0.35)', stroke: '#f43f5e', text: '#fb7185' },
      { fill: 'rgba(245, 158, 11, 0.35)', stroke: '#f59e0b', text: '#fbbf24' }
    ]

    const legendHeight = (hasAnyBacktracked && hasAssignedColors) ? 62 : ((hasAnyBacktracked || hasAssignedColors) ? 50 : 36)

    return (
      <div className="flex justify-center items-center h-full w-full p-2 relative">
        <svg viewBox="0 0 520 300" className="w-full h-full max-w-full max-h-full">
          {/* SVG Definitions for Arrowhead Markers */}
          <defs>
            <marker id="arrow-default" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
              <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="rgba(255,255,255,0.4)" />
            </marker>
            <marker id="arrow-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
              <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#2dd4bf" />
            </marker>
            <marker id="arrow-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
              <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#f59e0b" />
            </marker>
            <marker id="arrow-purple" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
              <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#a855f7" />
            </marker>
          </defs>

          {/* Graph Type Indicator Badge (Top-Left, Dynamic Width) */}
          <g transform="translate(15, 15)" className="font-mono text-[9px] font-bold">
            <rect x="0" y="0" width={badgeRectWidth} height="24" fill="#10141A" stroke="rgba(255,255,255,0.15)" rx="6" />
            <text x="12" y="15" fill={isDirected ? '#f59e0b' : '#2dd4bf'}>
              {badgeText}
            </text>
          </g>

          {/* Canvas Background Legend (Top-Right, Dynamic Items) */}
          <g transform="translate(385, 15)" className="font-mono text-[9px] font-bold select-none">
            <rect x="0" y="0" width="120" height={legendHeight} fill="#10141A" stroke="rgba(255,255,255,0.12)" rx="6" />
            
            <circle cx="12" cy="12" r="4" fill="var(--signal-teal)" />
            <text x="22" y="15" fill="var(--chalk-muted)">Visited</text>
            
            <circle cx="12" cy="25" r="4" fill="#f59e0b" />
            <text x="22" y="28" fill="#f59e0b">Active Node</text>

            {hasAnyBacktracked && (
              <>
                <circle cx="12" cy="38" r="4" fill="#a855f7" />
                <text x="22" y="41" fill="#a855f7">Backtracked</text>
              </>
            )}

            {hasAssignedColors && (
              <>
                <circle cx="12" cy={hasAnyBacktracked ? 50 : 38} r="4" fill="#06b6d4" />
                <text x="22" y={hasAnyBacktracked ? 53 : 41} fill="#06b6d4">Colored Vertex</text>
              </>
            )}
          </g>

          {/* Layer 1: All Edge Lines */}
          {edgeLines}

          {/* Layer 2: All Weight Badges */}
          {edgeBadges}

          {/* Nodes */}
          {nodeKeys.map(key => {
            const isCurrent = step.pointers?.u === key || step.pointers?.v === key || step.pointers?.current === key || step.pointers?.start === key || step.pointers?.node === key || step.pointers?.neighbor === key || step.pointers?.nbr === key
            const isVisited = visitedSet.has(key)
            const isBacktracked = hasAnyBacktracked && isVisited && stackSet.size > 0 && !stackSet.has(key) && !isCurrent
            const assignedColorVal = typeof colorMap[key] === 'number' && colorMap[key] > 0 ? colorMap[key] : undefined
            const assignedPalette = assignedColorVal !== undefined ? COLOR_PALETTE[(assignedColorVal - 1) % COLOR_PALETTE.length] : undefined

            let fillColor = 'var(--graphite)'
            let strokeColor = 'var(--chalk-muted)'
            let strokeWidth = 2
            let isGlowing = false

            if (isCurrent) {
              fillColor = 'rgba(245, 158, 11, 0.35)'
              strokeColor = '#f59e0b'
              strokeWidth = 3
              isGlowing = true
            } else if (isBacktracked) {
              fillColor = 'rgba(168, 85, 247, 0.25)' // Muted purple on backtrack
              strokeColor = '#a855f7'
              strokeWidth = 2.5
            } else if (assignedPalette) {
              fillColor = assignedPalette.fill
              strokeColor = assignedPalette.stroke
              strokeWidth = 2.5
            } else if (isVisited) {
              fillColor = 'rgba(45, 212, 191, 0.3)' // Emerald green on visit
              strokeColor = 'var(--signal-teal)'
              strokeWidth = 2.5
            }

            return (
              <g key={key} className="group cursor-pointer">
                {/* Stationary transparent hit target circle to prevent hover flickering */}
                <circle
                  cx={nodePositions[key].x}
                  cy={nodePositions[key].y}
                  r="22"
                  fill="transparent"
                  className="cursor-pointer"
                >
                  <title>{`Node ${key} (${isCurrent ? 'Active' : (isBacktracked ? 'Backtracked' : (assignedColorVal !== undefined ? `Color ${assignedColorVal}` : (isVisited ? 'Visited' : 'Unvisited')))})`}</title>
                </circle>

                {isGlowing && (
                  <circle
                    cx={nodePositions[key].x}
                    cy={nodePositions[key].y}
                    r="21"
                    fill="rgba(245, 158, 11, 0.15)"
                    stroke="#f59e0b"
                    strokeWidth="1.5"
                    className="animate-pulse pointer-events-none"
                  />
                )}
                <circle 
                  cx={nodePositions[key].x} 
                  cy={nodePositions[key].y} 
                  r="15" 
                  fill={fillColor} 
                  stroke={strokeColor} 
                  strokeWidth={strokeWidth}
                  style={{ transformOrigin: `${nodePositions[key].x}px ${nodePositions[key].y}px` }}
                  className="transition-transform duration-200 ease-out group-hover:scale-110 pointer-events-none"
                />
                {assignedColorVal !== undefined && (
                  <text
                    x={nodePositions[key].x}
                    y={nodePositions[key].y - 19}
                    fill={assignedPalette?.stroke || '#06b6d4'}
                    fontSize="9"
                    textAnchor="middle"
                    fontFamily="monospace"
                    fontWeight="bold"
                    className="pointer-events-none select-none"
                  >
                    C{assignedColorVal}
                  </text>
                )}
                <text 
                  x={nodePositions[key].x} 
                  y={nodePositions[key].y + 4} 
                  fill={isCurrent ? '#f59e0b' : (isBacktracked ? '#e9d5ff' : (assignedPalette ? assignedPalette.text : (isVisited ? 'var(--signal-teal)' : 'var(--chalk)')))} 
                  fontSize="11" 
                  textAnchor="middle" 
                  fontFamily="monospace"
                  fontWeight="bold"
                  className="pointer-events-none select-none"
                >
                  {key}
                </text>
              </g>
            )
          })}
        </svg>
      </div>
    )
  }

  const renderMatrixMultiplication = () => {
    const data = activeArrayState || step.array_state || {}
    const matA = (data.matrix_A && Array.isArray(data.matrix_A)) ? data.matrix_A : [[1, 2], [3, 4]]
    const matB = (data.matrix_B && Array.isArray(data.matrix_B)) ? data.matrix_B : [[5, 6], [7, 8]]
    const matC = (data.result && Array.isArray(data.result)) ? data.result : [[0, 0], [0, 0]]

    const p1 = data.p1 !== undefined && data.p1 !== null ? data.p1 : '?'
    const p2 = data.p2 !== undefined && data.p2 !== null ? data.p2 : '?'
    const p3 = data.p3 !== undefined && data.p3 !== null ? data.p3 : '?'
    const p4 = data.p4 !== undefined && data.p4 !== null ? data.p4 : '?'
    const p5 = data.p5 !== undefined && data.p5 !== null ? data.p5 : '?'
    const p6 = data.p6 !== undefined && data.p6 !== null ? data.p6 : '?'
    const p7 = data.p7 !== undefined && data.p7 !== null ? data.p7 : '?'

    return (
      <div className="flex flex-col items-center justify-center h-full w-full p-4 overflow-auto custom-scrollbar select-none gap-6">
        {/* Title Header */}
        <div className="flex items-center gap-2 px-4 py-1.5 rounded-lg border border-teal-500/30 bg-teal-500/10 text-teal-300 text-xs font-mono font-bold shadow-md">
          <span>📐</span>
          <span>STRASSEN'S MATRIX MULTIPLICATION: Matrix A (2×2) × Matrix B (2×2) ➔ Matrix C (2×2)</span>
        </div>

        {/* Dual Matrix A x B = C Visual Workspace */}
        <div className="flex items-center justify-center gap-4 flex-wrap bg-graphite/40 border border-token p-6 rounded-2xl shadow-xl max-w-full">
          {/* Matrix A */}
          <div className="flex flex-col items-center gap-2">
            <span className="font-mono text-xs font-bold text-amber tracking-wider">Matrix A</span>
            <div className="grid grid-cols-2 gap-1.5 p-2 bg-black/40 border border-amber/30 rounded-xl shadow-inner">
              {matA.map((row: any[], rIdx: number) =>
                row.map((val: any, cIdx: number) => (
                  <motion.div
                    key={`a-${rIdx}-${cIdx}`}
                    layout
                    className="w-12 h-12 rounded-lg border-2 border-amber-400/60 bg-amber-500/20 text-amber-200 font-mono text-base font-bold flex items-center justify-center shadow-md"
                  >
                    {val}
                  </motion.div>
                ))
              )}
            </div>
          </div>

          {/* Multiplication Symbol */}
          <div className="text-2xl font-mono font-bold text-teal-400 px-2 animate-pulse">
            ×
          </div>

          {/* Matrix B */}
          <div className="flex flex-col items-center gap-2">
            <span className="font-mono text-xs font-bold text-pink-400 tracking-wider">Matrix B</span>
            <div className="grid grid-cols-2 gap-1.5 p-2 bg-black/40 border border-pink-500/30 rounded-xl shadow-inner">
              {matB.map((row: any[], rIdx: number) =>
                row.map((val: any, cIdx: number) => (
                  <motion.div
                    key={`b-${rIdx}-${cIdx}`}
                    layout
                    className="w-12 h-12 rounded-lg border-2 border-pink-400/60 bg-pink-500/20 text-pink-200 font-mono text-base font-bold flex items-center justify-center shadow-md"
                  >
                    {val}
                  </motion.div>
                ))
              )}
            </div>
          </div>

          {/* Equals Symbol */}
          <div className="text-2xl font-mono font-bold text-chalk-muted px-2">
            =
          </div>

          {/* Result Matrix C */}
          <div className="flex flex-col items-center gap-2">
            <span className="font-mono text-xs font-bold text-teal-300 tracking-wider">Result Matrix C</span>
            <div className="grid grid-cols-2 gap-1.5 p-2 bg-black/40 border border-teal-500/40 rounded-xl shadow-inner">
              {matC.map((row: any[], rIdx: number) =>
                row.map((val: any, cIdx: number) => (
                  <motion.div
                    key={`c-${rIdx}-${cIdx}`}
                    layout
                    transition={{ type: 'spring', stiffness: 350, damping: 25 }}
                    className="w-12 h-12 rounded-lg border-2 border-teal-400 bg-teal-500/30 text-teal-100 font-mono text-base font-bold flex items-center justify-center shadow-[0_0_12px_rgba(45,212,191,0.3)]"
                  >
                    {val}
                  </motion.div>
                ))
              )}
            </div>
          </div>
        </div>

        {/* 7 Strassen Sub-Products LED Panel */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5 max-w-2xl w-full">
          {[
            { id: 'P1', formula: 'a(f - h)', val: p1, color: 'border-cyan-500/40 text-cyan-300' },
            { id: 'P2', formula: '(a + b)h', val: p2, color: 'border-blue-500/40 text-blue-300' },
            { id: 'P3', formula: '(c + d)e', val: p3, color: 'border-purple-500/40 text-purple-300' },
            { id: 'P4', formula: 'd(g - e)', val: p4, color: 'border-pink-500/40 text-pink-300' },
            { id: 'P5', formula: '(a + d)(e + h)', val: p5, color: 'border-amber-500/40 text-amber-300' },
            { id: 'P6', formula: '(b - d)(g + h)', val: p6, color: 'border-coral-500/40 text-coral-300' },
            { id: 'P7', formula: '(a - c)(e + f)', val: p7, color: 'border-emerald-500/40 text-emerald-300' },
          ].map(p => (
            <div key={p.id} className={`p-2.5 rounded-xl border bg-black/40 flex flex-col gap-0.5 ${p.color}`}>
              <div className="flex justify-between items-center font-mono text-[10px] font-bold opacity-80">
                <span>{p.id}</span>
                <span className="text-[9px] opacity-70">{p.formula}</span>
              </div>
              <div className="font-mono text-sm font-bold mt-0.5">{p.val}</div>
            </div>
          ))}
        </div>
      </div>
    )
  }

  const renderKaratsubaMultiplication = () => {
    const data = activeArrayState || step.array_state || {}
    const num1 = data.num1 !== undefined && data.num1 !== null ? data.num1 : 1234
    const num2 = data.num2 !== undefined && data.num2 !== null ? data.num2 : 5678

    const high1 = data.high1 !== undefined && data.high1 !== null ? data.high1 : '?'
    const low1 = data.low1 !== undefined && data.low1 !== null ? data.low1 : '?'
    const high2 = data.high2 !== undefined && data.high2 !== null ? data.high2 : '?'
    const low2 = data.low2 !== undefined && data.low2 !== null ? data.low2 : '?'

    const z0 = data.z0 !== undefined && data.z0 !== null ? data.z0 : '?'
    const z1 = data.z1 !== undefined && data.z1 !== null ? data.z1 : '?'
    const z2 = data.z2 !== undefined && data.z2 !== null ? data.z2 : '?'
    const res = data.res !== undefined && data.res !== null ? data.res : (typeof num1 === 'number' && typeof num2 === 'number' ? num1 * num2 : '?')

    return (
      <div className="flex flex-col items-center justify-center h-full w-full p-4 overflow-auto custom-scrollbar select-none gap-6">
        {/* Title Header */}
        <div className="flex items-center gap-2 px-4 py-1.5 rounded-lg border border-amber-500/30 bg-amber-500/10 text-amber-300 text-xs font-mono font-bold shadow-md">
          <span>⚡</span>
          <span>KARATSUBA FAST MULTIPLICATION: Number X ({num1}) × Number Y ({num2})</span>
        </div>

        {/* Dual Input Matrices/Blocks View */}
        <div className="flex items-center justify-center gap-6 flex-wrap bg-graphite/40 border border-token p-6 rounded-2xl shadow-xl max-w-full">
          {/* Number 1 Block */}
          <div className="flex flex-col items-center gap-2">
            <span className="font-mono text-xs font-bold text-amber tracking-wider">Number X = {num1}</span>
            <div className="flex gap-2 p-2 bg-black/40 border border-amber/30 rounded-xl">
              <div className="flex flex-col items-center">
                <span className="text-[9px] font-mono text-amber-400/80 mb-0.5">High1 (X₁)</span>
                <div className="w-14 h-12 rounded-lg border-2 border-amber-400 bg-amber-500/20 text-amber-200 font-mono text-base font-bold flex items-center justify-center">
                  {high1}
                </div>
              </div>
              <div className="flex flex-col items-center">
                <span className="text-[9px] font-mono text-amber-400/80 mb-0.5">Low1 (X₀)</span>
                <div className="w-14 h-12 rounded-lg border-2 border-amber-400/60 bg-amber-500/10 text-amber-300 font-mono text-base font-bold flex items-center justify-center">
                  {low1}
                </div>
              </div>
            </div>
          </div>

          {/* Multiplication Sign */}
          <div className="text-3xl font-mono font-bold text-teal-400 px-2 animate-pulse">
            ×
          </div>

          {/* Number 2 Block */}
          <div className="flex flex-col items-center gap-2">
            <span className="font-mono text-xs font-bold text-pink-400 tracking-wider">Number Y = {num2}</span>
            <div className="flex gap-2 p-2 bg-black/40 border border-pink-500/30 rounded-xl">
              <div className="flex flex-col items-center">
                <span className="text-[9px] font-mono text-pink-400/80 mb-0.5">High2 (Y₁)</span>
                <div className="w-14 h-12 rounded-lg border-2 border-pink-400 bg-pink-500/20 text-pink-200 font-mono text-base font-bold flex items-center justify-center">
                  {high2}
                </div>
              </div>
              <div className="flex flex-col items-center">
                <span className="text-[9px] font-mono text-pink-400/80 mb-0.5">Low2 (Y₀)</span>
                <div className="w-14 h-12 rounded-lg border-2 border-pink-400/60 bg-pink-500/10 text-pink-300 font-mono text-base font-bold flex items-center justify-center">
                  {low2}
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* 3 Karatsuba Sub-Products Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 max-w-2xl w-full">
          <div className="p-3.5 rounded-xl border border-cyan-500/40 bg-black/40 flex flex-col gap-1 shadow-md">
            <div className="font-mono text-xs font-bold text-cyan-300 flex justify-between">
              <span>z₀ (Low Product)</span>
              <span className="text-[10px] text-chalk-muted">X₀ × Y₀</span>
            </div>
            <div className="font-mono text-lg font-bold text-cyan-200 mt-1">{z0}</div>
          </div>

          <div className="p-3.5 rounded-xl border border-purple-500/40 bg-black/40 flex flex-col gap-1 shadow-md">
            <div className="font-mono text-xs font-bold text-purple-300 flex justify-between">
              <span>z₁ (Cross Product)</span>
              <span className="text-[10px] text-chalk-muted">(X₀+X₁)(Y₀+Y₁)</span>
            </div>
            <div className="font-mono text-lg font-bold text-purple-200 mt-1">{z1}</div>
          </div>

          <div className="p-3.5 rounded-xl border border-amber-500/40 bg-black/40 flex flex-col gap-1 shadow-md">
            <div className="font-mono text-xs font-bold text-amber-300 flex justify-between">
              <span>z₂ (High Product)</span>
              <span className="text-[10px] text-chalk-muted">X₁ × Y₁</span>
            </div>
            <div className="font-mono text-lg font-bold text-amber-200 mt-1">{z2}</div>
          </div>
        </div>

        {/* Final Result Card */}
        <motion.div 
          layout
          transition={{ type: 'spring', stiffness: 350, damping: 25 }}
          className="p-4 rounded-xl border-2 border-teal-400 bg-teal-500/20 text-teal-100 font-mono text-center max-w-md w-full shadow-[0_0_16px_rgba(45,212,191,0.3)]"
        >
          <div className="text-[10px] text-teal-300/80 uppercase font-bold tracking-wider mb-1">
            Gauss Re-combination Result
          </div>
          <div className="text-xl font-bold">{res}</div>
        </motion.div>
      </div>
    )
  }

  // Find primary data structure type in priority order (matrix_multiplication -> karatsuba_multiplication -> heap_tree -> segment_tree -> fenwick_tree -> disjoint_set -> points -> graph -> 2d_matrix -> 1d_array)
  const matrixMultStep = steps.find(s => s.data_type === 'matrix_multiplication')
  const karatsubaStep = steps.find(s => s.data_type === 'karatsuba_multiplication')
  const treeStep = steps.find(s => s.data_type === 'heap_tree' || s.data_type === 'tree')
  const segmentTreeStep = steps.find(s => s.data_type === 'segment_tree')
  const fenwickTreeStep = steps.find(s => s.data_type === 'fenwick_tree')
  const disjointSetStep = steps.find(s => s.data_type === 'disjoint_set')
  const pointsStep = steps.find(s => s.data_type === 'points' || s.data_type === 'convex_hull')
  const matrixStep = steps.find(s => s.data_type === '2d_matrix')
  const graphStep = steps.find(s => s.data_type === 'graph')
  const arrayStep = steps.find(s => s.data_type === '1d_array')

  const isFloydWarshall = steps.some(s => s.description?.toLowerCase().includes('floyd'))
  // If graphStep exists and not floyd-warshall, graph takes precedence over 2d_matrix
  const effectiveGraphStep = (!matrixStep || !isFloydWarshall) ? graphStep : null

  const primaryStepWithData = matrixMultStep || karatsubaStep || treeStep || segmentTreeStep || fenwickTreeStep || disjointSetStep || pointsStep || (effectiveGraphStep ? graphStep : matrixStep) || graphStep || arrayStep
  const primaryDataType = matrixMultStep ? 'matrix_multiplication' : (karatsubaStep ? 'karatsuba_multiplication' : (treeStep ? 'heap_tree' : (segmentTreeStep ? 'segment_tree' : (fenwickTreeStep ? 'fenwick_tree' : (disjointSetStep ? 'disjoint_set' : (pointsStep ? 'points' : ((effectiveGraphStep ? 'graph' : (matrixStep ? '2d_matrix' : (graphStep ? 'graph' : '1d_array'))))))))))

  // Find index of first step where the main visualization structure is instantiated
  const firstRealStepIdx = steps.findIndex(s => s.data_type === primaryDataType)

  // Current step has real valid data if it has an array_state and is not a bare object
  const isRealData = step.data_type && step.data_type !== 'object' && step.array_state
  const isInitialProcessing = !isRealData && firstRealStepIdx !== -1 && currentStepIdx < firstRealStepIdx
  const activeDataType = (isInitialProcessing || step.data_type === 'object' || !step.data_type) ? primaryDataType : step.data_type

  // Find latest valid array_state for primaryDataType up to current step
  const latestValidStep = steps
    .slice(0, currentStepIdx + 1)
    .reverse()
    .find(s => s.data_type === primaryDataType)

  const activeArrayState = (!step.array_state || step.data_type === 'object')
    ? (latestValidStep?.array_state || primaryStepWithData?.array_state)
    : step.array_state

  // Helper overrides for render functions using activeArrayState
  const renderActive1DArray = () => {
    const arr = activeArrayState as number[]
    return render1DArrayBoxes(arr)
  }

  const renderActive2DMatrix = () => {
    const matrix = activeArrayState as any[][]
    if (!matrix || !Array.isArray(matrix) || !Array.isArray(matrix[0])) return render2DMatrix()

    const cols = matrix[0].length

    return (
      <div className="flex justify-start items-center h-full w-full overflow-auto custom-scrollbar select-none p-4">
        <div className="flex flex-col gap-1.5 mx-auto">
          {/* Header Column Indexes */}
          <div className="flex gap-1.5 pl-6">
            {Array.from({ length: cols }, (_, c) => (
              <div key={c} className="w-9 h-5 flex items-center justify-center font-mono text-[10px] text-chalk-muted shrink-0 font-bold">
                {c}
              </div>
            ))}
          </div>

          {matrix.map((row, r) => (
            <div key={r} className="flex items-center gap-1.5">
              {/* Row Index Header */}
              <div className="w-5 h-9 flex items-center justify-center font-mono text-[10px] text-chalk-muted shrink-0 font-bold">
                {r}
              </div>
              {row.map((cellVal, c) => {
                const isCurrentCell = (step.pointers?.i === r || step.pointers?.row === r) && (step.pointers?.j === c || step.pointers?.col === c)
                const isTrue = cellVal === true || (typeof cellVal === 'number' && cellVal > 0)
                const displayVal = typeof cellVal === 'boolean' ? (cellVal ? 'T' : 'F') : String(cellVal)

                let bgStyle = 'bg-panel text-chalk border-token'
                if (isCurrentCell) {
                  bgStyle = 'bg-amber-500/35 text-amber-300 border-amber-500/70 shadow-[0_0_12px_rgba(245,158,11,0.4)] ring-2 ring-amber-500/50 scale-105 z-10'
                } else if (isTrue) {
                  bgStyle = 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40'
                }

                return (
                  <motion.div
                    key={`${r}-${c}`}
                    className={`w-9 h-9 flex items-center justify-center font-mono text-xs font-semibold rounded-lg border shrink-0 transition-all duration-300 ease-out ${bgStyle}`}
                  >
                    {displayVal}
                  </motion.div>
                )
              })}
            </div>
          ))}
        </div>
      </div>
    )
  }

  const renderPoints = () => {
    const data = activeArrayState || step.array_state
    if (!data || typeof data !== 'object') return null

    let points: [number, number][] = Array.isArray(data.points) ? data.points : (Array.isArray(data) ? data : [])
    if (points.length === 0) {
      const stepWithPoints = steps.find(s => s.array_state?.points && Array.isArray(s.array_state.points) && s.array_state.points.length > 0)
      if (stepWithPoints?.array_state?.points) {
        points = stepWithPoints.array_state.points
      }
    }

    const hull: [number, number][] = Array.isArray(data.hull) ? data.hull : []
    const left = data.left || data.p1
    const right = data.right || data.p2
    const A = data.A
    const B = data.B
    const C = data.C || data.curr

    if (points.length === 0) return <div className="text-chalk-muted text-xs">No points data</div>

    const labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
    const origStepWithPoints = steps.find(s => s.array_state?.points && Array.isArray(s.array_state.points) && s.array_state.points.length > 0)
    const origPoints: [number, number][] = origStepWithPoints?.array_state?.points || points

    const xs = points.map(p => Array.isArray(p) ? p[0] : 0)
    const ys = points.map(p => Array.isArray(p) ? p[1] : 0)

    const minX = Math.min(...xs, 0)
    const maxX = Math.max(...xs, 5)
    const minY = Math.min(...ys, 0)
    const maxY = Math.max(...ys, 5)

    const margin = 45
    const svgWidth = 520
    const svgHeight = 300

    const scaleX = (x: number) => margin + ((x - minX) / (maxX - minX || 1)) * (svgWidth - 2 * margin)
    const scaleY = (y: number) => svgHeight - margin - ((y - minY) / (maxY - minY || 1)) * (svgHeight - 2 * margin)

    const isPointEqual = (p1: any, p2: any) => Array.isArray(p1) && Array.isArray(p2) && p1[0] === p2[0] && p1[1] === p2[1]

    const sortedHull = [...hull]
    if (sortedHull.length >= 3) {
      const cx = sortedHull.reduce((sum, p) => sum + (Array.isArray(p) ? p[0] : 0), 0) / sortedHull.length
      const cy = sortedHull.reduce((sum, p) => sum + (Array.isArray(p) ? p[1] : 0), 0) / sortedHull.length
      sortedHull.sort((a, b) => {
        const angleA = Math.atan2((Array.isArray(a) ? a[1] : 0) - cy, (Array.isArray(a) ? a[0] : 0) - cx)
        const angleB = Math.atan2((Array.isArray(b) ? b[1] : 0) - cy, (Array.isArray(b) ? b[0] : 0) - cx)
        return angleA - angleB
      })
    }

    const hullPolygonPoints = sortedHull
      .map(p => Array.isArray(p) ? `${scaleX(p[0])},${scaleY(p[1])}` : null)
      .filter(Boolean)
      .join(' ')

    return (
      <div className="flex justify-center items-center h-full w-full p-2 select-none relative">
        <svg viewBox={`0 0 ${svgWidth} ${svgHeight}`} className="w-full h-full max-w-full max-h-full">
          {/* Canvas Background Legend */}
          <g transform="translate(375, 12)" className="font-mono text-[9px] font-bold">
            <rect x="0" y="0" width="130" height="50" fill="#10141A" stroke="rgba(255,255,255,0.1)" rx="6" />
            <circle cx="12" cy="12" r="4" fill="#22c55e" />
            <text x="22" y="15" fill="#22c55e">Hull Vertex</text>
            
            <circle cx="12" cy="25" r="4" fill="#f59e0b" />
            <text x="22" y="28" fill="#f59e0b">Farthest (C)</text>

            <circle cx="12" cy="38" r="4" fill="#ffffff" stroke="rgba(255,255,255,0.4)" />
            <text x="22" y="41" fill="var(--chalk-muted)">Candidate Pt</text>
          </g>

          {/* Bottom X-Axis Arrow Line */}
          <line x1={margin - 10} y1={svgHeight - 25} x2={svgWidth - margin + 10} y2={svgHeight - 25} stroke="#eab308" strokeWidth="1.5" />
          <polygon points={`${svgWidth - margin + 10},${svgHeight - 28} ${svgWidth - margin + 18},${svgHeight - 25} ${svgWidth - margin + 10},${svgHeight - 22}`} fill="#eab308" />
          <text x={svgWidth / 2} y={svgHeight - 8} fill="#eab308" fontSize="12" fontFamily="serif" fontStyle="italic" textAnchor="middle">
            X &rarr;
          </text>

          {/* 2 Hull Points Connecting Line */}
          {hull.length === 2 && Array.isArray(hull[0]) && Array.isArray(hull[1]) && (
            <line
              x1={scaleX(hull[0][0])}
              y1={scaleY(hull[0][1])}
              x2={scaleX(hull[1][0])}
              y2={scaleY(hull[1][1])}
              stroke="#22c55e"
              strokeWidth="2.5"
              className="transition-all duration-300 ease-out"
            />
          )}

          {/* Hull Polygon Fill and Perimeter Line */}
          {hull.length > 2 && (
            <polygon
              points={hullPolygonPoints}
              fill="rgba(34, 197, 94, 0.15)"
              stroke="#22c55e"
              strokeWidth="2.5"
              className="transition-all duration-300 ease-out"
            />
          )}

          {/* Main Leftmost to Rightmost Dividing Line (left -> right) */}
          {Array.isArray(left) && Array.isArray(right) && (
            <line
              x1={scaleX(left[0])}
              y1={scaleY(left[1])}
              x2={scaleX(right[0])}
              y2={scaleY(right[1])}
              stroke="#ffffff"
              strokeWidth="2"
              className="transition-all duration-300 ease-out"
            />
          )}

          {/* Active Line Segment A -> B */}
          {Array.isArray(A) && Array.isArray(B) && (
            <line
              x1={scaleX(A[0])}
              y1={scaleY(A[1])}
              x2={scaleX(B[0])}
              y2={scaleY(B[1])}
              stroke="#38bdf8"
              strokeWidth="2"
              strokeDasharray="4 4"
              className="transition-all duration-300 ease-out"
            />
          )}

          {/* Farthest Point Triangle Lines A -> C and C -> B */}
          {Array.isArray(A) && Array.isArray(C) && (
            <line
              x1={scaleX(A[0])}
              y1={scaleY(A[1])}
              x2={scaleX(C[0])}
              y2={scaleY(C[1])}
              stroke="#38bdf8"
              strokeWidth="2"
              className="transition-all duration-300 ease-out"
            />
          )}
          {Array.isArray(B) && Array.isArray(C) && (
            <line
              x1={scaleX(B[0])}
              y1={scaleY(B[1])}
              x2={scaleX(C[0])}
              y2={scaleY(C[1])}
              stroke="#38bdf8"
              strokeWidth="2"
              className="transition-all duration-300 ease-out"
            />
          )}

          {/* All Point Nodes */}
          {points.map((pt, idx) => {
            if (!Array.isArray(pt)) return null
            const cx = scaleX(pt[0])
            const cy = scaleY(pt[1])

            const origIdx = origPoints.findIndex(p => isPointEqual(p, pt))
            const labelName = labels[(origIdx >= 0 ? origIdx : idx) % labels.length]

            const isHullPt = hull.some(h => isPointEqual(h, pt))
            const isLeftPt = isPointEqual(left, pt)
            const isRightPt = isPointEqual(right, pt)
            const isCPt = isPointEqual(C, pt)
            const isAPt = isPointEqual(A, pt)
            const isBPt = isPointEqual(B, pt)

            let fillColor = '#ffffff'
            let strokeColor = 'rgba(255,255,255,0.4)'
            let r = 6.5
            let textColor = '#fcd34d'

            if (isCPt) {
              fillColor = '#f59e0b'
              strokeColor = '#ffffff'
              r = 10
              textColor = '#f59e0b'
            } else if (isLeftPt || isRightPt || isHullPt) {
              fillColor = '#22c55e'
              strokeColor = '#ffffff'
              r = 8.5
              textColor = '#4ade80'
            } else if (isAPt || isBPt) {
              fillColor = '#38bdf8'
              strokeColor = '#ffffff'
              r = 8
              textColor = '#38bdf8'
            }

            const stableKey = `pt-${pt[0]}-${pt[1]}`

            return (
              <g key={stableKey} className="group cursor-pointer">
                {/* Stationary hit target circle to prevent hover flickering loops */}
                <circle
                  cx={cx}
                  cy={cy}
                  r={r + 10}
                  fill="transparent"
                  className="cursor-pointer"
                >
                  <title>{`Point ${labelName}: (${pt[0]}, ${pt[1]})`}</title>
                </circle>

                {isCPt && (
                  <circle
                    cx={cx}
                    cy={cy}
                    r="16"
                    fill="rgba(245, 158, 11, 0.15)"
                    stroke="#f59e0b"
                    strokeWidth="1.5"
                    className="animate-pulse pointer-events-none"
                  />
                )}
                <circle
                  cx={cx}
                  cy={cy}
                  r={r}
                  fill={fillColor}
                  stroke={strokeColor}
                  strokeWidth="2"
                  style={{ transformOrigin: `${cx}px ${cy}px` }}
                  className="transition-transform duration-200 ease-out group-hover:scale-125 pointer-events-none"
                />
                <text
                  x={cx}
                  y={cy + r + 13}
                  fill={textColor}
                  fontSize="12"
                  textAnchor="middle"
                  fontFamily="serif"
                  fontStyle="italic"
                  fontWeight="bold"
                  className="transition-colors duration-200 ease-out pointer-events-none"
                >
                  {labelName} ({pt[0]},{pt[1]})
                </text>
              </g>
            )
          })}
        </svg>
      </div>
    )
  }

  const renderHeapTree = () => {
    const arr = (activeArrayState || step.array_state) as number[]
    if (!arr || !Array.isArray(arr) || arr.length === 0) return null

    const ptrs = step.pointers || {}
    const topLocals = step.call_stack?.length
      ? step.call_stack[step.call_stack.length - 1]?.locals || {}
      : {}
    const rootLocals = step.call_stack?.length
      ? step.call_stack[0]?.locals || {}
      : {}

    const totalN = arr.length

    let heapSize = totalN
    if (typeof ptrs.n === 'number') {
      heapSize = ptrs.n
    } else if (typeof topLocals.n === 'number') {
      heapSize = topLocals.n
    } else if (typeof rootLocals.n === 'number') {
      heapSize = rootLocals.n
    } else if (typeof topLocals.i === 'number' && topLocals.i < totalN && step.line_no && step.line_no >= 19) {
      heapSize = topLocals.i + 1
    }

    const iIdx = ptrs.i ?? topLocals.i
    const largestIdx = ptrs.largest ?? topLocals.largest
    const lIdx = ptrs.l ?? ptrs.left ?? topLocals.l
    const rIdx = ptrs.r ?? ptrs.right ?? topLocals.r
    const isSwap = ptrs.swap === true

    const maxLevel = Math.floor(Math.log2(totalN)) + 1
    const svgWidth = 560
    const svgHeight = 280

    const levelHeight = Math.min(55, Math.max(38, (svgHeight - 80) / Math.max(1, maxLevel - 1)))
    const topY = 40

    const positions: { x: number; y: number }[] = []
    for (let k = 0; k < totalN; k++) {
      const lvl = Math.floor(Math.log2(k + 1))
      const pos = k - ((1 << lvl) - 1)
      const nodesInLvl = 1 << lvl
      const x = (svgWidth / (nodesInLvl + 1)) * (pos + 1)
      const y = topY + lvl * levelHeight
      positions.push({ x, y })
    }

    const edgeElements: any[] = []
    for (let k = 1; k < totalN; k++) {
      const pIdx = Math.floor((k - 1) / 2)
      const pPos = positions[pIdx]
      const cPos = positions[k]

      if (pPos && cPos) {
        const isHeapEdge = k < heapSize && pIdx < heapSize
        const isComparingEdge =
          (pIdx === iIdx && (k === lIdx || k === rIdx || k === largestIdx)) ||
          (pIdx === largestIdx && k === iIdx)

        let strokeColor = isHeapEdge ? 'rgba(45, 212, 191, 0.45)' : 'rgba(255, 255, 255, 0.12)'
        let strokeWidth = isHeapEdge ? 2 : 1.2
        let strokeDash = isHeapEdge ? 'none' : '3 3'

        if (isComparingEdge) {
          strokeColor = isSwap ? '#e2604f' : '#f59e0b'
          strokeWidth = 3.5
          strokeDash = 'none'
        }

        edgeElements.push(
          <line
            key={`edge-${pIdx}-${k}`}
            x1={pPos.x}
            y1={pPos.y}
            x2={cPos.x}
            y2={cPos.y}
            stroke={strokeColor}
            strokeWidth={strokeWidth}
            strokeDasharray={strokeDash}
            className="transition-all duration-300 ease-out"
          />
        )
      }
    }

    return (
      <div className="flex flex-col items-center justify-between h-full w-full p-2 select-none overflow-y-auto custom-scrollbar">
        {/* Header Badge & Legend */}
        <div className="w-full flex items-center justify-between px-3 py-1 font-mono text-[10px] text-chalk-muted shrink-0 flex-wrap gap-2">
          <div className="flex items-center gap-2">
            <span className="px-2 py-0.5 rounded bg-teal/15 text-teal border border-teal/30 font-bold">
              Active Heap: {heapSize} / {totalN}
            </span>
            {heapSize < totalN && (
              <span className="px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 font-bold">
                Sorted: {totalN - heapSize}
              </span>
            )}
          </div>

          <div className="flex items-center gap-3">
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-amber border border-amber" />
              <span>Parent (i)</span>
            </div>
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-cyan-400 border border-cyan-400" />
              <span>Left/Right</span>
            </div>
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-emerald-500 border border-emerald-500" />
              <span>Sorted</span>
            </div>
          </div>
        </div>

        {/* Tree Canvas */}
        <div className="w-full min-h-[200px] flex-1 relative flex items-center justify-center">
          <svg viewBox={`0 0 ${svgWidth} ${svgHeight}`} className="w-full h-full max-w-full max-h-full">
            {edgeElements}

            {arr.map((val, k) => {
              const pos = positions[k]
              if (!pos) return null

              const isHeapNode = k < heapSize
              const isSortedNode = k >= heapSize
              const isParentNode = k === iIdx
              const isLargestNode = k === largestIdx
              const isLeftChild = k === lIdx
              const isRightChild = k === rIdx
              const isNodeSwap = isSwap && (isParentNode || isLargestNode || isLeftChild || isRightChild)

              let nodeBg = '#10141A'
              let nodeStroke = 'rgba(255, 255, 255, 0.25)'
              let textColor = 'var(--chalk)'
              let strokeWidth = 2
              let radius = totalN > 8 ? 14 : 17
              let isGlowing = false

              if (isNodeSwap) {
                nodeBg = 'rgba(226, 96, 79, 0.35)'
                nodeStroke = 'var(--signal-coral)'
                textColor = '#f87171'
                strokeWidth = 3
                isGlowing = true
              } else if (isLargestNode) {
                nodeBg = 'rgba(245, 158, 11, 0.35)'
                nodeStroke = '#f59e0b'
                textColor = '#f59e0b'
                strokeWidth = 3
                isGlowing = true
              } else if (isParentNode) {
                nodeBg = 'rgba(232, 162, 61, 0.25)'
                nodeStroke = 'var(--signal-amber)'
                textColor = '#fbbf24'
                strokeWidth = 2.5
              } else if (isLeftChild || isRightChild) {
                nodeBg = 'rgba(34, 211, 238, 0.25)'
                nodeStroke = '#22d3ee'
                textColor = '#38bdf8'
                strokeWidth = 2.5
              } else if (isSortedNode) {
                nodeBg = 'rgba(34, 197, 94, 0.2)'
                nodeStroke = '#22c55e'
                textColor = '#4ade80'
                strokeWidth = 2
              } else if (isHeapNode) {
                nodeBg = 'rgba(45, 212, 191, 0.15)'
                nodeStroke = 'var(--signal-teal)'
                textColor = 'var(--chalk)'
                strokeWidth = 2
              }

              const labels: string[] = []
              if (isParentNode) labels.push('PARENT')
              if (isLargestNode && !labels.includes('PARENT')) labels.push('MAX')
              if (isLeftChild) labels.push('L')
              if (isRightChild) labels.push('R')
              if (isSortedNode) labels.push('✓')

              return (
                <g key={`node-${k}`} className="group cursor-pointer">
                  {/* Stationary transparent hit target circle */}
                  <circle
                    cx={pos.x}
                    cy={pos.y}
                    r={radius + 8}
                    fill="transparent"
                    className="cursor-pointer"
                  >
                    <title>{`Index [${k}]: ${val} (${isSortedNode ? 'Sorted' : 'In Heap'})`}</title>
                  </circle>

                  {isGlowing && (
                    <circle
                      cx={pos.x}
                      cy={pos.y}
                      r={radius + 5}
                      fill="rgba(245, 158, 11, 0.15)"
                      stroke={nodeStroke}
                      strokeWidth="1.5"
                      className="animate-pulse pointer-events-none"
                    />
                  )}
                  <circle
                    cx={pos.x}
                    cy={pos.y}
                    r={radius}
                    fill={nodeBg}
                    stroke={nodeStroke}
                    strokeWidth={strokeWidth}
                    style={{ transformOrigin: `${pos.x}px ${pos.y}px` }}
                    className="transition-transform duration-200 ease-out group-hover:scale-110 pointer-events-none"
                  />

                  <text
                    x={pos.x}
                    y={pos.y + 4}
                    fill={textColor}
                    fontSize={totalN > 8 ? '10' : '12'}
                    textAnchor="middle"
                    fontFamily="monospace"
                    fontWeight="bold"
                    className="pointer-events-none transition-all duration-300"
                  >
                    {val}
                  </text>

                  <text
                    x={pos.x}
                    y={pos.y + radius + 11}
                    fill="rgba(255,255,255,0.4)"
                    fontSize="9"
                    textAnchor="middle"
                    fontFamily="monospace"
                    className="pointer-events-none"
                  >
                    [{k}]
                  </text>

                  {labels.length > 0 && (
                    <text
                      x={pos.x}
                      y={pos.y - radius - 4}
                      fill={nodeStroke}
                      fontSize="8"
                      textAnchor="middle"
                      fontFamily="monospace"
                      fontWeight="bold"
                      className="pointer-events-none"
                    >
                      {labels.join(' ')}
                    </text>
                  )}
                </g>
              )
            })}
          </svg>
        </div>

        {/* 1D Array Strip Below */}
        <div className="w-full bg-graphite/80 border border-token rounded-lg p-2 shrink-0 select-none">
          <div className="text-[10px] font-mono text-chalk-muted mb-1 flex items-center justify-between">
            <span>UNDERLYING ARRAY INDEXING</span>
            <span className="text-[9px] opacity-75">Left = 2i + 1 | Right = 2i + 2</span>
          </div>
          <div className="flex items-center justify-center gap-1.5 overflow-x-auto custom-scrollbar py-0.5">
            {arr.map((val, k) => {
              const isHeapNode = k < heapSize
              const isSortedNode = k >= heapSize
              const isParentNode = k === iIdx
              const isLargestNode = k === largestIdx
              const isLeftChild = k === lIdx
              const isRightChild = k === rIdx
              const isNodeSwap = isSwap && (isParentNode || isLargestNode || isLeftChild || isRightChild)

              let cellBg = 'bg-graphite/40 border-white/10 text-chalk'
              if (isNodeSwap) cellBg = 'bg-coral/20 border-coral text-coral font-bold'
              else if (isLargestNode) cellBg = 'bg-amber/25 border-amber text-amber font-bold'
              else if (isParentNode) cellBg = 'bg-amber-400/20 border-amber-400 text-amber-300 font-bold'
              else if (isLeftChild || isRightChild) cellBg = 'bg-cyan-500/20 border-cyan-400 text-cyan-300 font-bold'
              else if (isSortedNode) cellBg = 'bg-emerald-500/20 border-emerald-400 text-emerald-300 font-semibold'
              else if (isHeapNode) cellBg = 'bg-teal/15 border-teal/40 text-teal font-semibold'

              return (
                <div key={`arr-${k}`} className="flex flex-col items-center shrink-0">
                  <div className={`w-8 h-8 rounded border flex items-center justify-center font-mono text-xs transition-all ${cellBg}`}>
                    {val}
                  </div>
                  <span className="text-[9px] font-mono text-chalk-muted/60 mt-0.5">[{k}]</span>
                </div>
              )
            })}
          </div>
        </div>
      </div>
    )
  }

  const renderSegmentTree = () => {
    const arr = (activeArrayState || step.array_state) as number[]
    if (!arr || !Array.isArray(arr) || arr.length < 2) return null

    // This is the classic "iterative" 1-indexed segment tree: index 0 is
    // unused padding, the root lives at index 1, node i's children are at
    // 2i and 2i+1, and the n leaves occupy indices n..2n-1.
    const n = Math.floor(arr.length / 2)
    const ptrs = step.pointers || {}
    const activeI = typeof ptrs.i === 'number' ? ptrs.i : undefined
    const activeL = typeof ptrs.l === 'number' ? ptrs.l : undefined
    const activeR = typeof ptrs.r === 'number' ? ptrs.r : undefined

    const svgWidth = 560
    const svgHeight = 280
    const maxLevel = Math.floor(Math.log2(arr.length - 1))
    const levelHeight = Math.min(55, Math.max(38, (svgHeight - 80) / Math.max(1, maxLevel)))
    const topY = 40

    const positions: Record<number, { x: number; y: number }> = {}
    for (let i = 1; i < arr.length; i++) {
      const lvl = Math.floor(Math.log2(i))
      const posInLvl = i - (1 << lvl)
      const nodesInLvl = 1 << lvl
      positions[i] = {
        x: (svgWidth / (nodesInLvl + 1)) * (posInLvl + 1),
        y: topY + lvl * levelHeight
      }
    }

    const edgeElements: any[] = []
    for (let i = 2; i < arr.length; i++) {
      const parent = i >> 1
      const pPos = positions[parent]
      const cPos = positions[i]
      if (!pPos || !cPos) continue
      const isActiveEdge = i === activeI || parent === activeI
      edgeElements.push(
        <line
          key={`seg-edge-${parent}-${i}`}
          x1={pPos.x} y1={pPos.y} x2={cPos.x} y2={cPos.y}
          stroke={isActiveEdge ? '#f59e0b' : 'rgba(45, 212, 191, 0.35)'}
          strokeWidth={isActiveEdge ? 3 : 1.5}
          className="transition-all duration-300 ease-out"
        />
      )
    }

    return (
      <div className="flex flex-col items-center justify-between h-full w-full p-2 select-none overflow-y-auto custom-scrollbar">
        <div className="w-full flex items-center justify-between px-3 py-1 font-mono text-[10px] text-chalk-muted shrink-0 flex-wrap gap-2">
          <span className="px-2 py-0.5 rounded bg-teal/15 text-teal border border-teal/30 font-bold">
            {n} leaves, {arr.length - 1} nodes
          </span>
          <div className="flex items-center gap-3">
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-amber border border-amber" />
              <span>Updating</span>
            </div>
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-cyan-400 border border-cyan-400" />
              <span>Query range</span>
            </div>
          </div>
        </div>

        <div className="w-full min-h-[200px] flex-1 relative flex items-center justify-center">
          <svg viewBox={`0 0 ${svgWidth} ${svgHeight}`} className="w-full h-full max-w-full max-h-full">
            {edgeElements}
            {Array.from({ length: arr.length - 1 }, (_, idx) => idx + 1).map((i) => {
              const pos = positions[i]
              if (!pos) return null
              const isLeaf = i >= n
              const isUpdating = i === activeI
              const isQueryBound = i === activeL || i === activeR
              const radius = arr.length > 12 ? 13 : 16

              let nodeBg = isLeaf ? 'rgba(45, 212, 191, 0.12)' : '#10141A'
              let nodeStroke = isLeaf ? 'var(--signal-teal)' : 'rgba(255, 255, 255, 0.25)'
              let textColor = 'var(--chalk)'
              let strokeWidth = 2
              if (isUpdating) {
                nodeBg = 'rgba(245, 158, 11, 0.3)'; nodeStroke = '#f59e0b'; textColor = '#fbbf24'; strokeWidth = 3
              } else if (isQueryBound) {
                nodeBg = 'rgba(34, 211, 238, 0.25)'; nodeStroke = '#22d3ee'; textColor = '#38bdf8'; strokeWidth = 2.5
              }

              return (
                <g key={`seg-node-${i}`}>
                  <circle cx={pos.x} cy={pos.y} r={radius} fill={nodeBg} stroke={nodeStroke} strokeWidth={strokeWidth}
                    className="transition-all duration-300 ease-out" />
                  <text x={pos.x} y={pos.y + 4} fill={textColor} fontSize={arr.length > 12 ? '10' : '12'}
                    textAnchor="middle" fontFamily="monospace" fontWeight="bold" className="pointer-events-none">
                    {arr[i]}
                  </text>
                  <text x={pos.x} y={pos.y + radius + 11} fill="rgba(255,255,255,0.4)" fontSize="9"
                    textAnchor="middle" fontFamily="monospace" className="pointer-events-none">
                    [{i}]
                  </text>
                </g>
              )
            })}
          </svg>
        </div>
      </div>
    )
  }

  const renderFenwickTree = () => {
    const arr = (activeArrayState || step.array_state) as number[]
    if (!arr || !Array.isArray(arr) || arr.length < 2) return null

    // Index 0 is unused padding; the tree is 1-indexed from 1..n. Each
    // index i is responsible for the range of original elements
    // (i - lowbit(i), i] (1-indexed) — showing that range as a bar under
    // each cell is what actually makes a Fenwick tree's structure legible,
    // since its "tree" shape isn't a simple parent/child diagram the way a
    // heap or segment tree's is.
    const n = arr.length - 1
    const ptrs = step.pointers || {}
    const activeI = typeof ptrs.i === 'number' ? ptrs.i : undefined
    const lowbit = (x: number) => x & (-x)

    const cellSize = arr.length > 14 ? 34 : 42

    return (
      <div className="flex flex-col items-center justify-center h-full w-full p-3 select-none overflow-auto custom-scrollbar">
        <div className="w-full flex items-center justify-between px-3 py-1 font-mono text-[10px] text-chalk-muted shrink-0 flex-wrap gap-2 mb-2">
          <span className="px-2 py-0.5 rounded bg-teal/15 text-teal border border-teal/30 font-bold">
            {n} elements, index 0 unused
          </span>
          <div className="flex items-center gap-1">
            <span className="w-2.5 h-2.5 rounded-full bg-amber border border-amber" />
            <span>Active index (update/query jump)</span>
          </div>
        </div>

        <div className="flex items-end gap-1.5 overflow-x-auto custom-scrollbar py-2">
          {Array.from({ length: n }, (_, idx) => idx + 1).map((i) => {
            const isActive = i === activeI
            const range = lowbit(i)
            const rangeStart = i - range + 1
            return (
              <div key={`bit-${i}`} className="flex flex-col items-center shrink-0" style={{ width: cellSize }}>
                <div
                  className={`flex items-center justify-center rounded border font-mono font-bold transition-all duration-300 ${
                    isActive ? 'bg-amber/25 border-amber text-amber' : 'bg-graphite/60 border-teal/30 text-chalk'
                  }`}
                  style={{ width: cellSize, height: cellSize, fontSize: cellSize > 38 ? 13 : 11 }}
                >
                  {arr[i]}
                </div>
                <span className="text-[9px] font-mono text-chalk-muted/70 mt-1">[{i}]</span>
                {/* Range-coverage bar: width scales with how many original
                    elements this node sums, so bigger ranges read as wider
                    bars at a glance. */}
                <div
                  className={`h-1.5 rounded-full mt-1 transition-all duration-300 ${isActive ? 'bg-amber/70' : 'bg-teal/40'}`}
                  style={{ width: Math.max(4, Math.min(cellSize, cellSize * (range / n))) }}
                  title={`covers original[${rangeStart - 1}..${i - 1}]`}
                />
                <span className="text-[8px] font-mono text-chalk-muted/50 mt-0.5">
                  {rangeStart === i ? `#${i - 1}` : `#${rangeStart - 1}-${i - 1}`}
                </span>
              </div>
            )
          })}
        </div>
      </div>
    )
  }

  const renderDisjointSet = () => {
    const arr = (activeArrayState || step.array_state) as number[]
    if (!arr || !Array.isArray(arr)) return null
    const n = arr.length
    const ptrs = step.pointers || {}
    const activeI = typeof ptrs.i === 'number' ? ptrs.i : undefined
    const activeJ = typeof ptrs.j === 'number' ? ptrs.j : undefined

    // The parent-pointer array is an implicit forest: arr[i] === i means i
    // is a root, otherwise i hangs off arr[i]. Lay each tree out with a
    // simple post-order slot assignment (leaves get sequential x slots,
    // each internal node centers over its children).
    const children: Record<number, number[]> = {}
    for (let i = 0; i < n; i++) children[i] = []
    const roots: number[] = []
    for (let i = 0; i < n; i++) {
      if (arr[i] === i) roots.push(i)
      else if (children[arr[i]]) children[arr[i]].push(i)
    }

    let nextSlot = 0
    const xSlot: Record<number, number> = {}
    const depth: Record<number, number> = {}
    const layout = (node: number, d: number) => {
      depth[node] = d
      const kids = children[node]
      if (kids.length === 0) {
        xSlot[node] = nextSlot++
      } else {
        kids.forEach(k => layout(k, d + 1))
        const kidSlots = kids.map(k => xSlot[k])
        xSlot[node] = (Math.min(...kidSlots) + Math.max(...kidSlots)) / 2
      }
    }
    roots.forEach(r => layout(r, 0))

    const totalSlots = Math.max(1, nextSlot)
    const svgWidth = Math.max(360, totalSlots * 56)
    const svgHeight = 240
    const maxDepth = Math.max(0, ...Object.values(depth))
    const levelHeight = Math.min(60, Math.max(40, (svgHeight - 60) / Math.max(1, maxDepth + 1)))
    const slotWidth = svgWidth / totalSlots

    const pos: Record<number, { x: number; y: number }> = {}
    for (let i = 0; i < n; i++) {
      pos[i] = { x: slotWidth * (xSlot[i] + 0.5), y: 30 + depth[i] * levelHeight }
    }

    const edgeElements: any[] = []
    for (let i = 0; i < n; i++) {
      if (arr[i] === i) continue
      const isActiveEdge = i === activeI || i === activeJ
      edgeElements.push(
        <line key={`ds-edge-${i}`} x1={pos[arr[i]].x} y1={pos[arr[i]].y} x2={pos[i].x} y2={pos[i].y}
          stroke={isActiveEdge ? '#f59e0b' : 'rgba(45, 212, 191, 0.4)'}
          strokeWidth={isActiveEdge ? 3 : 1.5}
          className="transition-all duration-300 ease-out" />
      )
    }

    return (
      <div className="flex flex-col items-center justify-between h-full w-full p-2 select-none overflow-auto custom-scrollbar">
        <div className="w-full flex items-center justify-between px-3 py-1 font-mono text-[10px] text-chalk-muted shrink-0 flex-wrap gap-2">
          <span className="px-2 py-0.5 rounded bg-teal/15 text-teal border border-teal/30 font-bold">
            {roots.length} tree{roots.length !== 1 ? 's' : ''}, {n} nodes
          </span>
          <div className="flex items-center gap-3">
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-cyan-400 border border-cyan-400" />
              <span>Root</span>
            </div>
            <div className="flex items-center gap-1">
              <span className="w-2.5 h-2.5 rounded-full bg-amber border border-amber" />
              <span>Union args</span>
            </div>
          </div>
        </div>

        <div className="w-full min-h-[180px] flex-1 relative flex items-center justify-center">
          <svg viewBox={`0 0 ${svgWidth} ${svgHeight}`} className="w-full h-full max-w-full max-h-full">
            {edgeElements}
            {Array.from({ length: n }, (_, i) => i).map((i) => {
              const p = pos[i]
              const isRoot = arr[i] === i
              const isActive = i === activeI || i === activeJ
              let nodeBg = isRoot ? 'rgba(34, 211, 238, 0.2)' : '#10141A'
              let nodeStroke = isRoot ? '#22d3ee' : 'rgba(255, 255, 255, 0.3)'
              let textColor = isRoot ? '#38bdf8' : 'var(--chalk)'
              if (isActive) { nodeBg = 'rgba(245, 158, 11, 0.3)'; nodeStroke = '#f59e0b'; textColor = '#fbbf24' }
              return (
                <g key={`ds-node-${i}`}>
                  <circle cx={p.x} cy={p.y} r={16} fill={nodeBg} stroke={nodeStroke} strokeWidth={isActive ? 3 : 2}
                    className="transition-all duration-300 ease-out" />
                  <text x={p.x} y={p.y + 4} fill={textColor} fontSize="11" textAnchor="middle"
                    fontFamily="monospace" fontWeight="bold" className="pointer-events-none">
                    {i}
                  </text>
                </g>
              )
            })}
          </svg>
        </div>
      </div>
    )
  }

  return (
    <div className="flex flex-col h-full w-full relative min-h-0">
      {/* Stats & View Mode Toolbar inside canvas */}
      <div className="flex items-center justify-between px-3 py-1.5 bg-panel border-b border-token text-[11px] font-mono shrink-0 select-none">
        <div className="flex items-center gap-3">
          <span className="text-chalk-muted">Comparisons: <strong className="text-chalk">{step.comparisons || 0}</strong></span>
          <span className="text-chalk-muted">Swaps: <strong className="text-chalk">{step.swaps || 0}</strong></span>
        </div>
      </div>

      {/* Main Canvas Viewport */}
      <div className="flex-1 w-full bg-graphite/60 flex items-center justify-center p-4 relative overflow-hidden min-h-0">
        {activeDataType === 'matrix_multiplication' && renderMatrixMultiplication()}
        {activeDataType === 'karatsuba_multiplication' && renderKaratsubaMultiplication()}
        {(activeDataType === 'heap_tree' || activeDataType === 'tree') && renderHeapTree()}
        {activeDataType === 'segment_tree' && renderSegmentTree()}
        {activeDataType === 'fenwick_tree' && renderFenwickTree()}
        {activeDataType === 'disjoint_set' && renderDisjointSet()}
        {activeDataType === '1d_array' && (isInitialProcessing ? renderActive1DArray() : render1DArrayBoxes())}
        {activeDataType === '2d_matrix' && (isInitialProcessing ? renderActive2DMatrix() : render2DMatrix())}
        {activeDataType === 'graph' && renderGraph()}
        {(activeDataType === 'points' || activeDataType === 'convex_hull') && renderPoints()}
        {activeDataType === 'object' && renderObject()}
      </div>
    </div>
  )
}


