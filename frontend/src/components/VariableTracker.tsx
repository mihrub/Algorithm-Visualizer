import { SlidersHorizontal } from 'lucide-react'
import type { TraceStep } from '../lib/algo'
import { formatValue, topLocals, rootLocals } from '../lib/algo'

const HIDDEN = (k: string) => k.startsWith('_') || k === 'self' || k === 'params'
const INPUT_KEYS = ['arr', 'target', 's1', 's2', 'word1', 'word2', 'text', 'pattern', 'W', 'wt', 'val', 'coins', 'amount', 'start', 'source', 'sink', 'n', 'm', 'k']

/** The input this run uses, every local of the active frame (what changed on
 *  this step is marked in red, with the old value struck through), then the
 *  call stack innermost-first. */
export default function VariableTracker({ step, prevStep, onOpenInput }: { step: TraceStep | null; prevStep: TraceStep | null; onOpenInput?: () => void }) {
  const now = topLocals(step)
  const sameFrame = prevStep && prevStep.call_stack?.length === step?.call_stack?.length
  const before = sameFrame ? topLocals(prevStep) : null
  const rows = Object.entries(now).filter(([k]) => !HIDDEN(k))
  const frames = [...(step?.call_stack || [])].reverse()
  const root = rootLocals(step)
  const params = root.params && typeof root.params === 'object' && !Array.isArray(root.params) ? root.params : root
  const inputs = INPUT_KEYS.filter(k => params[k] !== undefined)

  return (
    <div className="flex flex-col gap-6 p-4">
      {(inputs.length > 0 || onOpenInput) && step && (
        <section className="flex flex-wrap items-baseline gap-x-3 gap-y-1 rounded-md border-[1.5px] border-rule bg-sheet px-3 py-2">
          <h3 className="label-caps">Input</h3>
          {inputs.map(k => (
            <span key={k} className="min-w-0 max-w-full truncate font-mono text-[13.5px] text-ink-2" title={`${k} = ${JSON.stringify(params[k])}`}>{k}={formatValue(params[k])}</span>
          ))}
          {onOpenInput && (
            <button type="button" onClick={onOpenInput} className="ml-auto inline-flex items-center gap-1.5 text-[13.5px] font-semibold text-ink underline decoration-rule-strong underline-offset-4 hover:decoration-ink">
              <SlidersHorizontal size={14} /> Change input
            </button>
          )}
        </section>
      )}

      <section>
        <h3 className="label-caps mb-2">Variables{frames[0] && frames[0].func_name !== 'execute' ? ` in ${frames[0].func_name}()` : ''}</h3>
        {rows.length === 0 ? (
          <p className="text-[14px] text-pencil">{step ? 'No local variables on this line yet.' : 'Pick an algorithm to see its variables.'}</p>
        ) : (
          <table className="w-full border-collapse font-mono text-[14px]">
            <tbody>
              {rows.map(([k, v]) => {
                const isNew = before !== null && !(k in before)
                const changed = before !== null && k in before && JSON.stringify(before[k]) !== JSON.stringify(v)
                return (
                  <tr key={k} className={`border-b border-rule align-top ${changed || isNew ? 'bg-red-wash' : ''}`}>
                    <th scope="row" className="w-[1%] whitespace-nowrap py-1.5 pl-2 pr-4 text-left font-bold text-ink">{k}</th>
                    <td className="break-all py-1.5 pr-2 text-ink-2">
                      {changed && <span className="mr-2 text-pencil line-through decoration-pencil-soft">{formatValue(before![k])}</span>}
                      <span className={changed || isNew ? 'font-bold text-red' : ''}>{formatValue(v)}</span>
                      {isNew && <span className="ml-2 font-sans text-[12px] font-semibold text-pencil">new</span>}
                    </td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        )}
      </section>

      <section>
        <h3 className="label-caps mb-2">Call stack <span className="font-mono normal-case tracking-normal">· depth {frames.length}</span></h3>
        {frames.length === 0 ? (
          <p className="text-[14px] text-pencil">No frames on the stack.</p>
        ) : (
          <ol className="flex flex-col gap-1.5">
            {frames.map((f, i) => {
              const args = Object.entries(f.locals || {}).filter(([k]) => !HIDDEN(k)).slice(0, 5)
              return (
                <li key={`${f.func_name}-${f.depth}-${frames.length - i}`} className={`rounded-md border-[1.5px] px-3 py-2 ${i === 0 ? 'border-rule-strong bg-surface' : 'border-rule'}`}>
                  <div className="flex items-baseline gap-2">
                    <span className="font-mono text-[14px] font-bold text-ink">{f.func_name}()</span>
                    {i === 0 && <span className="text-[12px] font-semibold text-pencil">running</span>}
                    <span className="ml-auto font-mono text-[12px] text-pencil">#{frames.length - i}</span>
                  </div>
                  {args.length > 0 && (
                    <p className="mt-1 truncate font-mono text-[12.5px] text-ink-2" title={args.map(([k, v]) => `${k}=${formatValue(v)}`).join(', ')}>
                      {args.map(([k, v]) => `${k}=${formatValue(v, 2)}`).join(', ')}
                    </p>
                  )}
                </li>
              )
            })}
          </ol>
        )}
      </section>
    </div>
  )
}
