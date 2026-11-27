import type { Algorithm } from '../lib/algo'
import { stripStepNumber, REPO_URL, repoPath } from '../lib/algo'

/** How the algorithm works, step by step, and where its code comes from.
 *  Its complexity is in the header; the measured growth chart sits under these notes. */
export default function NotesPanel({ algo }: { algo: Algorithm | null }) {
  if (!algo) return <p className="p-4 text-[14px] text-pencil">Pick an algorithm to read its notes.</p>
  const steps = (algo.algorithm_desc || []).map(stripStepNumber).filter(Boolean)
  const path = repoPath(algo)
  return (
    <div className="flex flex-col gap-6 p-4">
      <section>
        <h3 className="label-caps mb-2">How it works</h3>
        {steps.length === 0 ? (
          <p className="text-[14px] text-pencil">No notes for this algorithm yet.</p>
        ) : (
          <ol className="flex flex-col">
            {steps.map((s, i) => (
              <li key={i} className="flex gap-3 border-b border-rule py-2.5 last:border-0">
                <span className="w-5 shrink-0 pt-px text-right font-mono text-[13px] font-bold text-pencil">{i + 1}</span>
                <p className="max-w-[62ch] text-[15px] leading-relaxed text-ink">{s}</p>
              </li>
            ))}
          </ol>
        )}
      </section>
      <section>
        <h3 className="label-caps mb-2">Where the code comes from</h3>
        <p className="max-w-[62ch] text-[14.5px] leading-relaxed text-ink">
          {path ? (
            <>
              The C++ is{' '}
              <a className="font-mono text-[13.5px] underline decoration-rule underline-offset-4 hover:decoration-ink" href={`${REPO_URL}/blob/HEAD/${path.split('/').map(encodeURIComponent).join('/')}`} target="_blank" rel="noreferrer">{path}</a>{' '}
              from the <a className="underline decoration-rule underline-offset-4 hover:decoration-ink" href={REPO_URL} target="_blank" rel="noreferrer">mihrub/Data-Structures-and-Algorithms</a> repository.
            </>
          ) : (
            <>
              The <a className="underline decoration-rule underline-offset-4 hover:decoration-ink" href={REPO_URL} target="_blank" rel="noreferrer">mihrub/Data-Structures-and-Algorithms</a> repository
              has no file for this algorithm, so its C++ was written for AlgoBench.
            </>
          )}
        </p>
      </section>
    </div>
  )
}
