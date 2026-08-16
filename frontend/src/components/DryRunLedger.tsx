import { useMemo } from 'react'
import { 
  ArrowRight, 
  Calculator, 
  Hash, 
  BookOpen, 
  ListOrdered, 
  Sparkles 
} from 'lucide-react'

interface DryRunLedgerProps {
  algorithm?: any
  step: any
  prevStep: any
  stepIndex: number
  totalSteps: number
  activeLang?: 'python' | 'cpp' | 'pseudocode'
  lineMap?: Record<string, number>
  pseudoLineMap?: Record<string, number>
  cppCode?: string
  pseudocode?: string
}

export default function DryRunLedger({
  algorithm: _algorithm,
  step,
  prevStep,
  stepIndex,
  totalSteps,
  activeLang = 'cpp',
  lineMap = {},
  pseudoLineMap = {},
  cppCode = '',
  pseudocode = ''
}: DryRunLedgerProps) {
  // Extract call stack locals
  const currentLocals = useMemo(() => {
    if (!step?.call_stack?.length) return {}
    return step.call_stack[step.call_stack.length - 1]?.locals || {}
  }, [step])

  const prevLocals = useMemo(() => {
    if (!prevStep?.call_stack?.length) return {}
    return prevStep.call_stack[prevStep.call_stack.length - 1]?.locals || {}
  }, [prevStep])

  const mapVarNameForLang = (name: string, lang: string) => {
    if (lang === 'cpp') {
      if (name === 'target_sum') return 'sum'
      if (name === 'pts') return 'points'
      if (name === 'dist_matrix') return 'dist'
    }
    return name
  }

  // Compute active line number for the current language. C++ and pseudocode
  // are different code texts (different line counts), so each needs its own
  // map — reusing one for the other points at the wrong line as soon as the
  // two diverge in length.
  const activeLineNo = useMemo(() => {
    if (!step?.line_no) return undefined
    if (activeLang === 'python') return step.line_no
    const activeMap = activeLang === 'pseudocode' ? pseudoLineMap : lineMap
    const mapped = activeMap[String(step.line_no)]
    if (mapped) return mapped
    
    // Nearest mapped line in the active map
    const keys = Object.keys(activeMap).map(Number).sort((a, b) => a - b)
    if (keys.length > 0) {
      const nearestKey = keys.reduce((prev, curr) => Math.abs(curr - step.line_no!) < Math.abs(prev - step.line_no!) ? curr : prev, keys[0])
      if (activeMap[String(nearestKey)]) return activeMap[String(nearestKey)]
    }
    return step.line_no
  }, [step?.line_no, activeLang, lineMap, pseudoLineMap])

  // Extract initial inputs (from first frame or top-level locals)
  const initialInputs = useMemo(() => {
    if (!step?.call_stack?.length) return {}
    const rootLocals = step.call_stack[0]?.locals || {}
    const inputs: Record<string, any> = {}
    
    for (const [key, val] of Object.entries(rootLocals)) {
      if (key.startsWith('_') || key === 'self' || key === 'params') continue
      if (
        key === 's1' || key === 's2' || key === 'arr' || key === 'target' ||
        key === 'W' || key === 'wt' || key === 'val' || key === 'grid' ||
        key === 'graph' || key === 'text' || key === 'pattern' || key === 'coins' ||
        key === 'amount' || key === 'word1' || key === 'word2' || key === 'n' || key === 'm' ||
        key === 'target_sum' || key === 'sum' || key === 'points' || key === 'pts' ||
        key === 'l1' || key === 'l2' || key === 'board' || key === 'matrix'
      ) {
        const mappedName = mapVarNameForLang(key, activeLang)
        inputs[mappedName] = val
      }
    }
    return inputs
  }, [step, activeLang])

  // Extract active line code text according to activeLang
  const currentLineText = useMemo(() => {
    if (!step?.line_no) return 'Executing start initialization...'
    
    if (activeLang === 'cpp') {
      const cppLines = cppCode ? cppCode.split('\n') : []
      if (step.description && (step.description.includes('isinstance(') || step.description.includes('params.get(') || step.description.includes('def execute'))) {
        const fnIdx = cppLines.findIndex(l => l.includes('(') && (l.includes('int ') || l.includes('bool ') || l.includes('void ') || l.includes('vector') || l.includes('double')))
        if (fnIdx >= 0) return cppLines[fnIdx].trim()
      }
      const lineToUse = activeLineNo || step.line_no
      if (cppLines[lineToUse - 1] && cppLines[lineToUse - 1].trim()) {
        return cppLines[lineToUse - 1].trim()
      }
    } else if (activeLang === 'pseudocode') {
      const pseudoLines = pseudocode ? pseudocode.split('\n') : []
      const lineToUse = activeLineNo || step.line_no
      if (pseudoLines[lineToUse - 1] && pseudoLines[lineToUse - 1].trim()) {
        return pseudoLines[lineToUse - 1].trim()
      }
    }
    
    return step.description || `Executing Line ${step.line_no}`
  }, [step, activeLang, activeLineNo, cppCode, pseudocode])

  // Clean notebook explanation description
  const formattedDescription = useMemo(() => {
    if (!step?.description) return 'Executing operation...'
    let d = step.description
    if (activeLang === 'cpp' || activeLang === 'pseudocode') {
      if (d.includes('isinstance(') || d.includes('params.get(') || d.includes('def execute') || d.startsWith(`L${step.line_no}`)) {
        return `Executing: ${currentLineText}`
      }
    }
    return d
  }, [step?.description, activeLang, currentLineText])

  // Find variables changed in this step
  const variableDeltas = useMemo(() => {
    const deltas: { name: string; oldVal: any; newVal: any; isChanged: boolean }[] = []
    
    const allKeys = new Set([...Object.keys(prevLocals), ...Object.keys(currentLocals)])
    
    for (const key of allKeys) {
      if (key.startsWith('_') || key === 'self' || key === 'params' || typeof currentLocals[key] === 'function') continue
      
      const oldVal = prevLocals[key]
      const newVal = currentLocals[key]
      
      if (typeof newVal === 'object' && newVal !== null && !Array.isArray(newVal) && key === 'graph') continue
      
      const isChanged = JSON.stringify(oldVal) !== JSON.stringify(newVal)
      const displayName = mapVarNameForLang(key, activeLang)
      
      deltas.push({
        name: displayName,
        oldVal: oldVal !== undefined ? oldVal : '—',
        newVal: newVal !== undefined ? newVal : '—',
        isChanged
      })
    }
    
    return deltas.sort((a, b) => (b.isChanged ? 1 : 0) - (a.isChanged ? 1 : 0))
  }, [prevLocals, currentLocals, activeLang])

  // Helper to format values for dry-run notebook
  const formatVal = (v: any): string => {
    if (v === undefined || v === null) return 'null'
    if (typeof v === 'string') return `"${v}"`
    if (Array.isArray(v)) {
      if (v.length > 10) return `Array(${v.length})`
      return JSON.stringify(v)
    }
    if (typeof v === 'object') return '{...}'
    return String(v)
  }

  const pointers = step?.pointers || {}

  return (
    <div className="flex flex-col gap-4 overflow-y-auto custom-scrollbar pr-1 pb-4 max-h-full font-body select-none">
      {/* 1. Header Card: Dry-Run Hand Note Title */}
      <div className="bg-gradient-to-r from-amber-500/15 via-amber-500/5 to-transparent p-4 rounded-2xl border border-amber-500/25 flex items-center justify-between shadow-lg backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-xl bg-amber-500/20 border border-amber-500/30 flex items-center justify-center text-amber shrink-0 shadow-sm">
            <BookOpen size={18} />
          </div>
          <div>
            <h3 className="font-display text-sm sm:text-base text-chalk font-bold tracking-tight flex items-center gap-2">
              <span>Hand-Note Dry Run Ledger</span>
              <span className="text-[10px] font-mono text-amber bg-amber-dim px-2 py-0.5 rounded border border-amber/30">
                Step {stepIndex + 1} / {totalSteps}
              </span>
            </h3>
            <p className="text-xs text-chalk-muted font-normal mt-0.5">
              Line-by-line calculation, variable substitutions, and state transitions
            </p>
          </div>
        </div>
      </div>

      {/* 2. Initial Given Inputs Section */}
      <div className="bg-graphite/90 border border-token p-4 rounded-2xl flex flex-col gap-2.5 shadow-md">
        <div className="flex items-center justify-between border-b border-white/10 pb-2">
          <div className="flex items-center gap-2 text-xs font-mono font-bold text-amber uppercase tracking-wider">
            <Hash size={14} className="text-amber" />
            <span>Given Input Parameters</span>
          </div>
          <span className="text-[10px] font-mono text-chalk-muted">Initial State</span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 mt-1">
          {Object.keys(initialInputs).length === 0 ? (
            <div className="text-xs text-chalk-muted font-mono italic">No input parameters detected.</div>
          ) : (
            Object.entries(initialInputs).map(([key, val]) => (
              <div key={key} className="flex items-center justify-between p-2.5 rounded-xl bg-panel/70 border border-token/60 text-xs font-mono">
                <span className="text-amber font-semibold">{key} =</span>
                <span className="text-chalk font-bold truncate max-w-[160px] bg-black/40 px-2 py-1 rounded border border-white/10">
                  {formatVal(val)}
                </span>
              </div>
            ))
          )}
        </div>
      </div>

      {/* 3. Active Step Statement & Calculation Breakdown */}
      <div className="bg-gradient-to-r from-amber-500/10 via-amber-500/5 to-transparent border border-amber-500/30 p-4 rounded-2xl flex flex-col gap-3 shadow-lg backdrop-blur-md">
        <div className="flex items-center justify-between border-b border-amber-500/20 pb-2">
          <div className="flex items-center gap-2 text-xs font-mono font-bold text-amber-300 uppercase tracking-wider">
            <Calculator size={14} className="text-amber-400" />
            <span>Current Execution &amp; Calculation</span>
          </div>
          {step?.line_no && (
            <span className="text-[10px] font-mono text-amber-300 bg-amber-500/20 px-2 py-0.5 rounded border border-amber-500/30 font-bold">
              {activeLang === 'cpp' ? 'C++' : activeLang === 'pseudocode' ? 'Pseudo' : 'Python'} Line {activeLineNo || step.line_no}
            </span>
          )}
        </div>

        {/* Code Statement Box */}
        <div className="bg-black/70 p-3 rounded-xl border border-amber-500/30 font-mono text-xs text-amber-200 flex items-start gap-2 shadow-inner">
          <span className="text-amber-400 font-bold select-none">&gt;</span>
          <code className="flex-1 font-semibold leading-relaxed break-all">
            {currentLineText}
          </code>
        </div>

        {/* Step Description Hand Note */}
        <div className="bg-white/[0.04] p-3 rounded-xl border border-white/10 text-xs text-chalk/90 leading-relaxed flex items-start gap-2.5">
          <Sparkles size={16} className="text-amber shrink-0 mt-0.5" />
          <div className="flex-1 font-body">
            <span className="font-bold text-amber font-mono block mb-0.5 uppercase tracking-wider text-[10px]">Notebook Explanation</span>
            <p className="text-[12.5px] leading-relaxed">{formattedDescription}</p>
          </div>
        </div>

        {/* Active Pointer Indices Grid */}
        {Object.keys(pointers).length > 0 && (
          <div className="flex flex-wrap items-center gap-2 pt-1">
            <span className="text-[11px] font-mono text-chalk-muted mr-1 font-semibold">Active Indices:</span>
            {Object.entries(pointers).map(([ptrKey, ptrVal]) => (
              <div key={ptrKey} className="flex items-center gap-1.5 px-2.5 py-1 bg-amber-500/15 border border-amber-500/30 rounded-lg text-xs font-mono">
                <span className="text-amber-300 font-bold">{ptrKey}:</span>
                <span className="text-white font-bold">{formatVal(ptrVal)}</span>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* 4. Hand-Note Variable Ledger Table (Before vs After) */}
      <div className="bg-graphite/90 border border-token p-4 rounded-2xl flex flex-col gap-3 shadow-md">
        <div className="flex items-center justify-between border-b border-white/10 pb-2">
          <div className="flex items-center gap-2 text-xs font-mono font-bold text-amber uppercase tracking-wider">
            <ListOrdered size={14} className="text-amber" />
            <span>Variable State Transitions (Dry-Run Ledger)</span>
          </div>
          <span className="text-[10px] font-mono text-chalk-muted">
            {variableDeltas.filter(v => v.isChanged).length} Modified
          </span>
        </div>

        <div className="overflow-x-auto rounded-xl border border-white/10 bg-slate-950/70 shadow-md">
          <table className="w-full text-xs text-left border-collapse font-mono">
            <thead>
              <tr className="bg-white/10 text-amber text-[10px] uppercase tracking-wider border-b border-white/10 font-bold">
                <th className="px-3.5 py-2.5">Variable</th>
                <th className="px-3.5 py-2.5">Previous Value</th>
                <th className="px-3.5 py-2.5">Action</th>
                <th className="px-3.5 py-2.5">New Value</th>
                <th className="px-3.5 py-2.5 text-right">Status</th>
              </tr>
            </thead>
            <tbody>
              {variableDeltas.length === 0 ? (
                <tr>
                  <td colSpan={5} className="px-3.5 py-3 text-center text-chalk-muted text-xs italic font-sans">
                    No active variables in stack frame.
                  </td>
                </tr>
              ) : (
                variableDeltas.map((v, idx) => (
                  <tr 
                    key={idx} 
                    className={`border-b border-white/5 transition-colors ${
                      v.isChanged ? 'bg-amber-500/10 hover:bg-amber-500/15' : 'hover:bg-white/[0.02]'
                    }`}
                  >
                    <td className="px-3.5 py-2.5 font-bold text-chalk flex items-center gap-1.5">
                      <span className={`w-1.5 h-1.5 rounded-full ${v.isChanged ? 'bg-amber animate-pulse' : 'bg-chalk-muted/40'}`} />
                      <span>{v.name}</span>
                    </td>
                    <td className="px-3.5 py-2.5 text-chalk-muted">{formatVal(v.oldVal)}</td>
                    <td className="px-3.5 py-2.5 text-amber">
                      <ArrowRight size={13} className={v.isChanged ? 'text-amber' : 'text-chalk-muted/40'} />
                    </td>
                    <td className={`px-3.5 py-2.5 font-bold ${v.isChanged ? 'text-amber-300' : 'text-chalk'}`}>
                      {formatVal(v.newVal)}
                    </td>
                    <td className="px-3.5 py-2.5 text-right">
                      {v.isChanged ? (
                        <span className="inline-flex items-center gap-1 text-[10px] font-bold text-amber bg-amber-dim border border-amber/30 px-2 py-0.5 rounded-md">
                          <span>MODIFIED</span>
                        </span>
                      ) : (
                        <span className="inline-flex items-center gap-1 text-[10px] font-medium text-chalk-muted/60 bg-white/5 px-2 py-0.5 rounded-md">
                          <span>UNCHANGED</span>
                        </span>
                      )}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
