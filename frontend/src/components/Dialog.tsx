import { useEffect, useRef, type ReactNode } from 'react'
import { createPortal } from 'react-dom'
import { X } from 'lucide-react'

interface Props {
  open: boolean
  title: string
  onClose: () => void
  children: ReactNode
  footer?: ReactNode
  actions?: ReactNode
  width?: string
}

/** Modal shell: Esc closes, focus is trapped inside and returned on close. */
export default function Dialog({ open, title, onClose, children, footer, actions, width = 'max-w-lg' }: Props) {
  const panel = useRef<HTMLDivElement>(null)
  const opener = useRef<Element | null>(null)

  useEffect(() => {
    if (!open) return
    opener.current = document.activeElement
    const el = panel.current
    const focusables = () => [...(el?.querySelectorAll<HTMLElement>('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])') || [])].filter(n => !n.hasAttribute('disabled'))
    requestAnimationFrame(() => (focusables()[1] ?? focusables()[0])?.focus())
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') { e.stopPropagation(); onClose() }
      if (e.key === 'Tab') {
        const f = focusables()
        if (!f.length) return
        const first = f[0], last = f[f.length - 1]
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus() }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus() }
      }
    }
    document.addEventListener('keydown', onKey, true)
    return () => {
      document.removeEventListener('keydown', onKey, true)
      if (opener.current instanceof HTMLElement) opener.current.focus()
    }
  }, [open, onClose])

  if (!open) return null
  return createPortal(
    <div className="fixed inset-0 z-50 flex items-end justify-center p-0 sm:items-center sm:p-6" style={{ background: 'var(--overlay)' }} onMouseDown={e => { if (e.target === e.currentTarget) onClose() }}>
      <div
        ref={panel}
        role="dialog"
        aria-modal="true"
        aria-labelledby="dialog-title"
        className={`dialog-in flex max-h-[92vh] w-full ${width} flex-col overflow-hidden rounded-t-lg border-2 border-rule-strong bg-sheet sm:rounded-lg`}
      >
        <div className="flex shrink-0 items-center gap-3 border-b-[1.5px] border-rule px-5 py-3.5">
          <h2 id="dialog-title" className="min-w-0 flex-1 truncate text-[18px] font-extrabold text-ink">{title}</h2>
          {actions}
          <button type="button" className="btn btn-ghost btn-icon" onClick={onClose} aria-label="Close (Esc)"><X size={18} /></button>
        </div>
        <div className="min-h-0 flex-1 overflow-y-auto px-5 py-4">{children}</div>
        {footer && <div className="flex shrink-0 items-center justify-end gap-2 border-t-[1.5px] border-rule px-5 py-3">{footer}</div>}
      </div>
    </div>,
    document.body
  )
}
