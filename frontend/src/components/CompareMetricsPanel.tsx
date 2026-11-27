import type { Algorithm, Trace } from '../lib/algo'
import { complexityOf } from '../lib/algo'

/** Two algorithms on one timeline: counts at the current step, and which one is cheaper. */
export default function CompareMetricsPanel({ algos, traces, index }: { algos: Algorithm[]; traces: Record<string, Trace>; index: number }) {
  if (algos.length < 2) return null
  const m = algos.map(a => {
    const steps = traces[a.id]?.steps || []
    const s = steps[Math.min(index, steps.length - 1)]
    const c = complexityOf(a)
    return { name: a.name, total: steps.length, at: s ? Math.min(index, steps.length - 1) + 1 : 0, cmp: s?.comparisons ?? 0, wr: s?.swaps ?? 0, avg: c.avg, space: c.space, done: index >= steps.length - 1 }
  })
  const lower = (a: number, b: number, i: number) => (a === b ? false : i === 0 ? a < b : b < a)

  const rows: { label: string; v: (x: typeof m[0]) => string; better?: (i: number) => boolean }[] = [
    { label: 'Steps', v: x => `${x.at} / ${x.total}${x.done ? ' · done' : ''}`, better: i => lower(m[0].total, m[1].total, i) },
    { label: 'Comparisons', v: x => String(x.cmp), better: i => lower(m[0].cmp, m[1].cmp, i) },
    { label: 'Writes', v: x => String(x.wr), better: i => lower(m[0].wr, m[1].wr, i) },
    { label: 'Average time', v: x => x.avg },
    { label: 'Extra space', v: x => x.space },
  ]

  return (
    <section aria-label="Comparison" className="shrink-0 overflow-x-auto border-t-[1.5px] border-rule bg-surface px-4 py-3 sm:px-5">
      <table className="w-full min-w-[520px] border-collapse text-[14px]">
        <thead>
          <tr className="border-b-[1.5px] border-rule-strong text-left">
            <th className="w-40 py-1.5 font-semibold text-pencil">On this step</th>
            {m.map((x, i) => (
              <th key={x.name} className="py-1.5 font-bold text-ink">
                <span className="mr-2 inline-grid size-5 place-items-center rounded bg-ink align-[-3px] font-mono text-[11px] text-surface">{i === 0 ? 'A' : 'B'}</span>{x.name}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map(r => (
            <tr key={r.label} className="border-b border-rule last:border-0">
              <th scope="row" className="py-1.5 text-left font-semibold text-pencil">{r.label}</th>
              {m.map((x, i) => {
                const win = r.better?.(i)
                return (
                  <td key={i} className={`py-1.5 font-mono ${win ? 'font-bold text-ok' : 'text-ink'}`}>
                    {r.v(x)}{win && <span className="ml-2 font-sans text-[12px] font-semibold">fewer</span>}
                  </td>
                )
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  )
}
