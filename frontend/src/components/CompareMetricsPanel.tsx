interface CompareMetricsPanelProps {
  algos: { id: string; name: string; category: string; time_complexity?: any; space_complexity?: string }[]
  traces: Record<string, any>
  currentStepIdx: number
}

export default function CompareMetricsPanel({ algos, traces, currentStepIdx }: CompareMetricsPanelProps) {
  if (algos.length < 2) return null

  const getStepData = (algoId: string) => {
    const trace = traces[algoId]
    if (!trace?.steps?.length) return null
    const idx = Math.min(currentStepIdx, trace.steps.length - 1)
    return trace.steps[idx]
  }

  const metrics = algos.map(algo => {
    const step = getStepData(algo.id)
    const trace = traces[algo.id]
    const totalSteps = trace?.steps?.length || 0
    const tc = algo.time_complexity || (algo as any).timeComplexity
    const avgComplexity = typeof tc === 'object' ? (tc?.avg || '?') : (tc || '?')
    
    return {
      name: algo.name,
      comparisons: step?.comparisons ?? 0,
      swaps: step?.swaps ?? 0,
      totalSteps,
      currentStep: step ? Math.min(currentStepIdx, totalSteps - 1) + 1 : 0,
      complexity: avgComplexity,
      spaceComplexity: algo.space_complexity || (algo as any).spaceComplexity || '?',
    }
  })

  // Determine "winner" on each metric
  const fewerSteps = metrics[0].totalSteps <= metrics[1].totalSteps ? 0 : 1
  const fewerComparisons = metrics[0].comparisons <= metrics[1].comparisons ? 0 : 1
  const fewerSwaps = metrics[0].swaps <= metrics[1].swaps ? 0 : 1

  return (
    <div className="w-full bg-panel border-t" style={{ borderColor: 'var(--border)' }}>
      {/* Metrics grid */}
      <div className="grid grid-cols-2 divide-x" style={{ borderColor: 'var(--border)' }}>
        {metrics.map((m, idx) => (
          <div key={idx} className="px-5 py-3">
            <h4 className="font-display text-sm text-chalk mb-2">{m.name}</h4>
            <div className="grid grid-cols-2 gap-x-4 gap-y-1.5">
              <MetricRow 
                label="Steps" 
                value={`${m.currentStep} / ${m.totalSteps}`}
                highlight={fewerSteps === idx}
              />
              <MetricRow 
                label="Time" 
                value={m.complexity}
                highlight={false}
              />
              <MetricRow 
                label="Comparisons" 
                value={String(m.comparisons)}
                highlight={fewerComparisons === idx}
              />
              <MetricRow 
                label="Swaps" 
                value={String(m.swaps)}
                highlight={fewerSwaps === idx}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

function MetricRow({ label, value, highlight }: { label: string; value: string; highlight: boolean }) {
  return (
    <div className="flex items-center justify-between">
      <span className="text-[11px] text-chalk-muted font-mono">{label}</span>
      <span className={`text-[12px] font-mono font-medium ${highlight ? 'text-teal' : 'text-chalk'}`}>
        {value}
      </span>
    </div>
  )
}
