import { useState } from 'react'
import { X, Copy, Download, BookOpen, Check } from 'lucide-react'

interface CheatSheetModalProps {
  algorithms: any[]
  isOpen: boolean
  onClose: () => void
}

export default function CheatSheetModal({ algorithms, isOpen, onClose }: CheatSheetModalProps) {
  const [copied, setCopied] = useState(false)

  if (!isOpen) return null

  // Group algorithms by category
  const categories: Record<string, any[]> = {}
  for (const algo of algorithms) {
    if (!categories[algo.category]) categories[algo.category] = []
    categories[algo.category].push(algo)
  }

  const generateMarkdown = (): string => {
    let md = `# AlgoBench Cheat Sheet\n\n`
    md += `Comprehensive summary of ${algorithms.length} algorithms across ${Object.keys(categories).length} categories.\n\n`

    for (const [cat, algos] of Object.entries(categories)) {
      md += `## ${cat}\n\n`
      for (const a of algos) {
        const tc = a.time_complexity || a.timeComplexity || {}
        const best = typeof tc === 'object' ? tc.best || '?' : tc
        const avg = typeof tc === 'object' ? tc.avg || '?' : tc
        const worst = typeof tc === 'object' ? tc.worst || '?' : tc
        const sc = a.space_complexity || a.spaceComplexity || 'O(1)'

        md += `### ${a.name}\n`
        md += `- **Time Complexity:** Best: \`${best}\` | Avg: \`${avg}\` | Worst: \`${worst}\`\n`
        md += `- **Space Complexity:** \`${sc}\`\n`
        if (a.algorithm_desc && a.algorithm_desc.length > 0) {
          md += `- **Key Steps:**\n`
          a.algorithm_desc.forEach((step: string) => {
            md += `  1. ${step}\n`
          })
        }
        md += `\n`
      }
    }
    return md
  }

  const handleCopy = () => {
    navigator.clipboard.writeText(generateMarkdown())
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const handleDownload = () => {
    const blob = new Blob([generateMarkdown()], { type: 'text/markdown' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'AlgoBench_Cheat_Sheet.md'
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-panel border border-token rounded-xl max-w-2xl w-full max-h-[85vh] flex flex-col shadow-2xl overflow-hidden">
        {/* Header */}
        <div className="px-5 py-3 border-b border-token flex items-center justify-between bg-graphite/50 shrink-0">
          <div className="flex items-center gap-2 text-chalk font-display font-semibold text-sm">
            <BookOpen size={16} className="text-amber" />
            <span>Algorithm Cheat Sheet ({algorithms.length} Algos)</span>
          </div>
          <div className="flex items-center gap-2">
            <button
              onClick={handleCopy}
              className="flex items-center gap-1 px-2.5 py-1 bg-graphite border border-token hover:border-amber text-chalk text-xs font-mono rounded transition-colors"
            >
              {copied ? <Check size={12} className="text-teal" /> : <Copy size={12} />}
              {copied ? 'Copied!' : 'Copy'}
            </button>
            <button
              onClick={handleDownload}
              className="flex items-center gap-1 px-2.5 py-1 bg-amber text-graphite font-semibold text-xs font-mono rounded hover:opacity-90 transition-opacity"
            >
              <Download size={12} /> Export .md
            </button>
            <button onClick={onClose} className="text-chalk-muted hover:text-chalk transition-colors ml-1">
              <X size={18} />
            </button>
          </div>
        </div>

        {/* Content Body */}
        <div className="flex-1 overflow-y-auto p-5 custom-scrollbar font-sans text-xs space-y-6">
          {Object.entries(categories).map(([cat, algos]) => (
            <div key={cat} className="space-y-3">
              <h3 className="text-amber font-display font-bold text-sm uppercase tracking-wider border-b border-token pb-1">
                {cat}
              </h3>
              <div className="grid grid-cols-1 gap-2.5">
                {algos.map((a: any) => {
                  const tc = a.time_complexity || a.timeComplexity || {}
                  const best = typeof tc === 'object' ? tc.best || '?' : tc
                  const avg = typeof tc === 'object' ? tc.avg || '?' : tc
                  const worst = typeof tc === 'object' ? tc.worst || '?' : tc
                  const sc = a.space_complexity || a.spaceComplexity || 'O(1)'
                  return (
                    <div key={a.id} className="bg-graphite/60 border border-token p-3 rounded-lg flex flex-col gap-1.5">
                      <div className="flex items-center justify-between">
                        <span className="font-display font-semibold text-chalk text-xs">{a.name}</span>
                        <span className="font-mono text-[10px] text-chalk-muted">Space: {sc}</span>
                      </div>
                      <div className="flex items-center gap-2 font-mono text-[11px]">
                        <span className="text-teal bg-teal-dim px-1.5 py-0.5 rounded">Best: {best}</span>
                        <span className="text-amber bg-amber-dim px-1.5 py-0.5 rounded">Avg: {avg}</span>
                        <span className="text-coral bg-coral-dim px-1.5 py-0.5 rounded">Worst: {worst}</span>
                      </div>
                      {a.algorithm_desc && (
                        <p className="text-chalk-muted text-[11px] font-body line-clamp-2 leading-relaxed mt-0.5">
                          {a.algorithm_desc.join(' ')}
                        </p>
                      )}
                    </div>
                  )
                })}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
