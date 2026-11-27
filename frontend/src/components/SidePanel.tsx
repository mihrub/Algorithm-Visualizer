import { useRef, type ReactNode, type KeyboardEvent } from 'react'

export interface PanelTab { id: string; label: string; key: string; content: ReactNode }

/** Tabs for the reading side of the workbench. Arrow keys move between tabs;
 *  the letter shortcuts work from anywhere. */
export default function SidePanel({ tabs, active, onChange }: { tabs: PanelTab[]; active: string; onChange: (id: string) => void }) {
  const refs = useRef<Record<string, HTMLButtonElement | null>>({})
  const current = tabs.find(t => t.id === active) ?? tabs[0]

  const onKey = (e: KeyboardEvent) => {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return
    e.preventDefault()
    e.stopPropagation()
    const i = tabs.findIndex(t => t.id === current.id)
    const next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length]
    onChange(next.id)
    refs.current[next.id]?.focus()
  }

  return (
    <div className="flex h-full min-h-0 flex-col bg-surface">
      <div role="tablist" aria-label="Panels" onKeyDown={onKey} className="flex shrink-0 overflow-x-auto overflow-y-hidden border-b-[1.5px] border-rule px-2">
        {tabs.map(t => {
          const on = t.id === current.id
          return (
            <button
              key={t.id}
              ref={el => { refs.current[t.id] = el }}
              role="tab"
              id={`tab-${t.id}`}
              aria-selected={on}
              aria-controls={`panel-${t.id}`}
              tabIndex={on ? 0 : -1}
              title={`${t.label} (${t.key})`}
              aria-keyshortcuts={t.key}
              onClick={() => onChange(t.id)}
              className={`relative flex shrink-0 items-center px-3.5 pb-2.5 pt-3 text-[14.5px] font-semibold transition-colors duration-150 ${on ? 'text-ink' : 'text-pencil hover:text-ink'}`}
            >
              {t.label}
              {on && <span className="absolute inset-x-2 bottom-0 h-[3px] rounded-full bg-red" aria-hidden />}
            </button>
          )
        })}
      </div>
      <div role="tabpanel" id={`panel-${current.id}`} aria-labelledby={`tab-${current.id}`} className="min-h-0 flex-1 overflow-y-auto">
        {current.content}
      </div>
    </div>
  )
}
