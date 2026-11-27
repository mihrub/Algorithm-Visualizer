import { useEffect, useMemo, useRef, useState, forwardRef } from 'react'
import { ChevronDown, Search, X } from 'lucide-react'
import type { Algorithm, CatalogGroup } from '../lib/algo'
import { ringPath } from '../player/viz/shared'

interface Props {
  catalog: CatalogGroup[]
  total: number
  selectedIds: string[]
  mode: 'visualize' | 'compare'
  onSelect: (a: Algorithm) => void
}

/** The question list: numbered sections of numbered algorithms. Only the
 *  section you are in starts open, so 200-odd entries stay a short table of
 *  contents; searching opens every match. */
const Sidebar = forwardRef<HTMLInputElement, Props>(function Sidebar({ catalog, total, selectedIds, mode, onSelect }, searchRef) {
  const [q, setQ] = useState('')
  // Sections the reader opened or closed by hand; the rest follow the selection.
  const [toggled, setToggled] = useState<Record<string, boolean>>({})
  const navRef = useRef<HTMLElement>(null)
  const selKey = selectedIds.join('|')
  const activeCats = useMemo(
    () => new Set(catalog.filter(g => g.items.some(it => selectedIds.includes(it.algo.id))).map(g => g.category)),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [catalog, selKey],
  )

  const groups = useMemo(() => {
    const term = q.trim().toLowerCase()
    if (!term) return catalog
    return catalog
      .map(g => ({ ...g, items: g.items.filter(it => it.algo.name.toLowerCase().includes(term) || g.category.toLowerCase().includes(term) || it.index === term) }))
      .filter(g => g.items.length)
  }, [catalog, q])

  const searching = q.trim() !== ''
  const isOpen = (cat: string) => searching || (toggled[cat] ?? activeCats.has(cat))
  const toggle = (cat: string) => setToggled(prev => ({ ...prev, [cat]: !isOpen(cat) }))

  // A new selection reopens its own section, even one closed by hand earlier.
  useEffect(() => {
    setToggled(prev => {
      const next = { ...prev }
      activeCats.forEach(c => { delete next[c] })
      return next
    })
  }, [activeCats])

  // Keep the selected entry in view (deep links land deep in the list).
  useEffect(() => {
    navRef.current?.querySelector('[aria-current="true"]')?.scrollIntoView({ block: 'nearest' })
  }, [selKey])

  return (
    <aside className="flex h-full min-h-0 flex-col bg-sheet" aria-label="Algorithms">
      <div className="shrink-0 border-b-[1.5px] border-rule p-3">
        <label className="relative block">
          <span className="sr-only">Search algorithms</span>
          <Search size={16} className="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2 text-pencil" />
          <input
            ref={searchRef}
            type="search"
            value={q}
            onChange={e => setQ(e.target.value)}
            onKeyDown={e => { if (e.key === 'Escape') { setQ(''); (e.target as HTMLInputElement).blur() } }}
            placeholder={`Search ${total} algorithms`}
            className="field pl-8 pr-14"
          />
          {q ? (
            <button type="button" onClick={() => setQ('')} className="absolute right-1.5 top-1/2 grid size-7 -translate-y-1/2 place-items-center rounded text-pencil hover:text-ink" aria-label="Clear search">
              <X size={15} />
            </button>
          ) : (
            <kbd className="kbd pointer-events-none absolute right-2 top-1/2 -translate-y-1/2">/</kbd>
          )}
        </label>
        {mode === 'compare' && (
          <p className="mt-2 text-[13px] text-ink-2">
            Pick two to compare. <span className="font-mono font-bold">{selectedIds.length}/2</span> chosen.
          </p>
        )}
      </div>

      <nav ref={navRef} className="min-h-0 flex-1 overflow-y-auto py-2">
        {groups.length === 0 && <p className="px-4 py-6 text-[14px] text-pencil">No algorithm matches “{q}”.</p>}
        {groups.map(g => {
          const open = isOpen(g.category)
          return (
            <section key={g.category} className="mb-1">
              <h2>
                <button
                  type="button"
                  onClick={() => toggle(g.category)}
                  aria-expanded={open}
                  className="flex w-full items-center gap-2 px-4 py-2 text-left text-ink hover:bg-surface"
                >
                  <span className="w-6 shrink-0 font-mono text-[12px] font-bold text-pencil">{g.number}</span>
                  <span className="flex-1 truncate text-[13px] font-bold uppercase tracking-[0.06em]">{g.category}</span>
                  <span className="font-mono text-[12px] text-pencil">{g.items.length}</span>
                  <ChevronDown size={15} className={`text-pencil transition-transform duration-200 ${open ? '' : '-rotate-90'}`} />
                </button>
              </h2>
              {open && (
                <ul>
                  {g.items.map(({ algo, index }) => {
                    const sel = selectedIds.indexOf(algo.id)
                    const active = sel !== -1
                    return (
                      <li key={algo.id}>
                        <button
                          type="button"
                          onClick={() => onSelect(algo)}
                          aria-current={active && mode === 'visualize' ? 'true' : undefined}
                          aria-pressed={mode === 'compare' ? active : undefined}
                          className={`group flex w-full items-baseline gap-2 px-4 py-[7px] text-left text-[14.5px] leading-snug transition-colors duration-150 ${active ? 'bg-surface font-bold text-ink' : 'text-ink-2 hover:bg-surface hover:text-ink'}`}
                        >
                          <span className={`relative ml-1 w-10 shrink-0 font-mono text-[12px] ${active ? 'font-bold text-red' : 'text-pencil'}`}>
                            {index}
                            {active && mode === 'visualize' && <IndexRing text={index} />}
                          </span>
                          <span className="min-w-0 flex-1">{algo.name}</span>
                          {mode === 'compare' && active && (
                            <span className="grid size-5 shrink-0 place-items-center self-center rounded bg-ink font-mono text-[11px] font-bold text-surface">{sel === 0 ? 'A' : 'B'}</span>
                          )}
                        </button>
                      </li>
                    )
                  })}
                </ul>
              )}
            </section>
          )
        })}
      </nav>
    </aside>
  )
})

/** The red-pen ring round the selected number, sized to it ("2.1" or "15.31"). */
function IndexRing({ text }: { text: string }) {
  const half = (text.length * 7.2) / 2
  const rx = half + 6.5, cx = half + 7, w = 2 * cx + 2
  return (
    <svg className="pointer-events-none absolute left-[-7px] top-[-7px] overflow-visible" width={w} height="28" viewBox={`0 0 ${w} 28`} aria-hidden>
      <path d={ringPath(cx, 14, rx, 11.5)} fill="none" stroke="var(--red)" strokeWidth="1.75" strokeLinecap="round" />
    </svg>
  )
}

export default Sidebar
