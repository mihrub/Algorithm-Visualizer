import { motion, AnimatePresence } from 'framer-motion'

interface StackFrame {
  func_name: string
  locals: Record<string, any>
  depth: number
}

interface CallStackLedgerProps {
  frames: StackFrame[]
}

export default function CallStackLedger({ frames }: CallStackLedgerProps) {
  if (!frames || frames.length === 0) {
    return (
      <div className="flex items-center justify-center h-32 text-chalk-muted text-xs font-mono">
        No active stack frames
      </div>
    )
  }

  return (
    <div className="flex flex-col gap-1">
      <AnimatePresence mode="popLayout">
        {frames.map((frame, i) => {
          const isActive = i === frames.length - 1
          const formatParamVal = (v: any): string => {
            if (v === null || v === undefined) return 'null'
            if (Array.isArray(v)) {
              if (v.length > 3) return `[${v.slice(0, 3).map(x => JSON.stringify(x)).join(', ')}, ...]`
              return JSON.stringify(v)
            }
            if (typeof v === 'object') return '{...}'
            return JSON.stringify(v)
          }

          const paramsStr = Object.entries(frame.locals || {})
            .map(([k, v]) => `${k}=${formatParamVal(v)}`)
            .join(', ')

          // Stable key: only func_name + depth index.
          // Locals change every step — including them in the key
          // forces a full unmount/remount (the "blink" problem).
          const stableKey = `${frame.func_name}-${frame.depth}-${i}`

          return (
            <motion.div
              key={stableKey}
              initial={{ opacity: 0, y: -16 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -16, backgroundColor: 'rgba(79, 178, 134, 0.15)' }}
              transition={{ duration: 0.25, ease: 'easeOut' }}
              className="relative bg-panel border overflow-hidden"
              style={{
                borderColor: isActive ? 'var(--signal-amber)' : 'var(--border)',
                borderLeftWidth: isActive ? '3px' : '1px',
                borderRadius: 'var(--radius-md)',
                padding: '8px 12px',
              }}
            >
              {/* Function name */}
              <div className="flex items-center gap-2">
                <span className={`text-xs font-mono font-medium ${isActive ? 'text-amber' : 'text-chalk-muted'}`}>
                  {frame.func_name}
                </span>
                {isActive && (
                  <span className="text-[10px] font-mono bg-amber-dim text-amber px-1.5 py-0.5 rounded" style={{ borderRadius: 'var(--radius-sm)' }}>
                    active
                  </span>
                )}
              </div>

              {/* Parameters — updates in-place without re-animating the card */}
              {paramsStr && (
                <div className="mt-1 text-[11px] font-mono text-chalk-muted truncate">
                  ({paramsStr})
                </div>
              )}
            </motion.div>
          )
        })}
      </AnimatePresence>
    </div>
  )
}
