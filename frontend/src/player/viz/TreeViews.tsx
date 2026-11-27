import type { ReactNode } from 'react'
import { SvgPenRing, PenRing, StageNote, StageLegend, GridSnap, type LegendItem } from './common'
import { SVG_FONT } from './shared'
import type { TraceStep } from '../../lib/algo'
import { rootLocals, topLocals } from '../../lib/algo'

const W = 560, H = 290

type NodeState = 'base' | 'live' | 'compare' | 'write' | 'done' | 'a' | 'dim' | 'key'

const NODE: Record<NodeState, { fill: string; stroke: string; text: string; sw: number }> = {
  base: { fill: 'var(--surface)', stroke: 'var(--ink)', text: 'var(--ink)', sw: 2 },
  live: { fill: 'var(--surface)', stroke: 'var(--ink)', text: 'var(--ink)', sw: 2.5 },
  compare: { fill: 'var(--hl)', stroke: 'var(--ink)', text: 'var(--hl-ink)', sw: 2 },
  write: { fill: 'var(--red-wash)', stroke: 'var(--red)', text: 'var(--red)', sw: 2.5 },
  done: { fill: 'var(--ok-wash)', stroke: 'var(--ok)', text: 'var(--ok)', sw: 2 },
  a: { fill: 'var(--surface)', stroke: 'var(--ink)', text: 'var(--ink)', sw: 2 },
  dim: { fill: 'transparent', stroke: 'var(--pencil-soft)', text: 'var(--pencil)', sw: 1.5 },
  key: { fill: 'var(--ink)', stroke: 'var(--ink)', text: 'var(--surface)', sw: 2 },
}
const CELL: Record<NodeState, string> = {
  base: '', live: '', compare: 'cell--compare', write: 'cell--write', done: 'cell--done', a: 'cell--a', dim: 'cell--dim', key: 'cell--key',
}

function TreeSvg({ children, label }: { children: ReactNode; label: string }) {
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-full w-full" role="img" aria-label={label}>
      {children}
    </svg>
  )
}

function Node({ x, y, r, value, index, state, live, mark, tag }: {
  x: number; y: number; r: number; value: any; index: number | string; state: NodeState; live?: boolean; mark: string; tag?: string
}) {
  const s = NODE[state]
  return (
    <g>
      <circle cx={x} cy={y} r={r} fill={s.fill} stroke={s.stroke} strokeWidth={s.sw} strokeDasharray={state === 'dim' || state === 'a' ? '4 3' : undefined} style={{ transition: 'fill 180ms, stroke 180ms' }}>
        <title>{`[${index}] = ${value}`}</title>
      </circle>
      <text x={x} y={y + 4.5} textAnchor="middle" fontSize={r > 15 ? 13 : 11.5} fontWeight={700} fontFamily={SVG_FONT} fill={s.text}>{String(value)}</text>
      <text x={x} y={y + r + 13} textAnchor="middle" fontSize={10.5} fontFamily={SVG_FONT} fill="var(--pencil)">{index}</text>
      {tag && <text x={x} y={y - r - 6} textAnchor="middle" fontSize={11} fontWeight={700} fontFamily={SVG_FONT} fill={live ? 'var(--red)' : 'var(--ink-2)'}>{tag}</text>}
      {live && <SvgPenRing cx={x} cy={y} r={r + 7} mark={mark} />}
    </g>
  )
}

function changedIdx(arr: any[], prev?: any[] | null): Set<number> {
  const out = new Set<number>()
  if (prev && prev.length === arr.length) arr.forEach((v, i) => { if (JSON.stringify(v) !== JSON.stringify(prev[i])) out.add(i) })
  return out
}

// ─── Binary heap ────────────────────────────────────────────────────────────

export function HeapView({ arr, prevArr, step, stepIdx }: { arr: number[]; prevArr?: any[] | null; step: TraceStep; stepIdx: number }) {
  const ptrs = step.pointers || {}
  const top = topLocals(step), root = rootLocals(step)
  const n = arr.length
  // Insert/delete traces name their indices cur and parent; the whole array is the heap.
  const ops = 'cur' in ptrs || 'parent' in ptrs
  let heapSize = n
  if (ops) heapSize = n
  else if (typeof ptrs.n === 'number') heapSize = ptrs.n
  else if (typeof top.n === 'number') heapSize = top.n
  else if (typeof root.n === 'number') heapSize = root.n

  const iIdx = ops ? ptrs.cur : ptrs.i ?? top.i, largest = ops ? ptrs.parent : ptrs.largest ?? top.largest
  const lIdx = ptrs.l ?? ptrs.left ?? top.l, rIdx = ptrs.r ?? ptrs.right ?? top.r
  const written = changedIdx(arr, prevArr)
  const live = written.size ? [...written][0] : typeof largest === 'number' ? largest : iIdx

  const levels = Math.floor(Math.log2(Math.max(1, n))) + 1
  const lh = Math.min(62, (H - 70) / Math.max(1, levels - 1))
  const pos = arr.map((_, k) => {
    const lvl = Math.floor(Math.log2(k + 1)), p = k - ((1 << lvl) - 1), cnt = 1 << lvl
    return { x: (W / (cnt + 1)) * (p + 1), y: 32 + lvl * lh }
  })
  const state = (k: number): NodeState =>
    written.has(k) ? 'write' : k >= heapSize ? 'done' : k === largest ? 'compare' : k === lIdx || k === rIdx ? 'a' : 'base'
  const tag = (k: number) => [k === iIdx && (ops ? 'cur' : 'i'), k === largest && k !== iIdx && (ops ? 'parent' : 'largest'), k === lIdx && 'l', k === rIdx && 'r'].filter(Boolean).join(' ')
  const r = n > 10 ? 14 : 17

  const legend: LegendItem[] = ops
    ? [{ label: 'Live node', ring: true }, { label: 'Swapped this step', className: 'cell--write' }, { label: 'Parent compared', className: 'cell--compare' }, { label: 'Children', className: 'cell--a' }]
    : [
      { label: 'Live node', ring: true }, { label: 'Swapped this step', className: 'cell--write' },
      { label: 'Largest so far', className: 'cell--compare' }, { label: 'Children', className: 'cell--a' }, { label: 'Sorted', className: 'cell--done' },
    ]

  return (
    <div className="relative flex h-full w-full flex-col">
      <StageNote>
        <span>Heap size {heapSize} of {n}</span>
        {heapSize < n && <span className="font-mono text-[13px] font-medium text-ok">{n - heapSize} sorted</span>}
        <span className="font-mono text-[13px] font-medium text-pencil">children of i: 2i+1, 2i+2</span>
      </StageNote>
      <div className="min-h-0 flex-1 pt-4">
        <TreeSvg label={`Heap of ${n} nodes`}>
          {arr.map((_, k) => {
            if (k === 0) return null
            const p = Math.floor((k - 1) / 2)
            const hot = (p === iIdx && (k === lIdx || k === rIdx || k === largest)) || written.has(k) && written.has(p)
            return <line key={`e${k}`} x1={pos[p].x} y1={pos[p].y} x2={pos[k].x} y2={pos[k].y} stroke={hot ? 'var(--red)' : k < heapSize ? 'var(--ink-2)' : 'var(--pencil-soft)'} strokeWidth={hot ? 3 : 1.75} strokeDasharray={k < heapSize ? undefined : '4 3'} />
          })}
          {arr.map((v, k) => <Node key={k} x={pos[k].x} y={pos[k].y} r={r} value={v} index={k} state={state(k)} live={k === live} tag={tag(k)} mark={`${stepIdx}-${k}`} />)}
        </TreeSvg>
      </div>
      <div className="flex justify-center gap-1 pb-16">
        {arr.map((v, k) => (
          <div key={k} className="flex flex-col items-center">
            <div className={`cell ${CELL[state(k)]}`} style={{ width: 36, height: 36, fontSize: 13 }}>
              {v}
              {k === live && <PenRing w={36} h={36} pad={6} mark={`a${stepIdx}-${k}`} />}
            </div>
            <span className="mt-0.5 font-mono text-[11px] text-pencil">{k}</span>
          </div>
        ))}
      </div>
      <StageLegend items={legend} />
    </div>
  )
}

// ─── Segment tree (iterative, 1-indexed: root at 1, leaves at n..2n-1) ──────

export function SegmentTreeView({ arr, prevArr, step, stepIdx }: { arr: number[]; prevArr?: any[] | null; step: TraceStep; stepIdx: number }) {
  if (arr.length < 2) return null
  const n = Math.floor(arr.length / 2)
  const ptrs = step.pointers || {}
  const iP = typeof ptrs.i === 'number' ? ptrs.i : undefined
  const lP = typeof ptrs.l === 'number' ? ptrs.l : undefined
  const rP = typeof ptrs.r === 'number' ? ptrs.r : undefined
  const written = changedIdx(arr, prevArr)
  const maxLvl = Math.floor(Math.log2(arr.length - 1))
  const lh = Math.min(62, (H - 70) / Math.max(1, maxLvl))
  const pos: Record<number, { x: number; y: number }> = {}
  for (let i = 1; i < arr.length; i++) {
    const lvl = Math.floor(Math.log2(i)), p = i - (1 << lvl), cnt = 1 << lvl
    pos[i] = { x: (W / (cnt + 1)) * (p + 1), y: 32 + lvl * lh }
  }
  const live = written.size ? [...written][0] : iP
  const state = (i: number): NodeState => written.has(i) ? 'write' : i === lP || i === rP ? 'compare' : 'base'
  const r = arr.length > 12 ? 14 : 17

  return (
    <div className="relative h-full w-full">
      <StageNote>
        <span>{n} leaves, {arr.length - 1} nodes</span>
        <span className="font-mono text-[13px] font-medium text-pencil">children of i: 2i, 2i+1</span>
      </StageNote>
      <div className="absolute inset-x-0 top-4 bottom-14">
        <TreeSvg label={`Segment tree with ${n} leaves`}>
          {Object.keys(pos).map(Number).filter(i => i >= 2).map(i => {
            const p = i >> 1
            const hot = i === live || p === live
            return <line key={`e${i}`} x1={pos[p].x} y1={pos[p].y} x2={pos[i].x} y2={pos[i].y} stroke={hot ? 'var(--red)' : 'var(--ink-2)'} strokeWidth={hot ? 3 : 1.75} />
          })}
          {Object.keys(pos).map(Number).map(i => (
            <Node key={i} x={pos[i].x} y={pos[i].y} r={r} value={arr[i]} index={i} state={state(i)} live={i === live} tag={i === lP ? 'l' : i === rP ? 'r' : undefined} mark={`${stepIdx}-${i}`} />
          ))}
        </TreeSvg>
      </div>
      <StageLegend items={[{ label: 'Live node', ring: true }, { label: 'Updated this step', className: 'cell--write' }, { label: 'Query bound', className: 'cell--compare' }]} />
    </div>
  )
}

// ─── Fenwick tree (1-indexed; index i covers (i − lowbit(i), i]) ────────────

export function FenwickView({ arr, prevArr, step, stepIdx }: { arr: number[]; prevArr?: any[] | null; step: TraceStep; stepIdx: number }) {
  if (arr.length < 2) return null
  const n = arr.length - 1
  const iP = typeof step.pointers?.i === 'number' ? step.pointers.i : undefined
  const written = changedIdx(arr, prevArr)
  const lowbit = (x: number) => x & -x
  const size = n > 14 ? 40 : 48
  const gap = 8
  const unit = size + gap
  const levels = Math.floor(Math.log2(Math.max(1, n))) + 1

  return (
    <div className="relative h-full w-full">
      <StageNote>
        <span>{n} elements</span>
        <span className="font-mono text-[13px] font-medium text-pencil">tree[i] sums the {'{'}lowbit(i){'}'} elements ending at i</span>
      </StageNote>
      <GridSnap>
        <div style={{ width: n * unit - gap }}>
          <div className="flex items-start" style={{ gap }}>
            {Array.from({ length: n }, (_, k) => k + 1).map(i => {
              const isLive = i === iP
              const cls = written.has(i) ? 'cell--write' : isLive ? 'cell--compare' : ''
              return (
                <div key={i} className="flex flex-col items-center" style={{ width: size }}>
                  <div className={`cell ${cls}`} style={{ width: size, height: size, fontSize: 15 }}>
                    {arr[i]}
                    {isLive && <PenRing w={size} h={size} mark={`${stepIdx}-${i}`} />}
                  </div>
                  <span className="mt-1 font-mono text-[12px] text-pencil">{i}</span>
                </div>
              )
            })}
          </div>
          {/* One row per span size (1, 2, 4, 8…): each bar covers the elements tree[i] sums. */}
          <div className="relative mt-2" style={{ height: levels * 14 }} aria-hidden>
            {Array.from({ length: n }, (_, k) => k + 1).map(i => {
              const span = lowbit(i)
              const row = Math.log2(span)
              const isLive = i === iP
              return (
                <div
                  key={i}
                  className="absolute h-[8px] rounded-sm"
                  title={`tree[${i}] sums elements ${i - span + 1}..${i}`}
                  style={{
                    left: (i - span) * unit,
                    width: span * unit - gap,
                    top: row * 14,
                    background: isLive || written.has(i) ? 'var(--red)' : 'var(--ink-2)',
                    opacity: isLive || written.has(i) ? 0.95 : 0.3,
                  }}
                />
              )
            })}
          </div>
        </div>
      </GridSnap>
      <StageLegend items={[{ label: 'Live index', ring: true }, { label: 'Updated this step', className: 'cell--write' }, { label: 'Range summed', style: { background: 'var(--ink-2)', borderColor: 'var(--ink-2)', opacity: 0.45 } }]} />
    </div>
  )
}

// ─── Trie (nested dict; "_end_" marks the end of a word) ────────────────────

interface TrieNode { id: string; ch: string; end: boolean; kids: TrieNode[] }

function toTrie(obj: any, ch = '', path = ''): TrieNode {
  const kids = Object.entries(obj || {})
    .filter(([k, v]) => k !== '_end_' && v && typeof v === 'object')
    .map(([k, v]) => toTrie(v, k, path + k))
  return { id: path || '∅', ch, end: Boolean(obj?._end_), kids }
}

export function TrieView({ data, step, stepIdx }: { data: any; step: TraceStep; stepIdx: number }) {
  const locals = topLocals(step)
  const searching = typeof locals.search_word === 'string'
  const word: string = searching ? locals.search_word : typeof locals.word === 'string' ? locals.word : ''
  const root = toTrie(data)

  // The live node: the deepest existing prefix of the word being inserted or searched.
  let live = '∅'
  let cur = data
  for (const c of word) {
    if (!cur || typeof cur !== 'object' || !(c in cur)) break
    cur = cur[c]
    live = live === '∅' ? c : live + c
  }

  const pos: Record<string, { x: number; y: number }> = {}
  let slot = 0, maxD = 0
  const walk = (n: TrieNode, d: number) => {
    maxD = Math.max(maxD, d)
    if (!n.kids.length) { pos[n.id] = { x: slot++, y: d }; return }
    n.kids.forEach(k => walk(k, d + 1))
    const xs = n.kids.map(k => pos[k.id].x)
    pos[n.id] = { x: (Math.min(...xs) + Math.max(...xs)) / 2, y: d }
  }
  walk(root, 0)
  const cols = Math.max(1, slot)
  const sx = (x: number) => 30 + (x + 0.5) * ((W - 60) / cols)
  const sy = (y: number) => 30 + y * Math.min(52, (H - 60) / Math.max(1, maxD))
  const r = cols > 14 ? 12 : 15

  const nodes: ReactNode[] = [], edges: ReactNode[] = []
  const draw = (n: TrieNode) => {
    const p = pos[n.id]
    const onPath = n.id === '∅' || live.startsWith(n.id)
    for (const k of n.kids) {
      const q = pos[k.id]
      const hot = live.startsWith(k.id)
      edges.push(<line key={`e-${k.id}`} x1={sx(p.x)} y1={sy(p.y)} x2={sx(q.x)} y2={sy(q.y)} stroke={hot ? 'var(--red)' : 'var(--ink-2)'} strokeWidth={hot ? 2.75 : 1.5} />)
      draw(k)
    }
    const state: NodeState = n.end ? 'done' : onPath && n.id !== '∅' ? 'a' : 'base'
    const s = NODE[state]
    nodes.push(
      <g key={n.id}>
        <circle cx={sx(p.x)} cy={sy(p.y)} r={r} fill={s.fill} stroke={s.stroke} strokeWidth={n.end ? 3 : 2}>
          <title>{n.id === '∅' ? 'root' : `prefix "${n.id}"${n.end ? ' (a word)' : ''}`}</title>
        </circle>
        <text x={sx(p.x)} y={sy(p.y) + 4.5} textAnchor="middle" fontSize={13} fontWeight={700} fontFamily={SVG_FONT} fill={s.text}>{n.ch || '∅'}</text>
        {n.id === live && <SvgPenRing cx={sx(p.x)} cy={sy(p.y)} r={r + 6} mark={`${stepIdx}-${n.id}`} />}
      </g>
    )
  }
  draw(root)

  return (
    <div className="relative h-full w-full">
      <StageNote lead={<>{searching ? 'Searching for' : 'Inserting'} <span className="font-mono">“{word}”</span></>}>
        {typeof locals.char === 'string' && <span className="font-mono text-[13px] font-medium text-pencil">char '{locals.char}'</span>}
        {searching && typeof locals.found === 'boolean' && <span className={`font-mono text-[13px] font-bold ${locals.found ? 'text-ok' : 'text-red'}`}>{locals.found ? 'found so far' : 'not found'}</span>}
      </StageNote>
      <div className="absolute inset-x-0 top-4 bottom-14">
        <TreeSvg label="Trie">{edges}{nodes}</TreeSvg>
      </div>
      <StageLegend items={[{ label: 'Live node', ring: true }, { label: 'Current prefix', className: 'cell--a' }, { label: 'End of a word', className: 'cell--done' }]} />
    </div>
  )
}

// ─── Disjoint set (parent-pointer forest) ───────────────────────────────────

export function DisjointSetView({ arr, prevArr, step, stepIdx }: { arr: number[]; prevArr?: any[] | null; step: TraceStep; stepIdx: number }) {
  const n = arr.length
  const ptrs = step.pointers || {}
  const aI = typeof ptrs.i === 'number' ? ptrs.i : undefined
  const aJ = typeof ptrs.j === 'number' ? ptrs.j : undefined
  const written = changedIdx(arr, prevArr)

  const children: Record<number, number[]> = {}
  const roots: number[] = []
  for (let i = 0; i < n; i++) children[i] = []
  for (let i = 0; i < n; i++) {
    if (arr[i] === i || !(arr[i] in children)) roots.push(i)
    else children[arr[i]].push(i)
  }
  let slot = 0
  const xs: Record<number, number> = {}, ds: Record<number, number> = {}
  const walk = (k: number, d: number, seen: Set<number>) => {
    if (seen.has(k)) return
    seen.add(k); ds[k] = d
    const kids = children[k] || []
    if (!kids.length) { xs[k] = slot++; return }
    kids.forEach(c => walk(c, d + 1, seen))
    const s = kids.map(c => xs[c]).filter(x => x !== undefined)
    xs[k] = (Math.min(...s) + Math.max(...s)) / 2
  }
  const seen = new Set<number>()
  roots.forEach(r => walk(r, 0, seen))
  for (let i = 0; i < n; i++) if (!seen.has(i)) { xs[i] = slot++; ds[i] = 0 }
  const cols = Math.max(1, slot), maxD = Math.max(1, ...Object.values(ds))
  const pos = (i: number) => ({ x: 30 + (xs[i] + 0.5) * ((W - 60) / cols), y: 40 + ds[i] * Math.min(70, (H - 90) / maxD) })
  const live = written.size ? [...written][0] : aI
  // A root points at itself, or (in the -1 convention) at no index at all.
  const state = (i: number): NodeState => written.has(i) ? 'write' : i === aJ ? 'compare' : roots.includes(i) ? 'key' : 'base'

  return (
    <div className="relative h-full w-full">
      <StageNote>
        <span>{roots.length} {roots.length === 1 ? 'set' : 'sets'}, {n} elements</span>
      </StageNote>
      <div className="absolute inset-x-0 top-4 bottom-14">
        <TreeSvg label={`${roots.length} disjoint sets`}>
          {arr.map((p, i) => {
            if (p === i || !(p in children)) return null
            const a = pos(p), b = pos(i)
            const hot = written.has(i) || i === aI || i === aJ
            return <line key={`e${i}`} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={hot ? 'var(--red)' : 'var(--ink-2)'} strokeWidth={hot ? 3 : 1.75} />
          })}
          {arr.map((_, i) => { const p = pos(i); return <Node key={i} x={p.x} y={p.y} r={17} value={i} index={`→${arr[i]}`} state={state(i)} live={i === live} mark={`${stepIdx}-${i}`} /> })}
        </TreeSvg>
      </div>
      <StageLegend items={[{ label: 'Live element', ring: true }, { label: 'Parent changed', className: 'cell--write' }, { label: 'Set root', className: 'cell--key' }, { label: 'Other argument', className: 'cell--compare' }]} />
    </div>
  )
}
