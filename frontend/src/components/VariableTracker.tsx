import { motion, AnimatePresence } from 'framer-motion'

interface VariableTrackerProps {
  variables: Record<string, any>
  previousVariables?: Record<string, any>
}

export default function VariableTracker({ variables, previousVariables }: VariableTrackerProps) {
  if (!variables || Object.keys(variables).length === 0) {
    return (
      <div className="flex items-center justify-center h-32 text-chalk-muted text-xs font-mono">
        No variables to display
      </div>
    )
  }

  // Filter out internal/large variables
  const filtered = Object.entries(variables).filter(([key]) => {
    return !key.startsWith('_') && key !== 'self' && key !== 'params'
  })

  if (filtered.length === 0) {
    return (
      <div className="flex items-center justify-center h-32 text-chalk-muted text-xs font-mono">
        No active local variables at this line
      </div>
    )
  }

  return (
    <div className="flex flex-col gap-1">
      <AnimatePresence mode="popLayout">
        {filtered.map(([key, value]) => {
          const prev = previousVariables?.[key]
          const changed = prev !== undefined && JSON.stringify(prev) !== JSON.stringify(value)
          const isNew = previousVariables && !(key in previousVariables)

          return (
            <motion.div
              key={key}
              initial={{ opacity: 0, x: -8 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -8 }}
              transition={{ duration: 0.15 }}
              className={`flex items-start justify-between px-3 py-1.5 border transition-colors ${
                changed ? 'bg-amber/5 border-amber/30' : isNew ? 'bg-teal/5 border-teal/30' : 'border-transparent'
              }`}
              style={{ borderRadius: 'var(--radius-sm)' }}
            >
              <span className="text-[12px] font-mono text-amber font-medium shrink-0 mr-3">
                {key}
              </span>
              <span className={`text-[12px] font-mono text-right break-all ${
                changed ? 'text-chalk' : 'text-chalk-muted'
              }`}>
                {formatValue(value)}
              </span>
            </motion.div>
          )
        })}
      </AnimatePresence>
    </div>
  )
}

function formatValue(value: any): string {
  if (value === null || value === undefined) return 'None'
  if (typeof value === 'boolean') return value ? 'True' : 'False'
  if (typeof value === 'number') return String(value)
  if (typeof value === 'string') return `"${value}"`
  if (Array.isArray(value)) {
    if (value.length <= 10) return `[${value.map(v => formatValue(v)).join(', ')}]`
    return `[${value.slice(0, 8).map(v => formatValue(v)).join(', ')}, ... (${value.length})]`
  }
  if (typeof value === 'object') {
    const entries = Object.entries(value)
    if (entries.length <= 5) {
      return `{${entries.map(([k, v]) => `${k}: ${formatValue(v)}`).join(', ')}}`
    }
    return `{...} (${entries.length} keys)`
  }
  return String(value)
}
