import { useEffect, useRef, useState } from 'react'

interface TraceStep {
  step_index: number
  array_state: any
  data_type?: string
  pointers: Record<string, any>
  comparisons: number
  swaps: number
  description: string
  line_no?: number
  call_stack?: any[]
}

interface LogTracerProps {
  steps: TraceStep[]
  currentStepIdx: number
  maxSteps: number
  onStepChange: (idx: number) => void
  activeLang?: 'python' | 'cpp' | 'pseudocode'
  lineMap?: Record<string, number>
  pseudoLineMap?: Record<string, number>
  cppCode?: string
  pseudocode?: string
  onOpenCustomInput?: () => void
}

export default function LogTracer({
  steps,
  currentStepIdx,
  maxSteps,
  onStepChange,
  activeLang = 'cpp',
  lineMap = {},
  pseudoLineMap = {},
  cppCode = '',
  pseudocode = '',
  onOpenCustomInput
}: LogTracerProps) {
  const [isCollapsed, setIsCollapsed] = useState(false)
  const timelineRef = useRef<HTMLDivElement>(null)
  const activeStepPillRef = useRef<HTMLButtonElement>(null)

  // Auto-scroll timeline to active step
  useEffect(() => {
    if (activeStepPillRef.current) {
      activeStepPillRef.current.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' })
    }
  }, [currentStepIdx])

  const currentStep = steps[currentStepIdx] || null
  const prevStep = steps[Math.max(0, currentStepIdx - 1)] || null

  const cppLines = cppCode ? cppCode.split('\n') : []
  const pseudoLines = pseudocode ? pseudocode.split('\n') : []

  // Extract locals for current and previous step
  const currentLocals = currentStep?.call_stack?.length
    ? currentStep.call_stack[currentStep.call_stack.length - 1]?.locals || {}
    : {}
  const prevLocals = prevStep?.call_stack?.length
    ? prevStep.call_stack[prevStep.call_stack.length - 1]?.locals || {}
    : {}

  // Find modified variables
  const modifiedVars = Object.entries(currentLocals).filter(([key, val]) => {
    if (key.startsWith('__') || typeof val === 'function') return false
    return JSON.stringify(prevLocals[key]) !== JSON.stringify(val)
  })

  // Extract input arguments
  const rootLocals = currentStep?.call_stack?.length ? currentStep.call_stack[0]?.locals || {} : {}
  const inputArgs: Record<string, any> = {}
  for (const [k, v] of Object.entries(rootLocals)) {
    if (k === 's1' || k === 's2' || k === 'arr' || k === 'target' || k === 'W' || k === 'wt' || k === 'val' || k === 'grid' || k === 'n' || k === 'm') {
      inputArgs[k] = v
    }
  }

  // Clean variable keys and values
  const formatVarKey = (key: string): string => {
    if (key.includes('[') && key.includes(']')) {
      const baseName = key.split('[')[0].trim()
      const inner = key.substring(key.indexOf('[') + 1, key.lastIndexOf(']'))
      if (inner.includes(',') || inner.length > 6) {
        return baseName || 'arr'
      }
    }
    return key
  }

  const formatVarVal = (val: any): string => {
    if (val === undefined || val === null) return '—'
    if (Array.isArray(val)) {
      if (val.length > 8) {
        return `[${val.slice(0, 7).join(',')},..]`
      }
      return JSON.stringify(val)
    }
    if (typeof val === 'string') return `"${val}"`
    return String(val)
  }

  // Format active line text and label
  const formatStepDetails = (s: TraceStep | null) => {
    if (!s) return { desc: 'Ready', lineLabel: null }

    let lineLabel: string | null = null
    let desc = s.description

    if (s.line_no) {
      if (activeLang === 'cpp') {
        const mappedCppLine = lineMap[String(s.line_no)]
        const isPythonSetupLine = desc.includes('isinstance(') || desc.includes('params.get(') || desc.includes('def execute')

        if (isPythonSetupLine) {
          let fnDefLineIdx = cppLines.findIndex(l => l.includes('execute(') || l.includes('void ') || l.includes('int '))
          const cppLine = fnDefLineIdx >= 0 ? fnDefLineIdx + 1 : 6
          lineLabel = `C++ L${cppLine}`
          const cppText = cppLines[cppLine - 1] ? cppLines[cppLine - 1].trim() : 'void execute()'
          desc = `L${cppLine}: ${cppText}`
        } else if (mappedCppLine) {
          lineLabel = `C++ L${mappedCppLine}`
          const isRawLineTrace = desc.startsWith(`L${s.line_no}`) || desc.includes('[execute]')
          if (isRawLineTrace && cppLines[mappedCppLine - 1]) {
            const cppText = cppLines[mappedCppLine - 1].trim()
            if (cppText) {
              desc = `L${mappedCppLine}: ${cppText}`
            }
          }
        } else {
          lineLabel = `L${s.line_no}`
        }
      } else if (activeLang === 'pseudocode') {
        const pseudoLine = pseudoLineMap[String(s.line_no)] || s.line_no
        lineLabel = `Pseudo L${pseudoLine}`
        const isRawLineTrace = desc.startsWith(`L${s.line_no}`) || desc.includes('[execute]')
        if (isRawLineTrace && pseudoLines[pseudoLine - 1]) {
          const pseudoText = pseudoLines[pseudoLine - 1].trim()
          if (pseudoText) {
            desc = `L${pseudoLine}: ${pseudoText}`
          }
        }
      } else {
        lineLabel = `Py L${s.line_no}`
      }
    }

    return { desc, lineLabel }
  }

  const currentDetails = formatStepDetails(currentStep)

  return (
    <div className={`${isCollapsed ? 'h-[32px]' : 'h-[170px]'} border-t border-amber-500/20 bg-[#0d1117] flex flex-col shrink-0 overflow-hidden select-none font-body shadow-2xl transition-all duration-200`}>
      {/* 1. Sleek Header Bar */}
      <div className="px-2 py-0.5 border-b border-white/10 bg-white/[0.02] flex items-center justify-between shrink-0 cursor-pointer hover:bg-white/[0.05] transition-colors overflow-hidden select-none" onClick={() => setIsCollapsed(c => !c)}>
        <div className="flex items-center gap-1.5 shrink-0 min-w-0">
          <button 
            type="button"
            className="w-3.5 h-3.5 rounded bg-amber/20 border border-amber/40 flex items-center justify-center text-amber text-[8px] font-bold shrink-0"
            title={isCollapsed ? "Expand Execution Ledger" : "Collapse Execution Ledger"}
          >
            {isCollapsed ? '▲' : '▼'}
          </button>
          <div className="w-1.5 h-1.5 rounded-full bg-amber shadow-[0_0_6px_rgba(245,158,11,0.8)] animate-pulse shrink-0" />
          <span className="font-bold text-chalk font-display text-[11px] tracking-wide whitespace-nowrap shrink-0">
            Execution Ledger
          </span>
          <span className="text-[8px] font-mono px-1 py-0.2 bg-amber-500/15 text-amber-300 rounded border border-amber-500/30 font-semibold uppercase tracking-wider whitespace-nowrap shrink-0">
            {activeLang.toUpperCase()}
          </span>
        </div>

        {/* Step Indicator */}
        <div className="flex items-center gap-2 text-[10px] font-mono shrink-0 whitespace-nowrap">
          <span className="text-chalk-muted text-[9.5px] whitespace-nowrap">
            Step <strong className="text-amber-400 font-bold">{steps.length > 0 ? Math.min(currentStepIdx + 1, steps.length) : 0}</strong> / <strong className="text-chalk font-semibold">{maxSteps}</strong>
          </span>
          <button
            type="button"
            onClick={(e) => { e.stopPropagation(); setIsCollapsed(c => !c) }}
            className="text-[8.5px] text-amber-300 font-mono px-1.5 py-0.2 rounded bg-amber-500/20 border border-amber-500/40 hover:bg-amber-500/30 transition-colors font-bold whitespace-nowrap shrink-0"
          >
            {isCollapsed ? 'Expand ▲' : 'Collapse ▼'}
          </button>
        </div>
      </div>

      {!isCollapsed && (
        <>
          {/* 2. Main 2-Column Hand-Note Section */}
          <div className="flex-1 p-1 grid grid-cols-1 md:grid-cols-12 gap-1 min-h-0 overflow-hidden">
            
            {/* Left Column: Active Step & Notebook Explanation (7 cols) */}
            <div className="md:col-span-7 bg-white/[0.03] border border-white/10 p-1 rounded-lg flex flex-col justify-between overflow-hidden shadow-inner min-h-0">
              <div className="flex flex-col gap-0.5 min-h-0 overflow-y-auto custom-scrollbar pr-1 flex-1">
                {/* Header / Line Badge */}
                <div className="flex items-center justify-between shrink-0">
                  <span className="text-[8.5px] font-mono font-bold uppercase tracking-wider text-amber-400 flex items-center gap-1">
                    <span>📝</span> Active Notebook Action
                  </span>
                  {currentDetails.lineLabel && (
                    <span className="text-[8.5px] font-mono text-amber bg-amber-500/20 px-1 py-0.2 rounded border border-amber-500/30 font-bold">
                      {currentDetails.lineLabel}
                    </span>
                  )}
                </div>

                {/* Code / Action Description Box */}
                <div className="bg-black/60 px-1.5 py-0.5 rounded border border-amber-500/20 font-mono text-[10px] text-amber-200 leading-tight shrink-0 whitespace-normal break-words">
                  <span className="text-amber-400 font-bold mr-1 font-mono">&gt;</span>
                  <span>{currentDetails.desc}</span>
                </div>

                {/* Notebook Explanation Note */}
                <p className="text-[9px] text-chalk/90 leading-tight font-body italic border-l-2 border-amber-500/40 pl-1.5 py-0.2 shrink-0 whitespace-normal break-words">
                  "{currentStep?.description || 'Executing algorithm step...'}"
                </p>
              </div>

              {/* Inputs & Active Pointers Footer Pills */}
              <div className="flex flex-wrap items-center gap-1 pt-0.5 border-t border-white/5 mt-0.5 text-[8.5px] font-mono shrink-0">
                {Object.keys(inputArgs).length > 0 && (
                  <div className="flex items-center gap-1 bg-black/40 px-1 py-0.2 rounded border border-white/10 max-w-full overflow-hidden">
                    <button 
                      onClick={onOpenCustomInput}
                      title="Click to specify custom input values for this algorithm"
                      className="text-[8px] text-amber hover:text-amber-200 font-bold shrink-0 flex items-center gap-0.5 cursor-pointer bg-amber-500/15 hover:bg-amber-500/25 px-1 py-0.2 rounded border border-amber-500/30 hover:border-amber-400 transition-all"
                    >
                      <span>Inputs ✏️:</span>
                    </button>
                    {Object.entries(inputArgs).map(([ik, iv]) => (
                      <span 
                        key={ik} 
                        title={`Click to edit or hover to inspect full value of ${ik}:\n${JSON.stringify(iv, null, 2)}`}
                        onClick={onOpenCustomInput}
                        className="text-amber-300 font-semibold truncate max-w-[180px] cursor-pointer hover:text-amber-200 hover:underline decoration-dashed"
                      >
                        {ik}={formatVarVal(iv)}
                      </span>
                    ))}
                  </div>
                )}
                {currentStep?.pointers && Object.keys(currentStep.pointers).length > 0 && (
                  <div className="flex items-center gap-1 bg-amber-500/10 px-1 py-0.2 rounded border border-amber-500/30 max-w-full overflow-hidden">
                    <span className="text-[8px] text-amber-300 font-bold shrink-0">Pointers:</span>
                    {Object.entries(currentStep.pointers).map(([pk, pv]) => (
                      <span 
                        key={pk} 
                        title={`Pointer ${pk} = ${JSON.stringify(pv)}`}
                        className="text-white font-bold truncate max-w-[130px]"
                      >
                        {pk}={formatVarVal(pv)}
                      </span>
                    ))}
                  </div>
                )}
              </div>
            </div>

            {/* Right Column: Hand-Note Variable State Deltas (5 cols) */}
            <div className="md:col-span-5 bg-white/[0.03] border border-white/10 p-1 rounded-lg flex flex-col justify-between min-h-0 overflow-hidden shadow-inner">
              <div className="flex flex-col gap-0.5 min-h-0 overflow-hidden flex-1">
                <div className="flex items-center justify-between border-b border-white/10 pb-0.5 shrink-0">
                  <span className="text-[8.5px] font-mono font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1">
                    <span>🔄</span> Variable State Transition
                  </span>
                  <span className="text-[8.5px] font-mono text-chalk-muted">
                    {modifiedVars.length} Modified
                  </span>
                </div>

                {/* Variable Deltas */}
                {modifiedVars.length > 0 ? (
                  <div className="flex flex-col gap-0.5 overflow-y-auto custom-scrollbar pr-0.5 flex-1 max-h-[90px]">
                    {modifiedVars.map(([k, v]) => (
                      <div key={k} className="flex items-center justify-between p-0.5 px-1 rounded bg-emerald-500/10 border border-emerald-500/25 font-mono text-[9px]">
                        <span className="text-emerald-300 font-bold truncate max-w-[70px]" title={k}>
                          {formatVarKey(k)}
                        </span>
                        <div className="flex items-center gap-1 min-w-0">
                          <span 
                            title={`Previous value (Before):\n${JSON.stringify(prevLocals[k], null, 2)}`}
                            className="text-amber-200 font-semibold bg-amber-950/70 px-1 py-0.2 rounded border border-amber-500/30 text-[8.5px] truncate max-w-[70px] cursor-help hover:border-amber-400"
                          >
                            {formatVarVal(prevLocals[k])}
                          </span>
                          <span className="text-emerald-400 font-bold text-[8px] shrink-0">&rarr;</span>
                          <span 
                            title={`New value (After):\n${JSON.stringify(v, null, 2)}`}
                            className="text-emerald-200 font-bold bg-emerald-950/90 px-1 py-0.2 rounded border border-emerald-500/50 text-[8.5px] truncate max-w-[80px] cursor-help hover:border-emerald-400"
                          >
                            {formatVarVal(v)}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="p-1 rounded bg-black/30 border border-white/5 text-center text-[9px] text-chalk-muted italic font-sans my-auto">
                    ✍️ No variable state modified at this step.<br />
                    <span className="text-[8px] text-chalk-muted/60 font-mono mt-0.5 block">Checking conditions or loop evaluation</span>
                  </div>
                )}
              </div>
            </div>

          </div>

          {/* 3. Horizontal Scrollable Step Timeline Footer */}
          <div 
            ref={timelineRef} 
            className="px-2 py-0.5 bg-black/60 border-t border-white/10 flex items-center gap-1 overflow-x-auto custom-scrollbar shrink-0 select-none h-[28px] z-10"
          >
            {steps.map((_, idx) => {
              const isActive = idx === currentStepIdx
              const isExecuted = idx <= currentStepIdx

              return (
                <button
                  key={idx}
                  ref={isActive ? activeStepPillRef : null}
                  onClick={() => onStepChange(idx)}
                  className={`px-1.5 py-0.2 rounded text-[8.5px] font-mono transition-all shrink-0 cursor-pointer flex items-center gap-1 ${
                    isActive
                      ? 'bg-amber text-graphite font-bold shadow-[0_0_8px_rgba(245,158,11,0.5)] scale-105 border border-amber-300'
                      : isExecuted
                      ? 'bg-white/10 text-chalk hover:bg-white/20'
                      : 'bg-white/5 text-chalk-muted/40 hover:bg-white/10 hover:text-chalk-muted'
                  }`}
                >
                  Step {idx + 1}
                </button>
              )
            })}
          </div>
        </>
      )}
    </div>
  )
}
