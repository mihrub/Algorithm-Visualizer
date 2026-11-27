import { SvgPenRing, StageNote, StageLegend, type LegendItem } from './common'
import { SVG_FONT } from './shared'
import type { TraceStep } from '../../lib/algo'

interface Props { data: any; allSteps: TraceStep[]; step: TraceStep; stepIdx: number; algoId?: string }

type Pt = [number, number]
const W = 560, H = 320, M = 44
const isPt = (p: any): p is Pt => Array.isArray(p) && p.length >= 2 && typeof p[0] === 'number' && typeof p[1] === 'number'
const same = (a: any, b: any) => isPt(a) && isPt(b) && a[0] === b[0] && a[1] === b[1]
const LABELS = 'abcdefghijklmnopqrstuvwxyz'

/** Point sets on real axes: hull in green ink, the line under test in blue,
 *  the point being decided ringed in red. */
export default function PointsView({ data, allSteps, stepIdx, algoId }: Props) {
  const d = data && typeof data === 'object' ? data : {}
  let points: Pt[] = (Array.isArray(d.points) ? d.points : Array.isArray(d) ? d : []).filter(isPt)
  const origin = allSteps.find(s => Array.isArray(s.array_state?.points) && s.array_state.points.length)?.array_state.points.filter(isPt) as Pt[] | undefined
  if (!points.length && origin) points = origin
  const base = origin && origin.length ? origin : points
  const hull: Pt[] = (Array.isArray(d.hull) ? d.hull : []).filter(isPt)
  const left = d.left ?? d.p1, right = d.right ?? d.p2
  const A = d.A, B = d.B, C = d.C ?? d.curr

  if (!points.length) {
    return <div className="grid h-full place-items-center text-pencil">No points in this step.</div>
  }

  const xs = points.map(p => p[0]), ys = points.map(p => p[1])
  const minX = Math.min(0, ...xs), maxX = Math.max(1, ...xs), minY = Math.min(0, ...ys), maxY = Math.max(1, ...ys)
  const sx = (x: number) => M + ((x - minX) / (maxX - minX || 1)) * (W - 2 * M)
  const sy = (y: number) => H - M - ((y - minY) / (maxY - minY || 1)) * (H - 2 * M)

  // Order hull vertices around their centroid so the polygon never self-crosses.
  const ordered = [...hull]
  if (ordered.length >= 3) {
    const cx = ordered.reduce((s, p) => s + p[0], 0) / ordered.length
    const cy = ordered.reduce((s, p) => s + p[1], 0) / ordered.length
    ordered.sort((a, b) => Math.atan2(a[1] - cy, a[0] - cx) - Math.atan2(b[1] - cy, b[0] - cx))
  }

  const ticksX = intTicks(minX, maxX), ticksY = intTicks(minY, maxY)
  const seg = (p: any, q: any, stroke: string, dash?: string, w = 2) =>
    isPt(p) && isPt(q) ? <line x1={sx(p[0])} y1={sy(p[1])} x2={sx(q[0])} y2={sy(q[1])} stroke={stroke} strokeWidth={w} strokeDasharray={dash} strokeLinecap="round" /> : null

  const legend: LegendItem[] = [
    { label: 'Point being decided', ring: true },
    { label: 'Hull vertex', className: 'cell--done' },
    { label: 'Line under test', className: 'cell--a' },
  ]

  return (
    <div className="relative h-full w-full">
      <StageNote lead={algoId === 'line-intersection' ? 'Do segments a–b and c–d cross?' : undefined}>
        {algoId === 'line-intersection' ? null : algoId === 'point-in-polygon' ? (
          <><span>Polygon with {Math.max(0, base.length - 1)} vertices</span><span className="font-mono text-[13px] font-medium text-pencil">testing the last point</span></>
        ) : (
          <><span>{points.length} points</span><span className="font-mono text-[13px] font-medium text-pencil">hull: {hull.length} vertices</span></>
        )}
      </StageNote>
      <svg viewBox={`0 0 ${W} ${H}`} className="absolute inset-x-0 top-4 bottom-14 m-auto h-[calc(100%-4.5rem)] w-full" role="img" aria-label={`${points.length} points, hull of ${hull.length}`}>
        {/* axes */}
        <line x1={M - 12} y1={sy(Math.max(0, minY))} x2={W - M + 12} y2={sy(Math.max(0, minY))} stroke="var(--ink-2)" strokeWidth={1.5} />
        <line x1={sx(Math.max(0, minX))} y1={H - M + 12} x2={sx(Math.max(0, minX))} y2={M - 12} stroke="var(--ink-2)" strokeWidth={1.5} />
        {ticksX.map(t => <text key={`x${t}`} x={sx(t)} y={sy(Math.max(0, minY)) + 16} textAnchor="middle" fontSize={10.5} fontFamily={SVG_FONT} fill="var(--pencil)">{t}</text>)}
        {ticksY.map(t => t !== 0 && <text key={`y${t}`} x={sx(Math.max(0, minX)) - 9} y={sy(t) + 3.5} textAnchor="end" fontSize={10.5} fontFamily={SVG_FONT} fill="var(--pencil)">{t}</text>)}

        {ordered.length > 2 && (
          <polygon points={ordered.map(p => `${sx(p[0])},${sy(p[1])}`).join(' ')} fill="var(--ok-wash)" stroke="var(--ok)" strokeWidth={2.5} strokeLinejoin="round" style={{ transition: 'all 220ms' }} />
        )}
        {ordered.length === 2 && seg(ordered[0], ordered[1], 'var(--ok)', undefined, 2.5)}
        {/* Line intersection: the two segments under test are a–b and c–d. */}
        {algoId === 'line-intersection' && base.length >= 4 && (
          <>
            {seg(base[0], base[1], 'var(--ink)', undefined, 2.5)}
            {seg(base[2], base[3], 'var(--ink)', '7 5', 2.5)}
          </>
        )}
        {seg(left, right, 'var(--ink)', '6 5', 1.75)}
        {seg(A, B, 'var(--ink-2)', '5 4', 2)}
        {seg(A, C, 'var(--ink-2)')}
        {seg(B, C, 'var(--ink-2)')}

        {points.map((p, i) => {
          const onHull = hull.some(h => same(h, p))
          const isC = same(C, p)
          const isEnd = same(A, p) || same(B, p) || same(left, p) || same(right, p)
          const oi = base.findIndex(q => same(q, p))
          const name = LABELS[(oi >= 0 ? oi : i) % LABELS.length]
          const fill = onHull ? 'var(--ok)' : isEnd ? 'var(--ink)' : 'var(--surface)'
          const stroke = onHull ? 'var(--ok)' : 'var(--ink)'
          const x = sx(p[0]), y = sy(p[1])
          return (
            <g key={`${p[0]},${p[1]}`}>
              <circle cx={x} cy={y} r={isC ? 7.5 : 6.5} fill={isC ? 'var(--red)' : fill} stroke={isC ? 'var(--red)' : stroke} strokeWidth={2} style={{ transition: 'fill 180ms' }}>
                <title>{`${name} (${p[0]}, ${p[1]})`}</title>
              </circle>
              <text x={x > W - 110 ? x - 10 : x + 10} y={y - 9} textAnchor={x > W - 110 ? 'end' : 'start'} fontSize={12} fontWeight={700} fontFamily={SVG_FONT} fill={isC ? 'var(--red)' : 'var(--ink)'}>
                {name}<tspan fontWeight={500} fill="var(--pencil)"> ({p[0]},{p[1]})</tspan>
              </text>
              {isC && <SvgPenRing cx={x} cy={y} r={15} mark={`${stepIdx}-${p[0]}-${p[1]}`} />}
            </g>
          )
        })}
      </svg>
      <StageLegend items={legend} />
    </div>
  )
}

function intTicks(lo: number, hi: number): number[] {
  const span = hi - lo
  const stepSize = span <= 10 ? 1 : span <= 20 ? 2 : span <= 50 ? 5 : Math.ceil(span / 10)
  const out: number[] = []
  for (let t = Math.ceil(lo / stepSize) * stepSize; t <= hi; t += stepSize) out.push(t)
  return out
}
