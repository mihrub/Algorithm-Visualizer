import type { Algorithm } from '../lib/algo'
import { complexityOf } from '../lib/algo'

/** Fixed furniture for every algorithm: its question number and name, then one
 *  quiet line with its section and complexity, always in the same place. */
export default function AlgoHeader({ algo, index, compact = false, tag }: { algo: Algorithm; index?: string; compact?: boolean; tag?: string }) {
  const c = complexityOf(algo)
  // Three identical cases say one thing: show it once.
  const same = c.best === c.avg && c.avg === c.worst
  const time: [string, string][] = same ? [['time', c.avg]] : compact ? [['avg', c.avg]] : [['best', c.best], ['avg', c.avg], ['worst', c.worst]]
  const facts: [string, string][] = [...time, ['space', c.space]]

  const complexity = (
    <dl className="flex flex-wrap items-baseline gap-x-3 gap-y-0.5">
      {facts.map(([k, v]) => (
        <div key={k} className="flex items-baseline gap-1.5 whitespace-nowrap">
          <dt className="text-[12.5px] text-pencil">{k}</dt>
          <dd className="font-mono text-[13px] font-semibold text-ink">{v}</dd>
        </div>
      ))}
    </dl>
  )

  return (
    <div className={`border-b-[1.5px] border-rule bg-sheet ${compact ? 'flex flex-wrap items-baseline gap-x-4 gap-y-1 px-4 py-2.5' : 'px-4 py-3 sm:px-6'}`}>
      <h1 className={`flex min-w-0 items-baseline gap-3 font-extrabold leading-tight tracking-[-0.02em] text-ink ${compact ? 'text-[18px]' : 'text-[24px] sm:text-[28px]'}`}>
        {tag && <span className="grid size-6 shrink-0 place-items-center self-center rounded bg-ink font-mono text-[13px] font-bold text-surface">{tag}</span>}
        {index && <span className="font-mono text-[0.6em] font-bold text-pencil">{index}</span>}
        <span className="truncate">{algo.name}</span>
      </h1>
      {compact ? (
        <div className="ml-auto">{complexity}</div>
      ) : (
        <div className="mt-1 flex flex-wrap items-baseline gap-x-3 gap-y-0.5">
          <p className="text-[13.5px] font-semibold text-pencil">{algo.category}</p>
          <span className="text-rule-strong" aria-hidden>·</span>
          {complexity}
        </div>
      )}
    </div>
  )
}
