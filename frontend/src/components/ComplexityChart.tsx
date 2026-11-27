import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'
import type { Algorithm } from '../lib/algo'
import { complexityOf } from '../lib/algo'

interface Point { size: number; empirical: number; theoretical: number }

/** Measured operations against the theoretical curve, scaled to meet at the largest n. */
export default function ComplexityChart({ data, algo, loading }: { data: Point[]; algo: Algorithm | null; loading: boolean }) {
  const avg = complexityOf(algo).avg
  if (loading) return <div className="m-4 h-[300px] animate-pulse rounded-md bg-sheet" aria-label="Loading the benchmark" />
  if (!data.length) {
    return <p className="p-4 text-[14px] text-pencil">{algo ? 'The benchmark needs the backend, which is not reachable right now.' : 'Pick an algorithm.'}</p>
  }
  return (
    <div className="flex flex-col gap-3 p-4">
      <div>
        <h3 className="label-caps">Measured vs. <span className="font-mono normal-case tracking-normal">{avg}</span></h3>
        <p className="mt-1 max-w-[60ch] text-[14px] text-ink-2">
          Operations counted by the tracer (comparisons + writes) at each input size, with the {avg} curve scaled to meet the last measurement.
        </p>
      </div>
      <div className="flex gap-4 text-[13px] text-ink-2" aria-hidden>
        <span className="inline-flex items-center gap-2"><i className="h-[3px] w-5 rounded bg-ink" /> Measured</span>
        <span className="inline-flex items-center gap-2"><i className="h-0 w-5 border-t-[3px] border-dashed border-blue" /> {avg}</span>
      </div>
      <div className="h-[280px]">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data} margin={{ top: 8, right: 16, left: 4, bottom: 18 }}>
            <CartesianGrid stroke="var(--rule)" strokeDasharray="0" vertical={false} />
            <XAxis dataKey="size" stroke="var(--pencil)" tick={{ fill: 'var(--pencil)', fontSize: 12, fontFamily: 'Atkinson Hyperlegible Mono' }} tickLine={false} axisLine={{ stroke: 'var(--rule-strong)' }}
              label={{ value: 'input size n', position: 'insideBottom', offset: -10, fill: 'var(--pencil)', fontSize: 12 }} />
            <YAxis stroke="var(--pencil)" tick={{ fill: 'var(--pencil)', fontSize: 12, fontFamily: 'Atkinson Hyperlegible Mono' }} tickLine={false} axisLine={false} width={52} />
            <Tooltip
              contentStyle={{ background: 'var(--surface)', border: '1.5px solid var(--rule-strong)', borderRadius: 6, fontFamily: 'Atkinson Hyperlegible Mono', fontSize: 13, color: 'var(--ink)' }}
              labelStyle={{ color: 'var(--pencil)' }}
              labelFormatter={v => `n = ${v}`}
            />
            <Line type="monotone" dataKey="empirical" name="Measured" stroke="var(--ink)" strokeWidth={2.5} dot={{ r: 3.5, fill: 'var(--ink)', strokeWidth: 0 }} activeDot={{ r: 5 }} isAnimationActive={false} />
            <Line type="monotone" dataKey="theoretical" name={avg} stroke="var(--blue)" strokeWidth={2.5} strokeDasharray="6 5" dot={false} isAnimationActive={false} />
          </LineChart>
        </ResponsiveContainer>
      </div>
      <table className="w-full border-collapse font-mono text-[13.5px]">
        <thead>
          <tr className="border-b-[1.5px] border-rule-strong text-left font-sans text-[12.5px] text-pencil">
            <th className="py-1.5 font-semibold">n</th><th className="py-1.5 text-right font-semibold">measured</th><th className="py-1.5 text-right font-semibold">{avg}</th>
          </tr>
        </thead>
        <tbody>
          {data.map(d => (
            <tr key={d.size} className="border-b border-rule">
              <td className="py-1.5 text-ink">{d.size}</td>
              <td className="py-1.5 text-right font-bold text-ink">{d.empirical.toLocaleString()}</td>
              <td className="py-1.5 text-right text-ink-2">{d.theoretical.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
