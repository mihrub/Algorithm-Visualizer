import type { ReactNode } from 'react'
import { SvgPenRing, StageNote, StageLegend, type LegendItem } from './common'
import { SVG_FONT } from './shared'
import { formatValue } from '../../lib/algo'

/* Views for the data-structure traces (registry entries with an explicit
 * "view"): linked lists, binary trees, stacks and queues, hash tables, grids.
 * Every one shares the booklet vocabulary: ink boxes, red wash for what
 * changed on this step, the pen ring on the live pointer, pencil for the rest. */

export interface Extra { label: string; values: any; kind?: string }

/** Output tapes under a structure: the traversal so far, the postfix string… */
export function ExtrasRows({ extras }: { extras?: Extra[] }) {
  if (!extras?.length) return null
  return (
    <div className="flex flex-col gap-2 px-5 pb-1">
      {extras.map(x => (
        <div key={x.label} className="flex min-w-0 flex-wrap items-center gap-x-2 gap-y-1">
          <span className="w-[7.5rem] shrink-0 truncate text-[13px] font-semibold text-pencil" title={x.label}>{x.label}</span>
          {Array.isArray(x.values) ? (
            x.values.length === 0 ? <span className="font-mono text-[13px] text-pencil-soft">empty</span>
              : x.values.map((v, i) => (
                <span key={i} className="grid h-7 min-w-7 place-items-center rounded-[4px] border-[1.5px] border-rule-strong bg-surface px-1.5 font-mono text-[13.5px] font-bold text-ink">{tok(v)}</span>
              ))
          ) : (
            <span className="font-mono text-[14px] font-bold text-ink">{x.values == null ? 'None' : tok(x.values)}</span>
          )}
        </div>
      ))}
    </div>
  )
}

export const tok = (v: any) => (typeof v === 'string' ? v : formatValue(v))

/** Pointer names in the order they should claim the pen ring. */
const LIVE_ORDER = ['current', 'curr', 'temp', 'tmp', 'fast', 'slow', 'newNode', 'new_node', 'node', 'p', 'q', 'previous', 'prev', 'x', 'y', 'z']

export function livePointer(pointers: Record<string, any> | undefined, named?: string): string | null {
  if (!pointers) return null
  if (named && pointers[named] != null) return named
  for (const k of LIVE_ORDER) if (pointers[k] != null) return k
  const other = Object.keys(pointers).find(k => k !== 'head' && k !== 'tail' && k !== 'root' && pointers[k] != null)
  return other ?? null
}

/** Pointers set to null, listed so "previous = NULL" is visible too. */
export function NullPointers({ pointers }: { pointers?: Record<string, any> }) {
  const nulls = Object.entries(pointers || {}).filter(([, v]) => v === null).map(([k]) => k)
  if (!nulls.length) return null
  return (
    <p className="px-5 font-mono text-[13px] text-pencil">
      {nulls.map((k, i) => <span key={k}>{i > 0 && ' · '}<b className="font-bold text-ink-2">{k}</b> = NULL</span>)}
    </p>
  )
}

/** Frame shared by the SVG views: drawing centred and scaled to fit, the
 *  null pointers and output tapes under it, the legend in its corner. */
export function Frame({ w, h, label, children, after, legend, note }: { w: number; h: number; label: string; children: ReactNode; after?: ReactNode; legend: LegendItem[]; note?: ReactNode }) {
  return (
    <div className="relative flex h-full w-full flex-col pb-14">
      {note}
      <div className="flex min-h-0 flex-1 items-center justify-center px-4 py-3">
        <svg viewBox={`0 0 ${w} ${h}`} className="max-h-full w-full" style={{ maxWidth: Math.max(w * 1.15, 200) }} role="img" aria-label={label}>
          {children}
        </svg>
      </div>
      {after}
      <StageLegend items={legend} />
    </div>
  )
}

export function ArrowDefs() {
  return (
    <defs>
      {[['ink', 'var(--ink)'], ['red', 'var(--red)'], ['pencil', 'var(--pencil-soft)']].map(([id, c]) => (
        <marker key={id} id={`ah-${id}`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0 1 L9 5 L0 9 z" fill={c} />
        </marker>
      ))}
    </defs>
  )
}

// ─── Linked list ────────────────────────────────────────────────────────────

interface LLState {
  nodes: Record<string, any>
  next: Record<string, number | null>
  prev?: Record<string, number | null>
  head: number | null
  pointers?: Record<string, number | null>
  circular?: boolean
  layout?: 'chain' | 'stable'
  extras?: Extra[]
}

function chainFrom(st: LLState, start: number | null | undefined): number[] {
  const out: number[] = []
  const seen = new Set<number>()
  let c = start
  while (c != null && st.nodes[String(c)] !== undefined && !seen.has(c)) {
    out.push(c)
    seen.add(c)
    c = st.next[String(c)] ?? null
  }
  return out
}

/** One column per node for the whole trace: a node takes its place the first
 *  time it appears in the list (right after the node before it), so a
 *  reversal flips arrows instead of shuffling boxes. */
export function linkedListOrder(states: any[]): number[] {
  const order: number[] = []
  for (const st of states as LLState[]) {
    if (!st?.nodes) continue
    let prev: number | null = null
    for (const id of chainFrom(st, st.head)) {
      if (!order.includes(id)) order.splice(prev === null ? 0 : order.indexOf(prev) + 1, 0, id)
      prev = id
    }
  }
  for (const st of states as LLState[]) {
    for (const k of Object.keys(st?.nodes || {})) if (!order.includes(Number(k))) order.push(Number(k))
  }
  return order
}

const NW = 46, PW = 18, NH = 40, GAP = 42, ROW = 124, TOP = 62, LEFT = 26

export function LinkedListView({ data, prevData, order, stepIdx }: { data: LLState; prevData: LLState | null; order: number[]; stepIdx: number }) {
  const st = data
  const doubly = Boolean(st.prev)
  // Value boxes as wide as the longest value (page names in the browser history).
  const nw = Math.max(NW, Math.round(Math.max(1, ...Object.values(st.nodes || {}).map(v => tok(v).length)) * 9.5 + 18))
  const nodeW = nw + PW + (doubly ? PW : 0)
  const pitch = nodeW + GAP
  const ids = Object.keys(st.nodes || {}).map(Number)
  const headChain = chainFrom(st, st.head)
  const onHead = new Set(headChain)

  // Rows and columns.
  const pos = new Map<number, { c: number; r: number }>()
  if (st.layout === 'chain') {
    // Pieces side by side (a gap column between them), wrapping after ~9 columns.
    let row = 0, col = 0
    const place = (chain: number[]) => {
      if (!chain.length) return
      if (col > 0 && col + chain.length > 9) { row++; col = 0 }
      chain.forEach((id, k) => pos.set(id, { c: col + k, r: row }))
      col += chain.length + 1
    }
    place(headChain)
    const incoming = new Set<number>()
    for (const id of ids) { const n = st.next[String(id)]; if (n != null) incoming.add(n) }
    const starts = ids.filter(id => !pos.has(id) && !incoming.has(id)).sort((a, b) => order.indexOf(a) - order.indexOf(b))
    for (const s of starts) place(chainFrom(st, s).filter(id => !pos.has(id)))
    for (const id of ids) if (!pos.has(id)) place([id])
  } else {
    // One row: a node cut off from head stays in its column, dashed, the way
    // a deletion or a half-done reversal is drawn on paper.
    const cols = order.filter(id => ids.includes(id))
    for (const id of ids) pos.set(id, { c: cols.indexOf(id), r: 0 })
  }
  const maxC = Math.max(0, ...[...pos.values()].map(p => p.c))
  const maxR = Math.max(0, ...[...pos.values()].map(p => p.r))
  const W = LEFT * 2 + (maxC + 1) * pitch - GAP
  const H = TOP + (maxR + 1) * ROW - 34
  const xy = (id: number) => { const p = pos.get(id)!; return { x: LEFT + p.c * pitch, y: TOP + p.r * ROW } }

  // What changed on this step.
  const changed = new Set<number>()
  for (const id of ids) {
    const k = String(id)
    if (!prevData?.nodes || !(k in prevData.nodes)) { if (prevData) changed.add(id); continue }
    if (prevData.nodes[k] !== st.nodes[k] || (prevData.next?.[k] ?? null) !== (st.next[k] ?? null) || (doubly && (prevData.prev?.[k] ?? null) !== (st.prev?.[k] ?? null))) changed.add(id)
  }
  const live = livePointer(st.pointers, (st as any).live)
  const liveId = live ? st.pointers![live] : null

  // Pointer labels grouped by node.
  const labels = new Map<number, string[]>()
  for (const [name, id] of Object.entries(st.pointers || {})) if (id != null && pos.has(id)) labels.set(id, [...(labels.get(id) || []), name])

  const arrow = (from: number, to: number, kind: 'next' | 'prev') => {
    const a = xy(from), b = xy(to)
    const pa = pos.get(from)!, pb = pos.get(to)!
    const dy = doubly ? (kind === 'next' ? -7 : 7) : 0
    const red = changed.has(from)
    const stroke = red ? 'var(--red)' : 'var(--ink-2)'
    const marker = `url(#ah-${red ? 'red' : 'ink'})`
    const sy = a.y + NH / 2 + dy
    if (kind === 'next') {
      const sx = a.x + nodeW - PW / 2
      if (pa.r === pb.r && pb.c === pa.c + 1) return <line key={`n${from}`} x1={sx} y1={sy} x2={b.x - 3} y2={b.y + NH / 2 + dy} stroke={stroke} strokeWidth={2} markerEnd={marker} />
      if (pa.r === pb.r && pb.c === pa.c - 1 && !doubly) {
        // Reversed link to the left neighbour: a short hook under the boxes.
        const tx = b.x + nodeW / 2
        return <path key={`n${from}`} d={`M${sx} ${a.y + NH - 4} C ${sx} ${a.y + NH + 26}, ${tx} ${b.y + NH + 26}, ${tx} ${b.y + NH + 3}`} fill="none" stroke={stroke} strokeWidth={2} markerEnd={marker} />
      }
      const tx = b.x + nodeW / 2
      const below = pb.r >= pa.r
      const ty = below && pb.r > pa.r ? b.y - 3 : b.y + NH + 3
      const bend = pa.r === pb.r ? 46 + Math.abs(pb.c - pa.c) * 6 : 0
      const c1 = pa.r === pb.r ? `${sx} ${a.y + NH + bend}` : `${sx} ${(sy + ty) / 2}`
      const c2 = pa.r === pb.r ? `${tx} ${b.y + NH + bend}` : `${tx} ${(sy + ty) / 2}`
      return <path key={`n${from}`} d={`M${sx} ${pa.r === pb.r ? a.y + NH - 4 : sy} C ${c1}, ${c2}, ${tx} ${ty}`} fill="none" stroke={stroke} strokeWidth={2} markerEnd={marker} />
    }
    // prev: from the left cell to the right edge of the previous node
    const sx = a.x + PW / 2
    if (pa.r === pb.r && pb.c === pa.c - 1) return <line key={`p${from}`} x1={sx} y1={sy} x2={b.x + nodeW + 3} y2={b.y + NH / 2 + dy} stroke={stroke} strokeWidth={2} markerEnd={marker} />
    const tx = b.x + nodeW / 2
    return <path key={`p${from}`} d={`M${sx} ${a.y - 2} C ${sx} ${a.y - 40}, ${tx} ${b.y - 40}, ${tx} ${b.y - 3}`} fill="none" stroke={stroke} strokeWidth={2} markerEnd={marker} />
  }

  const legend: LegendItem[] = [{ label: 'Live pointer', ring: true }, { label: 'Changed this step', className: 'cell--write' }]
  if (ids.some(id => !onHead.has(id)) && st.layout !== 'chain') legend.push({ label: 'Not linked from head', className: 'cell--a' })

  return (
    <Frame
      w={Math.max(W, 220)} h={Math.max(H, 120)} label={`Linked list: ${headChain.map(id => st.nodes[String(id)]).join(' → ') || 'empty'}`}
      legend={legend}
      after={<><NullPointers pointers={st.pointers} /><ExtrasRows extras={st.extras} /></>}
      note={
        <StageNote>
          <span>{doubly ? 'Doubly linked list' : st.circular ? 'Circular linked list' : 'Singly linked list'}</span>
          <span>{ids.length} {ids.length === 1 ? 'node' : 'nodes'}{ids.length !== headChain.length ? `, ${headChain.length} reachable from head` : ''}</span>
        </StageNote>
      }
    >
      <ArrowDefs />
      {ids.length === 0 && <text x={W / 2} y={TOP + NH / 2} textAnchor="middle" fontSize={14} fontFamily={SVG_FONT} fill="var(--pencil)">head = NULL (empty list)</text>}
      {ids.map(id => { const n = st.next[String(id)]; return n != null && pos.has(n) ? arrow(id, n, 'next') : null })}
      {doubly && ids.map(id => { const p = st.prev?.[String(id)]; return p != null && pos.has(p) ? arrow(id, p, 'prev') : null })}
      {ids.map(id => {
        const { x, y } = xy(id)
        const red = changed.has(id)
        const detached = !onHead.has(id) && st.layout !== 'chain'
        const stroke = red ? 'var(--red)' : detached ? 'var(--pencil)' : 'var(--ink)'
        const fill = red ? 'var(--red-wash)' : 'var(--surface)'
        const vx = x + (doubly ? PW : 0)
        const nextNull = (st.next[String(id)] ?? null) === null
        const prevNull = doubly && (st.prev?.[String(id)] ?? null) === null
        const names = labels.get(id) || []
        return (
          <g key={id}>
            <rect x={x} y={y} width={nodeW} height={NH} rx={3} fill={fill} stroke={stroke} strokeWidth={2} strokeDasharray={detached ? '5 4' : undefined} />
            <line x1={vx + nw} y1={y} x2={vx + nw} y2={y + NH} stroke={stroke} strokeWidth={1.5} />
            {doubly && <line x1={vx} y1={y} x2={vx} y2={y + NH} stroke={stroke} strokeWidth={1.5} />}
            <text x={vx + nw / 2} y={y + NH / 2 + 5.5} textAnchor="middle" fontSize={16} fontWeight={700} fontFamily={SVG_FONT} fill={red ? 'var(--red)' : 'var(--ink)'}>{tok(st.nodes[String(id)])}</text>
            {nextNull && <line x1={vx + nw + 3} y1={y + NH - 4} x2={vx + nw + PW - 3} y2={y + 4} stroke="var(--pencil)" strokeWidth={1.5}><title>next = NULL</title></line>}
            {prevNull && <line x1={x + 3} y1={y + NH - 4} x2={x + PW - 3} y2={y + 4} stroke="var(--pencil)" strokeWidth={1.5}><title>prev = NULL</title></line>}
            {names.map((name, i) => (
              <text key={name} x={vx + nw / 2} y={y - 10 - i * 15} textAnchor="middle" fontSize={12} fontWeight={700} fontFamily={SVG_FONT}
                fill={name === live ? 'var(--red)' : name === 'head' || name === 'tail' ? 'var(--pencil)' : 'var(--ink-2)'}>{name}</text>
            ))}
            {liveId === id && <SvgPenRing cx={vx + nw / 2} cy={y + NH / 2} r={nw / 2 + 9} mark={`${stepIdx}-${id}`} />}
          </g>
        )
      })}
    </Frame>
  )
}
