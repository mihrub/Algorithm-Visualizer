import { useState } from 'react'
import { Copy, Download, Check } from 'lucide-react'
import Dialog from './Dialog'
import type { Algorithm } from '../lib/algo'
import { buildCatalog, complexityOf, stripStepNumber } from '../lib/algo'

export default function CheatSheetModal({ algorithms, open, onClose }: { algorithms: Algorithm[]; open: boolean; onClose: () => void }) {
  const [copied, setCopied] = useState(false)
  // App re-renders on every step; a closed sheet must not rebuild 200-odd table rows each time.
  if (!open) return null
  const catalog = buildCatalog(algorithms)

  const markdown = () => {
    let md = `# AlgoBench cheat sheet\n\n${algorithms.length} algorithms in ${catalog.length} sections.\n\n`
    for (const g of catalog) {
      md += `## ${g.number}. ${g.category}\n\n| # | Algorithm | Best | Average | Worst | Space |\n|---|---|---|---|---|---|\n`
      for (const { algo, index } of g.items) {
        const c = complexityOf(algo)
        md += `| ${index} | ${algo.name} | \`${c.best}\` | \`${c.avg}\` | \`${c.worst}\` | \`${c.space}\` |\n`
      }
      md += '\n'
      for (const { algo, index } of g.items) {
        const steps = (algo.algorithm_desc || []).map(stripStepNumber)
        if (!steps.length) continue
        md += `### ${index} ${algo.name}\n${steps.map((s, i) => `${i + 1}. ${s}`).join('\n')}\n\n`
      }
    }
    return md
  }

  const copy = async () => {
    try { await navigator.clipboard.writeText(markdown()); setCopied(true); setTimeout(() => setCopied(false), 1800) } catch { /* blocked */ }
  }
  const download = () => {
    const url = URL.createObjectURL(new Blob([markdown()], { type: 'text/markdown' }))
    const a = document.createElement('a')
    a.href = url; a.download = 'AlgoBench_Cheat_Sheet.md'; a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <Dialog
      open={open}
      onClose={onClose}
      title="Cheat sheet"
      width="max-w-3xl"
      actions={
        <>
          <button type="button" className="btn" onClick={copy}>{copied ? <Check size={15} className="text-ok" /> : <Copy size={15} />} {copied ? 'Copied' : 'Copy'}</button>
          <button type="button" className="btn btn-primary" onClick={download}><Download size={15} /> Markdown</button>
        </>
      }
    >
      <div className="flex flex-col gap-6">
        {catalog.map(g => (
          <section key={g.category}>
            <h3 className="mb-2 flex items-baseline gap-2 text-[15px] font-extrabold text-ink">
              <span className="font-mono text-[13px] text-pencil">{g.number}</span>{g.category}
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full min-w-[560px] border-collapse text-[14px]">
                <thead>
                  <tr className="border-b-[1.5px] border-rule-strong text-left text-[12.5px] text-pencil">
                    <th className="w-12 py-1.5 font-semibold">#</th>
                    <th className="py-1.5 font-semibold">Algorithm</th>
                    <th className="py-1.5 font-semibold">Best</th>
                    <th className="py-1.5 font-semibold">Average</th>
                    <th className="py-1.5 font-semibold">Worst</th>
                    <th className="py-1.5 font-semibold">Space</th>
                  </tr>
                </thead>
                <tbody>
                  {g.items.map(({ algo, index }) => {
                    const c = complexityOf(algo)
                    return (
                      <tr key={algo.id} className="border-b border-rule">
                        <td className="py-1.5 font-mono text-[12.5px] text-pencil">{index}</td>
                        <td className="py-1.5 font-semibold text-ink">{algo.name}</td>
                        <td className="py-1.5 font-mono text-[13px] text-ink-2">{c.best}</td>
                        <td className="py-1.5 font-mono text-[13px] text-ink">{c.avg}</td>
                        <td className="py-1.5 font-mono text-[13px] text-ink-2">{c.worst}</td>
                        <td className="py-1.5 font-mono text-[13px] text-ink-2">{c.space}</td>
                      </tr>
                    )
                  })}
                </tbody>
              </table>
            </div>
          </section>
        ))}
      </div>
    </Dialog>
  )
}
