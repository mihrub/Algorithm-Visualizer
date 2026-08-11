import { useState, useMemo, useRef, useEffect } from 'react'
import { ChevronDown, Search, PanelLeftClose, PanelLeftOpen } from 'lucide-react'

interface Algorithm {
  id: string
  name: string
  category: string
  time_complexity: Record<string, string>
}

interface SidebarProps {
  algorithms: Algorithm[]
  selectedIds: string[]
  onSelect: (algo: Algorithm) => void
  mode: 'visualize' | 'compare'
  sidebarWidth: number
  onWidthChange: (width: number) => void
  isCollapsed: boolean
  onToggleCollapse: () => void
}

// Group algorithms by category
function groupByCategory(algos: Algorithm[]): Record<string, Algorithm[]> {
  const groups: Record<string, Algorithm[]> = {}
  for (const algo of algos) {
    if (!groups[algo.category]) groups[algo.category] = []
    groups[algo.category].push(algo)
  }
  return groups
}

export default function Sidebar({
  algorithms,
  selectedIds,
  onSelect,
  mode,
  sidebarWidth,
  onWidthChange,
  isCollapsed,
  onToggleCollapse
}: SidebarProps) {
  const [searchTerm, setSearchTerm] = useState('')
  const isDraggingRef = useRef(false)

  const filteredAlgos = useMemo(() => {
    if (!searchTerm.trim()) return algorithms
    const q = searchTerm.toLowerCase()
    return algorithms.filter(a =>
      a.name.toLowerCase().includes(q) || a.category.toLowerCase().includes(q)
    )
  }, [algorithms, searchTerm])

  const groups = groupByCategory(filteredAlgos)
  const [openCategories, setOpenCategories] = useState<Set<string>>(() => new Set(Object.keys(groups)))

  const toggleCategory = (cat: string) => {
    setOpenCategories(prev => {
      const next = new Set(prev)
      if (next.has(cat)) next.delete(cat)
      else next.add(cat)
      return next
    })
  }

  // Handle Drag Resizing
  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (!isDraggingRef.current) return
      const newWidth = Math.max(48, Math.min(420, e.clientX))
      onWidthChange(newWidth)
    }

    const handleMouseUp = () => {
      if (isDraggingRef.current) {
        isDraggingRef.current = false
        document.body.style.cursor = 'default'
        document.body.style.userSelect = 'auto'
      }
    }

    window.addEventListener('mousemove', handleMouseMove)
    window.addEventListener('mouseup', handleMouseUp)
    return () => {
      window.removeEventListener('mousemove', handleMouseMove)
      window.removeEventListener('mouseup', handleMouseUp)
    }
  }, [onWidthChange])

  const handleMouseDown = (e: React.MouseEvent) => {
    e.preventDefault()
    isDraggingRef.current = true
    document.body.style.cursor = 'col-resize'
    document.body.style.userSelect = 'none'
  }

  const handleExpand = () => {
    onToggleCollapse()
    if (sidebarWidth < 120) {
      onWidthChange(240)
    }
  }

  const handleCollapse = () => {
    onToggleCollapse()
    onWidthChange(44)
  }

  // Render Collapsed Sidebar Icon-Bar (44px)
  if (isCollapsed || sidebarWidth <= 60) {
    return (
      <aside
        style={{ width: '44px' }}
        onClick={handleExpand}
        title="Click to expand sidebar"
        className="shrink-0 h-full bg-panel border-r border-token flex flex-col items-center py-3 select-none relative z-30 overflow-hidden cursor-pointer hover:bg-graphite/50 transition-colors group"
      >
        <button
          onClick={(e) => { e.stopPropagation(); handleExpand(); }}
          className="p-1.5 text-chalk-muted group-hover:text-amber bg-graphite border border-token group-hover:border-amber rounded transition-colors mb-4 shrink-0"
          title="Expand Sidebar"
        >
          <PanelLeftOpen size={16} />
        </button>

        <div className="flex-1 flex flex-col items-center justify-center gap-2 text-[10px] font-mono text-chalk-muted/60 group-hover:text-amber/80 [writing-mode:vertical-lr] rotate-180 select-none tracking-widest transition-colors">
          <span>ALGORITHMS</span>
        </div>
      </aside>
    )
  }

  return (
    <aside
      style={{ width: `${sidebarWidth}px` }}
      className="shrink-0 h-full bg-panel border-r border-token flex flex-col select-none relative z-30 overflow-hidden"
    >
      {/* Search Input & Collapse Button */}
      <div className="p-2 border-b border-token flex items-center gap-1.5 bg-graphite/40 shrink-0">
        <div className="flex-1 flex items-center gap-1.5 bg-graphite border border-token rounded px-2 py-1 text-xs text-chalk-muted focus-within:border-amber transition-colors">
          <Search size={13} className="shrink-0 text-chalk-muted/70" />
          <input
            type="text"
            placeholder="Search..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full bg-transparent text-chalk outline-none text-xs placeholder:text-chalk-muted/50 font-sans"
          />
          {searchTerm && (
            <button
              onClick={() => setSearchTerm('')}
              className="text-[10px] text-chalk-muted hover:text-chalk font-mono"
            >
              ✕
            </button>
          )}
        </div>

        {/* Minimize Sidebar Button */}
        <button
          onClick={handleCollapse}
          className="p-1 text-chalk-muted hover:text-amber transition-colors rounded hover:bg-graphite shrink-0"
          title="Minimize Sidebar (more screen space)"
        >
          <PanelLeftClose size={15} />
        </button>
      </div>

      {/* Categories Header */}
      <div className="px-3 pt-2 pb-1 flex justify-between items-center shrink-0 border-b border-white/5 bg-panel">
        <span className="text-chalk-muted text-[10px] font-mono uppercase tracking-wider">Algorithms</span>
        {mode === 'compare' && (
          <span className="text-amber text-[10px] font-mono bg-amber-dim px-1.5 py-0.5 rounded">
            {selectedIds.length}/2 selected
          </span>
        )}
      </div>

      {/* Category Groups */}
      <div className="flex-1 overflow-y-auto custom-scrollbar py-1">
        {Object.keys(groups).length === 0 ? (
          <div className="p-4 text-xs text-chalk-muted text-center font-mono">No matches found</div>
        ) : (
          Object.entries(groups).map(([category, algos]) => {
            const isOpen = openCategories.has(category) || searchTerm.trim().length > 0
            return (
              <div key={category} className="mb-0.5">
                {/* Category Header */}
                <button
                  onClick={() => toggleCategory(category)}
                  className="w-full flex items-center justify-between px-3 py-1.5 text-chalk-muted hover:text-chalk transition-colors group"
                >
                  <span className="text-xs font-medium truncate pr-1">{category}</span>
                  <div className="flex items-center gap-1 shrink-0">
                    <span className="text-[10px] font-mono text-chalk-muted/60">
                      {algos.length}
                    </span>
                    <ChevronDown
                      size={12}
                      className={`transition-transform duration-200 text-chalk-muted/60 ${isOpen ? 'rotate-0' : '-rotate-90'}`}
                    />
                  </div>
                </button>

                {/* Algorithm Items */}
                {isOpen && (
                  <div className="flex flex-col pl-2">
                    {algos.map(algo => {
                      const isActive = selectedIds.includes(algo.id)
                      return (
                        <button
                          key={algo.id}
                          onClick={() => onSelect(algo)}
                          title={algo.name}
                          className={`w-full text-left px-3 py-1 text-[12px] transition-colors relative flex items-center justify-between group rounded-sm
                            ${isActive
                              ? 'text-amber bg-amber-dim font-medium'
                              : 'text-chalk-muted hover:text-chalk hover:bg-graphite/60'
                            }`}
                        >
                          <span className="truncate">{algo.name}</span>
                          {isActive && mode === 'compare' && (
                            <span className="text-[9px] font-mono text-amber shrink-0 ml-1">✓</span>
                          )}
                        </button>
                      )
                    })}
                  </div>
                )}
              </div>
            )
          })
        )}
      </div>

      {/* Resizer Handle */}
      <div
        onMouseDown={handleMouseDown}
        className="absolute right-0 top-0 bottom-0 w-1.5 cursor-col-resize hover:bg-amber/60 transition-colors z-40"
        title="Drag to resize sidebar"
      />
    </aside>
  )
}


