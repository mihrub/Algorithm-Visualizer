import type { ReactElement } from 'react'
import { SvgPenRing, StageNote, StageLegend, type LegendItem } from './common'
import { SVG_FONT } from './shared'
import type { TraceStep } from '../../lib/algo'
import { rootLocals, topLocals } from '../../lib/algo'

interface Props { data: any; step: TraceStep; stepIdx: number }

const W = 560, H = 320, R = 17
const MARKERS = ['var(--blue)', 'var(--ok)', 'var(--orange)', 'var(--magenta)', 'var(--teal)']

type Edges = Record<string, [string, any][]>

function edgeList(raw: any): Edges {
  const out: Edges = {}
  if (Array.isArray(raw)) {
    // [{u, v, w}] or [[u, v, w]]
    for (const e of raw) {
      const u = String(e?.u ?? e?.[0]), v = String(e?.v ?? e?.[1]), w = e?.w ?? e?.[2] ?? 1
      if (u === 'undefined' || v === 'undefined') continue
      ;(out[u] ||= []).push([v, w])
    }
    return out
  }
  for (const u in raw || {}) {
    const nb = raw[u]
    if (Array.isArray(nb)) out[u] = nb.map(v => [String(v), 1])
    else if (nb && typeof nb === 'object') out[u] = Object.entries(nb).map(([v, w]) => [String(v), w])
    else out[u] = []
  }
  return out
}

/** Circle layout, or a top-down tree layout when the graph is a rooted tree. */
function layout(keys: string[], edges: Edges, directed: boolean): Record<string, { x: number; y: number }> {
  const pos: Record<string, { x: number; y: number }> = {}
  const indeg: Record<string, number> = Object.fromEntries(keys.map(k => [k, 0]))
  for (const u in edges) for (const [v] of edges[u]) if (v in indeg) indeg[v]++
  const roots = keys.filter(k => indeg[k] === 0)
  // A rooted tree, or a forest of them (Huffman's trees before they merge).
  const isTree = directed && roots.length >= 1 && keys.every(k => indeg[k] <= 1) && keys.length > 2
    && Object.values(edges).some(list => list.length > 0)

  if (isTree) {
    const depth: Record<string, number> = {}
    const slot: Record<string, number> = {}
    let next = 0
    const walk = (k: string, d: number, seen: Set<string>) => {
      if (seen.has(k)) return
      seen.add(k)
      depth[k] = d
      const kids = (edges[k] || []).map(([v]) => v).filter(v => v in indeg)
      if (kids.length === 0) { slot[k] = next++; return }
      kids.forEach(c => walk(c, d + 1, seen))
      const s = kids.map(c => slot[c]).filter(x => x !== undefined)
      slot[k] = s.length ? (Math.min(...s) + Math.max(...s)) / 2 : next++
    }
    const seen = new Set<string>()
    roots.forEach(r => walk(r, 0, seen))
    const maxD = Math.max(1, ...Object.values(depth))
    const cols = Math.max(1, next)
    for (const k of keys) {
      pos[k] = {
        x: 40 + ((slot[k] ?? 0) + 0.5) * ((W - 80) / cols),
        y: 50 + (depth[k] ?? 0) * ((H - 110) / maxD),
      }
    }
    return pos
  }

  const n = keys.length
  const rx = Math.min(215, 120 + n * 14), ry = Math.min(118, 80 + n * 6)
  keys.forEach((k, i) => {
    const a = (i / n) * Math.PI * 2 - Math.PI / 2
    pos[k] = { x: W / 2 + rx * Math.cos(a), y: H / 2 + 4 + ry * Math.sin(a) }
  })
  return pos
}

export default function GraphView({ data, step, stepIdx }: Props) {
  const g = data || {}
  const edges = edgeList(g.edges ?? g.residual ?? {})
  const mst: any[] = Array.isArray(g.mst) ? g.mst : []
  const ptr = step.pointers || {}
  const locals = topLocals(step)
  const root = rootLocals(step)
  const params = root.params && typeof root.params === 'object' ? root.params : root

  const keySet = new Set<string>(Object.keys(g.nodes || {}))
  for (const u in edges) { keySet.add(u); for (const [v] of edges[u]) keySet.add(v) }
  const keys = [...keySet]

  // Directed unless every edge has its reverse with the same weight.
  const explicit = g.directed ?? g.is_directed ?? params.directed ?? params.is_directed
  let symmetric = true
  outer: for (const u in edges) for (const [v, w] of edges[u]) {
    const back = edges[v]?.find(([x]) => x === u)
    if (!back || back[1] !== w) { symmetric = false; break outer }
  }
  // An edge list ({u, v, w}) names each undirected edge once (Kruskal), so it is undirected by default.
  const fromList = Array.isArray(g.edges)
  const directed = explicit !== undefined ? Boolean(explicit) : fromList ? false : !symmetric
  const weighted = Object.values(edges).some(list => list.some(([, w]) => w !== 1))
  const pos = layout(keys, edges, directed)

  const toSet = (v: any) => new Set<string>((Array.isArray(v) ? v : v && typeof v === 'object' ? Object.keys(v) : []).map(String))
  const visited = new Set([...toSet(locals.visited), ...toSet(g.visited)])
  const frontier = new Set([...toSet(locals.stack), ...toSet(locals.queue), ...toSet(locals.q)])
  const onPath = new Set([...toSet(locals.path), ...toSet(g.path)])
  const order = new Set([...toSet(locals.result), ...toSet(g.result)])

  const strPtr = (k: string) => (ptr[k] !== undefined && ptr[k] !== null ? String(ptr[k]) : undefined)
  const liveNode = strPtr('current') ?? strPtr('node') ?? strPtr('u')
  const otherNode = strPtr('neighbor') ?? strPtr('nbr') ?? strPtr('v')
  const startNode = strPtr('start')

  const colorMap = [locals.color, root.color, g.color].find(c => c && typeof c === 'object' && !Array.isArray(c)) || {}

  const drawn = new Set<string>()
  const lines: ReactElement[] = []
  const badges: ReactElement[] = []
  let ei = 0
  for (const u in edges) {
    for (const [v, w] of edges[u]) {
      const key = directed ? `${u}->${v}` : [u, v].sort().join('--')
      if (drawn.has(key) || !pos[u] || !pos[v]) continue
      drawn.add(key)
      ei++
      const live = (liveNode === u && otherNode === v) || (!directed && liveNode === v && otherNode === u)
      const inMst = mst.some((e: any) => (String(e?.[0]) === u && String(e?.[1]) === v) || (String(e?.[0]) === v && String(e?.[1]) === u))
      const both = visited.has(u) && visited.has(v)
      const stroke = live ? 'var(--red)' : inMst ? 'var(--ok)' : both ? 'var(--ink-2)' : 'var(--pencil-soft)'
      const sw = live ? 3.25 : inMst ? 3 : both ? 2 : 1.75

      const dx = pos[v].x - pos[u].x, dy = pos[v].y - pos[u].y
      const d = Math.hypot(dx, dy) || 1
      const ux = dx / d, uy = dy / d
      // A directed pair (u→v and v→u, as in a residual graph) bends apart so
      // neither line nor its capacity badge sits on top of the other.
      const paired = directed && edges[v]?.some(([x]) => x === u)
      const bend = paired ? 16 : 0
      const nx = -uy * bend, ny = ux * bend
      const x1 = pos[u].x + ux * R + nx * 0.35, y1 = pos[u].y + uy * R + ny * 0.35
      const x2 = pos[v].x - ux * (R + (directed ? 3 : 0)) + nx * 0.35, y2 = pos[v].y - uy * (R + (directed ? 3 : 0)) + ny * 0.35
      const cx = (x1 + x2) / 2 + nx, cy = (y1 + y2) / 2 + ny
      const marker = directed ? `url(#arr-${live ? 'live' : inMst ? 'ok' : 'base'})` : undefined
      const title = <title>{`${u} ${directed ? '→' : '–'} ${v}${weighted ? ` (weight ${w})` : ''}`}</title>
      lines.push(
        paired ? (
          <path key={key} d={`M${x1} ${y1} Q${cx} ${cy} ${x2} ${y2}`} fill="none" stroke={stroke} strokeWidth={sw} markerEnd={marker} style={{ transition: 'stroke 180ms, stroke-width 180ms' }}>{title}</path>
        ) : (
          <line key={key} x1={x1} y1={y1} x2={x2} y2={y2} stroke={stroke} strokeWidth={sw} markerEnd={marker} style={{ transition: 'stroke 180ms, stroke-width 180ms' }}>{title}</line>
        )
      )
      if (weighted) {
        const f = paired ? 0.5 : ei % 2 ? 0.5 : 0.42
        // On a bent edge the quadratic's midpoint sits halfway to the control point.
        const bx = paired ? (x1 + x2) / 4 + cx / 2 : x1 + (x2 - x1) * f
        const by = paired ? (y1 + y2) / 4 + cy / 2 : y1 + (y2 - y1) * f
        const label = String(w === 999999 ? '∞' : w)
        const bw = Math.max(22, label.length * 7.5 + 10)
        badges.push(
          <g key={`b-${key}`}>
            <rect x={bx - bw / 2} y={by - 9} width={bw} height={18} rx={4} fill="var(--surface)" stroke={live ? 'var(--red)' : 'var(--rule)'} strokeWidth={1.5} />
            <text x={bx} y={by + 4.5} textAnchor="middle" fontSize={12} fontWeight={700} fontFamily={SVG_FONT} fill={live ? 'var(--red)' : 'var(--ink)'}>{label}</text>
          </g>
        )
      }
    }
  }

  const legend: LegendItem[] = [
    { label: 'Live node / edge', ring: true },
    { label: 'Visited', className: 'cell--done' },
  ]
  if (frontier.size) legend.push({ label: 'In stack / queue', className: 'cell--a' })
  if (otherNode) legend.push({ label: 'Neighbour', className: 'cell--compare' })
  if (mst.length) legend.push({ label: 'In tree', style: { borderColor: 'var(--ok)', background: 'var(--ok)' } })

  // nodes holds dist (Dijkstra, Bellman-Ford) or parent (union-find): only numbers are distances.
  const nodeVals = g.nodes && typeof g.nodes === 'object' && !Array.isArray(g.nodes) ? g.nodes : null
  const distances = nodeVals && Object.values(nodeVals).some(v => typeof v === 'number') ? nodeVals : null

  return (
    <div className="relative h-full w-full">
      <StageNote>
        <span>{directed ? 'Directed graph' : 'Undirected graph'}</span>
        <span className="font-mono text-[13px] font-medium text-pencil">{keys.length} nodes · {drawn.size} edges</span>
        {order.size > 0 && <span className="font-mono text-[13px] font-medium text-ink-2">order: {[...order].join(' → ')}</span>}
      </StageNote>
      <svg viewBox={`0 0 ${W} ${H}`} className="absolute inset-x-0 top-4 bottom-14 m-auto h-[calc(100%-4.5rem)] w-full" role="img" aria-label={`Graph with ${keys.length} nodes`}>
        <defs>
          {[['base', 'var(--pencil-soft)'], ['live', 'var(--red)'], ['ok', 'var(--ok)']].map(([id, c]) => (
            <marker key={id} id={`arr-${id}`} viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M0 1 L9 5 L0 9 z" fill={c} />
            </marker>
          ))}
        </defs>
        {lines}
        {badges}
        {keys.map(k => {
          const p = pos[k]
          if (!p) return null
          const cIdx = typeof colorMap[k] === 'number' && colorMap[k] > 0 ? colorMap[k] - 1 : -1
          let fill = 'var(--surface)', stroke = 'var(--ink)', text = 'var(--ink)', dash: string | undefined
          if (cIdx >= 0) { stroke = MARKERS[cIdx % MARKERS.length]; fill = 'var(--surface)'; text = stroke }
          else if (otherNode === k) { fill = 'var(--hl)'; text = 'var(--hl-ink)' }
          else if (frontier.has(k)) { dash = '4 3' }
          else if (visited.has(k) || onPath.has(k)) { fill = 'var(--ok-wash)'; stroke = 'var(--ok)'; text = 'var(--ok)' }
          const dist = distances?.[k]
          return (
            <g key={k}>
              <circle cx={p.x} cy={p.y} r={R} fill={fill} stroke={stroke} strokeWidth={cIdx >= 0 ? 3.5 : 2} strokeDasharray={dash} style={{ transition: 'fill 180ms, stroke 180ms' }}>
                <title>{`Node ${k}${dist !== undefined ? `, distance ${dist === 999999 ? '∞' : dist}` : ''}`}</title>
              </circle>
              <text x={p.x} y={p.y + 4.5} textAnchor="middle" fontSize={13} fontWeight={700} fontFamily={SVG_FONT} fill={text}>{k}</text>
              {cIdx >= 0 && <text x={p.x} y={p.y - R - 6} textAnchor="middle" fontSize={11} fontWeight={700} fontFamily={SVG_FONT} fill={stroke}>c{cIdx + 1}</text>}
              {typeof dist === 'number' && (
                <text x={p.x} y={p.y + R + 15} textAnchor="middle" fontSize={11.5} fontWeight={700} fontFamily={SVG_FONT} fill="var(--ink-2)">{dist === 999999 ? '∞' : String(dist)}</text>
              )}
              {startNode === k && dist === undefined && (
                <text x={p.x} y={p.y + R + 15} textAnchor="middle" fontSize={11} fontWeight={600} fill="var(--pencil)">start</text>
              )}
              {liveNode === k && <SvgPenRing cx={p.x} cy={p.y} r={R + 7} mark={`${stepIdx}-${k}`} />}
            </g>
          )
        })}
      </svg>
      <StageLegend items={legend} />
    </div>
  )
}
