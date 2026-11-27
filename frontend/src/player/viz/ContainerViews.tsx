import type { CSSProperties } from 'react'
import { SvgPenRing, StageNote, StageLegend } from './common'
import { SVG_FONT } from './shared'
import { Frame, ArrowDefs, NullPointers, ExtrasRows, livePointer, tok, type Extra } from './StructViews'

// ─── Stacks, queues, deques and plain lists ─────────────────────────────────

interface Container { label: string; kind: 'stack' | 'queue' | 'deque' | 'list' | 'text' | 'value'; values: any; at?: number }

const same = (a: any, b: any) => JSON.stringify(a) === JSON.stringify(b)

/** Stacks stand upright with their top marked; queues run left to right from
 *  front to rear. What was pushed this step is washed red; what was just
 *  popped or dequeued stays as a dashed ghost for one step. */
export function ContainersView({ data, prevData }: { data: { items: Container[]; extras?: Extra[] }; prevData: { items: Container[] } | null }) {
  const items = data.items || []
  const total = items.reduce((n, it) => n + (Array.isArray(it.values) ? it.values.length : 1), 0)
  const cell = total > 30 ? 34 : total > 18 ? 40 : 46
  return (
    <div className="relative flex h-full w-full flex-col pb-14">
      <StageNote>
        {items.filter(it => it.kind !== 'value' && it.kind !== 'text').map(it => (
          <span key={it.label}>{it.label}: {Array.isArray(it.values) ? it.values.length : 0} {it.kind === 'stack' ? 'on the stack' : 'items'}</span>
        ))}
      </StageNote>
      <div className="flex min-h-0 flex-1 flex-wrap content-center items-end justify-center gap-x-12 gap-y-6 overflow-auto px-6 py-4">
        {items.map(it => <ContainerBox key={it.label} it={it} prev={prevData?.items?.find(x => x.label === it.label)} cell={cell} />)}
      </div>
      <ExtrasRows extras={data.extras} />
      <StageLegend items={[{ label: 'Added this step', className: 'cell--write' }, { label: 'Just removed', className: 'cell--a' }]} />
    </div>
  )
}

function diff(kind: Container['kind'], vals: any[], pv: any[] | null) {
  const added = new Set<number>()
  const ghosts: { v: any; at: 'start' | 'end' }[] = []
  if (!pv) return { added, ghosts }
  if (kind === 'stack' || kind === 'list') {
    let k = 0
    while (k < Math.min(vals.length, pv.length) && same(vals[k], pv[k])) k++
    for (let i = k; i < vals.length; i++) added.add(i)
    for (const v of pv.slice(k)) ghosts.push({ v, at: 'end' })
    return { added, ghosts }
  }
  // queue / deque: find how many left the front, then what joined the back.
  for (let lo = 0; lo <= pv.length; lo++) {
    const kept = pv.slice(lo)
    if (kept.length <= vals.length && same(kept, vals.slice(0, kept.length))) {
      for (const v of pv.slice(0, lo)) ghosts.push({ v, at: 'start' })
      for (let i = kept.length; i < vals.length; i++) added.add(i)
      return { added, ghosts }
    }
  }
  // a deque can also change at the front
  for (let k = 1; k <= vals.length; k++) {
    if (same(vals.slice(k), pv)) { for (let i = 0; i < k; i++) added.add(i); return { added, ghosts } }
  }
  for (let k = 1; k <= pv.length; k++) {
    if (same(pv.slice(0, pv.length - k), vals)) { for (const v of pv.slice(pv.length - k)) ghosts.push({ v, at: 'end' }); return { added, ghosts } }
  }
  vals.forEach((_, i) => added.add(i))
  return { added, ghosts }
}

function ContainerBox({ it, prev, cell }: { it: Container; prev?: Container; cell: number }) {
  const box = (v: any, key: string | number, cls = '', style: CSSProperties = {}) => (
    <div key={key} className={`cell ${cls}`} style={{ width: cell, height: cell, fontSize: Math.round(cell * 0.36), ...style }}>{tok(v)}</div>
  )
  const label = <div className="mt-2 text-center text-[13px] font-semibold text-pencil">{it.label}</div>

  if (it.kind === 'value') {
    const changed = prev && !same(prev.values, it.values)
    return (
      <div className="flex flex-col items-center">
        <div className={`cell ${changed ? 'cell--write' : ''}`} style={{ minWidth: cell * 1.4, height: cell, padding: '0 10px', fontSize: Math.round(cell * 0.36) }}>{it.values == null ? '—' : tok(it.values)}</div>
        {label}
      </div>
    )
  }
  if (it.kind === 'text') {
    const s = it.values == null ? '' : String(it.values)
    const ps = prev?.values == null ? '' : String(prev.values)
    const grew = Boolean(prev) && s.length > ps.length && s.startsWith(ps)
    return (
      <div className="flex max-w-full flex-col items-center">
        <div className="flex min-h-[46px] max-w-full items-center break-all rounded-[4px] border-2 border-ink bg-surface px-3 font-mono text-[17px] font-bold tracking-[0.06em] text-ink">
          {s ? <>{grew ? s.slice(0, ps.length) : s}{grew && <span className="text-red">{s.slice(ps.length)}</span>}</> : <span className="text-pencil-soft">empty</span>}
        </div>
        {label}
      </div>
    )
  }

  const vals: any[] = Array.isArray(it.values) ? it.values : []
  const pv: any[] | null = prev && Array.isArray(prev.values) ? prev.values : null
  const { added, ghosts } = diff(it.kind, vals, pv)
  const ghost = (g: { v: any }, i: number) => box(g.v, `g${i}`, 'cell--a', { opacity: 0.5 })
  const n = vals.length

  if (it.kind === 'stack') {
    return (
      <div className="flex flex-col items-center">
        {ghosts.length > 0 && (
          <div className="mb-1 flex flex-col-reverse items-center gap-1">
            {ghosts.map(ghost)}
            <span className="font-mono text-[11px] text-pencil">popped</span>
          </div>
        )}
        <div className="flex flex-col-reverse items-center gap-1 border-x-2 border-b-2 border-ink px-1.5 pb-1.5 pt-2" style={{ minHeight: cell + 16 }}>
          {vals.map((v, i) => (
            <div key={i} className="relative">
              {box(v, i, added.has(i) ? 'cell--write' : '')}
              {i === n - 1 && <span className="absolute left-full top-1/2 ml-2 -translate-y-1/2 whitespace-nowrap font-mono text-[12px] font-bold text-red">← top</span>}
            </div>
          ))}
          {n === 0 && <div className="grid place-items-center font-mono text-[12px] text-pencil-soft" style={{ width: cell, height: cell }}>empty</div>}
        </div>
        {label}
      </div>
    )
  }

  const queue = it.kind === 'queue' || it.kind === 'deque'
  return (
    <div className="flex max-w-full flex-col items-center">
      <div className="flex max-w-full flex-wrap items-end justify-center gap-1">
        {ghosts.filter(g => g.at === 'start').map(ghost)}
        {vals.map((v, i) => (
          <div key={i} className="flex flex-col items-center gap-1">
            {queue && <span className="h-4 font-mono text-[11px] font-bold text-red">{i === 0 ? 'front' : i === n - 1 ? (it.kind === 'deque' ? 'back' : 'rear') : ''}</span>}
            {box(v, i, i === it.at ? 'cell--key' : added.has(i) ? 'cell--write' : '')}
          </div>
        ))}
        {ghosts.filter(g => g.at === 'end').map(ghost)}
        {n === 0 && <div className="grid h-[46px] place-items-center rounded-[4px] border-2 border-dashed border-pencil-soft px-3 font-mono text-[12px] text-pencil-soft">empty</div>}
      </div>
      {label}
    </div>
  )
}

// ─── Hash table with separate chaining ──────────────────────────────────────

interface HashState { buckets: { id: number | null; val: any }[][]; pointers?: Record<string, number | null>; extras?: Extra[] }

export function HashTableView({ data, prevData, stepIdx }: { data: HashState; prevData: HashState | null; stepIdx: number }) {
  const buckets = data.buckets || []
  const before = new Map<number, any>()
  for (const b of prevData?.buckets || []) for (const n of b) if (n.id != null) before.set(n.id, n.val)
  const live = livePointer(data.pointers, (data as any).live)
  const liveId = live ? data.pointers![live] : null
  const maxLen = Math.max(1, ...buckets.map(b => b.length))
  const text = (v: any) => (Array.isArray(v) ? `${tok(v[0])}: ${tok(v[1])}` : tok(v))
  // Boxes as wide as the longest "key: value" (mono, ~8px a character at 13px).
  const longest = Math.max(3, ...buckets.flat().map(n => text(n.val).length))
  const BW = 40, CW = Math.max(52, Math.round(longest * 8 + 20)), CH = 34, G = 30, RH = 44
  const W = BW + 16 + maxLen * (CW + G) + 16
  const H = buckets.length * RH + 12
  const count = buckets.reduce((n, b) => n + b.length, 0)
  return (
    <Frame
      w={W} h={Math.max(H, 60)} label={`Hash table with ${buckets.length} buckets and ${count} keys`}
      legend={[{ label: 'Live pointer', ring: true }, { label: 'Changed this step', className: 'cell--write' }]}
      after={<><NullPointers pointers={data.pointers} /><ExtrasRows extras={data.extras} /></>}
      note={<StageNote><span>{buckets.length} buckets</span><span>{count} keys</span><span>load factor {buckets.length ? (count / buckets.length).toFixed(2) : '0'}</span></StageNote>}
    >
      <ArrowDefs />
      {buckets.map((b, i) => {
        const y = 6 + i * RH
        return (
          <g key={i}>
            <rect x={8} y={y} width={BW} height={CH} fill="var(--sheet)" stroke="var(--ink)" strokeWidth={2} />
            <text x={8 + BW / 2} y={y + CH / 2 + 5} textAnchor="middle" fontSize={13} fontWeight={700} fontFamily={SVG_FONT} fill="var(--pencil)">{i}</text>
            {b.length === 0 && <text x={8 + BW + 10} y={y + CH / 2 + 4.5} fontSize={12} fontFamily={SVG_FONT} fill="var(--pencil-soft)">NULL</text>}
            {b.map((n, j) => {
              const x = 8 + BW + G + j * (CW + G)
              const isNew = prevData != null && n.id != null && (!before.has(n.id) || !same(before.get(n.id), n.val))
              const t = text(n.val)
              return (
                <g key={n.id ?? j}>
                  <line x1={j === 0 ? 8 + BW : x - G} y1={y + CH / 2} x2={x - 3} y2={y + CH / 2} stroke="var(--ink-2)" strokeWidth={2} markerEnd="url(#ah-ink)" />
                  <rect x={x} y={y} width={CW} height={CH} rx={3} fill={isNew ? 'var(--red-wash)' : 'var(--surface)'} stroke={isNew ? 'var(--red)' : 'var(--ink)'} strokeWidth={2} />
                  <text x={x + CW / 2} y={y + CH / 2 + 5} textAnchor="middle" fontSize={13} fontWeight={700} fontFamily={SVG_FONT} fill={isNew ? 'var(--red)' : 'var(--ink)'}>{t}</text>
                  {liveId != null && n.id === liveId && <SvgPenRing cx={x + CW / 2} cy={y + CH / 2} r={CW / 2 + 6} mark={`${stepIdx}-${n.id}`} />}
                </g>
              )
            })}
          </g>
        )
      })}
    </Frame>
  )
}

// ─── 2D grid (mazes, rooms, BFS and DFS on a grid) ──────────────────────────

interface GridState { cells: any[][]; visited: boolean[][] | null; nums: (number | null)[][] | null; path?: number[][]; walls?: string[]; extras?: Extra[] }

export function GridView({ data, pointers, stepIdx }: { data: GridState; pointers: Record<string, any>; stepIdx: number }) {
  const cells = data.cells || []
  const rows = cells.length
  const cols = Math.max(0, ...cells.map(r => r.length))
  const walls = new Set((data.walls || ['#']).map(String))
  const size = Math.max(22, Math.min(46, Math.floor(520 / Math.max(rows, cols, 1))))
  const cur: number[] | null = Array.isArray(pointers?.cur) ? pointers.cur : null
  const onPath = new Set((data.path || []).map(p => `${p[0]},${p[1]}`))
  const seen = data.visited ? data.visited.flat().filter(Boolean).length : 0
  return (
    <div className="relative flex h-full w-full flex-col pb-14">
      <StageNote><span>{rows} × {cols} grid</span>{data.visited && <span>{seen} visited</span>}</StageNote>
      <div className="flex min-h-0 flex-1 items-center justify-center overflow-auto p-4">
        <div className="grid" style={{ gridTemplateColumns: `repeat(${cols}, ${size}px)` }}>
          {cells.flatMap((row, i) => row.map((ch, j) => {
            const wall = walls.has(String(ch))
            const vis = data.visited?.[i]?.[j]
            const num = data.nums?.[i]?.[j]
            const isCur = cur != null && cur[0] === i && cur[1] === j
            const letter = typeof ch === 'string' && /[A-Za-z]/.test(ch)
            const path = onPath.has(`${i},${j}`)
            return (
              <div key={`${i}-${j}`} className="relative grid place-items-center font-mono font-bold"
                style={{
                  width: size, height: size, marginLeft: j ? -1.5 : 0, marginTop: i ? -1.5 : 0, border: '1.5px solid var(--rule-strong)', fontSize: Math.round(size * 0.38),
                  background: wall ? 'var(--ink)' : path ? 'var(--red-wash)' : vis ? 'var(--ok-wash)' : 'var(--surface)',
                  color: wall ? 'var(--surface)' : path ? 'var(--red)' : vis ? 'var(--ok)' : 'var(--ink)',
                }}>
                {letter ? ch : num != null ? String(num) : path ? '×' : ''}
                {isCur && (
                  <svg key={stepIdx} aria-hidden className="pointer-events-none absolute overflow-visible" width={size} height={size} style={{ left: 0, top: 0 }}>
                    <SvgPenRing cx={size / 2} cy={size / 2} r={size / 2 + 3} mark={stepIdx} />
                  </svg>
                )}
              </div>
            )
          }))}
        </div>
      </div>
      <ExtrasRows extras={data.extras} />
      <StageLegend items={[{ label: 'Current cell', ring: true }, { label: 'Visited', className: 'cell--done' }, { label: 'Wall', style: { background: 'var(--ink)', borderColor: 'var(--ink)' } }]} />
    </div>
  )
}
