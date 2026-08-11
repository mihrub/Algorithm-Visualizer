import { X, Keyboard } from 'lucide-react'

interface HelpShortcutsModalProps {
  isOpen: boolean
  onClose: () => void
}

export default function HelpShortcutsModal({ isOpen, onClose }: HelpShortcutsModalProps) {
  if (!isOpen) return null

  const shortcuts = [
    { key: "Space", action: "Toggle Play / Pause execution" },
    { key: "←", action: "Step Backward 1 step" },
    { key: "→", action: "Step Forward 1 step" },
    { key: "C", action: "Switch to Code tab (Monaco editor)" },
    { key: "E", action: "Switch to Explanation tab" },
    { key: "V", action: "Switch to Variables Tracker tab" },
    { key: "O", action: "Switch to Complexity Chart tab" },
    { key: "Q", action: "Switch to Practice Quiz tab" },
    { key: "B", action: "Toggle Algorithms Sidebar" },
  ]

  return (
    <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-panel border border-token rounded-xl max-w-md w-full overflow-hidden shadow-2xl flex flex-col">
        {/* Header */}
        <div className="px-5 py-3 border-b border-token flex items-center justify-between bg-graphite/50">
          <div className="flex items-center gap-2 text-chalk font-display font-semibold text-sm">
            <Keyboard size={16} className="text-amber" />
            <span>Keyboard Shortcuts</span>
          </div>
          <button onClick={onClose} className="text-chalk-muted hover:text-chalk transition-colors">
            <X size={18} />
          </button>
        </div>

        {/* Shortcuts List */}
        <div className="p-5 flex flex-col gap-2 font-mono text-xs">
          {shortcuts.map((s, idx) => (
            <div key={idx} className="flex items-center justify-between py-1 border-b border-token/50 last:border-0">
              <kbd className="bg-graphite border border-token text-amber px-2 py-0.5 rounded font-bold">
                {s.key}
              </kbd>
              <span className="text-chalk-muted font-sans text-xs">{s.action}</span>
            </div>
          ))}
        </div>

        {/* Footer */}
        <div className="px-5 py-2.5 border-t border-token bg-graphite/40 flex justify-end">
          <button
            onClick={onClose}
            className="px-4 py-1 bg-amber text-graphite font-semibold text-xs rounded hover:opacity-90 transition-opacity font-mono"
          >
            Got it
          </button>
        </div>
      </div>
    </div>
  )
}
