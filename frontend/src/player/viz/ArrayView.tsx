import { motion } from 'framer-motion'
import { PenRing, GridSnap, StageNote, StageLegend, type LegendItem } from './common'
import type { TraceStep } from '../../lib/algo'
import { formatValue } from '../../lib/algo'
import { useBox } from '../../lib/useBox'

interface Props {
  arr: any[]
  prevArr?: any[] | null
  step: TraceStep
  stepIdx: number
  keyIds?: number[] | null
}

/** One row of cells on the graph paper. Values that changed on this step are
 *  written in red; compared values are highlighted; the live cell is ringed. */
export default function ArrayView({ arr, prevArr, step, stepIdx, keyIds }: Props) {
  const ptrs = step.pointers || {}
  const n = arr.length
  const [boxRef, box] = useBox<HTMLDivElement>()
  // Largest cell that keeps the whole row on the stage: 60px (three squares) down to 28px.
  const avail = Math.max(240, (box.w || 900) - 48)
  let size = 60, gap = 20
  for (const [s, g] of [[60, 20], [52, 12], [44, 8], [36, 6], [30, 4], [28, 3]] as const) {
    size = s; gap = g
    if (n * s + (n - 1) * g <= avail) break
  }
  const scalar = arr.every(v => typeof v !== 'object' || v === null)

  const low = num(ptrs.low ?? ptrs.l)
  const high = num(ptrs.high ?? ptrs.r)
  const mid = num(ptrs.mid ?? ptrs.m)
  const pivot = num(ptrs.pivot ?? ptrs.pi)
  const k = num(ptrs.k)
  const activeFn = step.call_stack?.[step.call_stack.length - 1]?.func_name || ''
  const depth = Math.max(0, (step.call_stack?.length || 1) - 1)
  const isMerge = /merge/i.test(activeFn) && !/sort/i.test(activeFn)
  const isDC = low !== undefined || mid !== undefined || pivot !== undefined || isMerge
  const hasRange = isDC && low !== undefined && high !== undefined && low <= high && high < n
  const hasDivide = hasRange && mid !== undefined && mid >= low! && mid < high!

  // Cells written by this step: compare against the previous step's array.
  const written = new Set<number>()
  if (prevArr && prevArr.length === n) {
    for (let i = 0; i < n; i++) if (JSON.stringify(prevArr[i]) !== JSON.stringify(arr[i])) written.add(i)
  }
  const compared = new Set<number>([ptrs.left, ptrs.right, ptrs.min_idx].filter((x): x is number => typeof x === 'number'))

  const liveIdx =
    written.size > 0 ? [...written][0]
    : isMerge && k !== undefined ? k
    : firstIdx([ptrs.right, ptrs.j, ptrs.i, mid, ptrs.left], n)

  let note: string | null = null
  if (hasRange && isMerge) note = `Merging [${low}..${mid ?? '·'}] and [${mid !== undefined ? mid + 1 : '·'}..${high}] into [${low}..${high}]`
  else if (hasDivide) note = `Splitting [${low}..${high}] at mid ${mid}`
  else if (hasRange) note = `Working on [${low}..${high}]`

  const legend: LegendItem[] = [
    { label: 'Live step', ring: true },
    { label: 'Written this step', className: 'cell--write' },
    { label: 'Compared', className: 'cell--compare' },
  ]
  if (mid !== undefined || pivot !== undefined) legend.push({ label: pivot !== undefined ? 'Pivot' : 'Mid', className: 'cell--key' })

  return (
    <div ref={boxRef} className="relative h-full w-full">
      <StageNote lead={note || undefined}>{depth > 0 && <span>depth {depth}</span>}</StageNote>
      <GridSnap>
        <div className="flex items-start" style={{ gap }}>
          {arr.map((val, idx) => {
            const labels: { t: string; live?: boolean }[] = []
            if (isDC && low === idx) labels.push({ t: 'low' })
            if (mid === idx) labels.push({ t: 'mid' })
            else if (pivot === idx) labels.push({ t: 'pivot' })
            if (isDC && high === idx) labels.push({ t: 'high' })
            if (ptrs.min_idx === idx) labels.push({ t: 'min' })
            // In merge(), i and j index the temporary L and R halves, not arr.
            if (!isMerge && ptrs.i === idx && !(isDC && low === idx)) labels.push({ t: 'i' })
            if (!isMerge && ptrs.j === idx && !(isDC && high === idx)) labels.push({ t: 'j' })
            if (k === idx) labels.push({ t: 'k' })
            // Names only the data-structure set uses (queues, stacks, ternary search, inserts).
            for (const name of ['front', 'rear', 'top', 'mid1', 'mid2', 'mid3', 'pos'] as const) if (ptrs[name] === idx) labels.push({ t: name })
            const isLive = idx === liveIdx
            if (isLive && labels.length) labels[labels.length - 1].live = true

            const outOfRange = hasRange && (idx < low! || idx > high!)
            let cls = ''
            if (written.has(idx)) cls = 'cell--write'
            else if (compared.has(idx)) cls = 'cell--compare'
            else if (mid === idx || pivot === idx) cls = 'cell--key'
            else if (outOfRange) cls = 'cell--dim'

            const text = typeof val === 'number' || typeof val === 'string' ? String(val === 999999 ? '∞' : val) : formatValue(val)
            const fontSize = text.length > 5 ? Math.max(11, size * 0.22) : text.length > 3 ? size * 0.3 : size * 0.4

            return (
              <div key={keyIds?.[idx] ?? idx} className="flex flex-col items-center" style={{ minWidth: size }}>
                <div className="mb-1.5 flex h-8 w-[calc(100%+12px)] flex-wrap content-end items-end justify-center gap-x-1 leading-none">
                  {labels.map(l => (
                    <span key={l.t} className={`ptr ${l.live ? 'ptr--live' : ''}`}>{l.t}</span>
                  ))}
                </div>
                <motion.div
                  layout="position"
                  transition={{ type: 'spring', stiffness: 520, damping: 38 }}
                  className={`cell ${cls}`}
                  style={scalar ? { width: size, height: size, fontSize } : { minWidth: size, height: size, padding: '0 8px', fontSize: Math.min(14, size * 0.3), whiteSpace: 'nowrap' }}
                  title={`[${idx}] = ${text}`}
                >
                  {text}
                  {isLive && <PenRing w={size} h={size} pad={7} mark={`${stepIdx}-${idx}`} />}
                </motion.div>
                <span className="mt-1 h-4 font-mono text-[12px] leading-4 text-pencil">{idx}</span>
              </div>
            )
          })}
        </div>
        {hasDivide && (
          // The two halves as ink brackets under the cells, the way the textbook draws a split.
          <div className="relative mt-2 h-9" aria-hidden>
            {([[low!, mid!, 'left'], [mid! + 1, high!, 'right']] as const).map(([a, b, name]) => (
              <div key={name} className="absolute top-0 flex flex-col items-center" style={{ left: a * (size + gap), width: (b - a + 1) * (size + gap) - gap }}>
                <div className="h-2 w-full border-x-2 border-b-2 border-ink" />
                <span className="mt-1 font-mono text-[12px] font-bold text-ink-2">{name} [{a}..{b}]</span>
              </div>
            ))}
          </div>
        )}
      </GridSnap>
      <StageLegend items={legend} />
    </div>
  )
}

function num(v: any): number | undefined {
  return typeof v === 'number' && Number.isFinite(v) ? v : undefined
}

function firstIdx(cands: any[], n: number): number | undefined {
  for (const c of cands) if (typeof c === 'number' && c >= 0 && c < n) return c
  return undefined
}
