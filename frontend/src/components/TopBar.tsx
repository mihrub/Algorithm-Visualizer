import { Menu, SlidersHorizontal, BookOpenText, Keyboard, Sun, Moon, PanelLeft } from 'lucide-react'
import Wordmark from './Wordmark'

interface Props {
  mode: 'visualize' | 'compare'
  onModeChange: (m: 'visualize' | 'compare') => void
  theme: 'light' | 'dark'
  onToggleTheme: () => void
  onOpenInput: () => void
  onOpenCheatSheet: () => void
  onOpenShortcuts: () => void
  onToggleRail: () => void
  onOpenDrawer: () => void
  canEditInput: boolean
}

export default function TopBar(p: Props) {
  return (
    <header className="flex h-14 shrink-0 items-center gap-2 border-b-2 border-rule-strong bg-sheet px-2 sm:gap-3 sm:px-4">
      <button type="button" className="btn btn-ghost btn-icon lg:hidden" onClick={p.onOpenDrawer} aria-label="Open algorithm list">
        <Menu size={18} />
      </button>
      <button type="button" className="btn btn-ghost btn-icon hidden lg:inline-flex" onClick={p.onToggleRail} aria-label="Show or hide the algorithm list (B)" title="Algorithm list (B)">
        <PanelLeft size={18} />
      </button>

      <a href="/" className="flex items-center gap-2 rounded-md text-ink no-underline" aria-label="AlgoBench home">
        <Wordmark compactOnMobile />
      </a>

      <div className="seg ml-auto shrink-0 sm:ml-4" role="group" aria-label="Mode">
        <button type="button" aria-pressed={p.mode === 'visualize'} onClick={() => p.onModeChange('visualize')}>Visualize</button>
        <button type="button" aria-pressed={p.mode === 'compare'} onClick={() => p.onModeChange('compare')}>Compare</button>
      </div>

      <div className="flex shrink-0 items-center gap-2 sm:ml-auto">
        <button type="button" className="btn hidden sm:inline-flex" onClick={p.onOpenInput} disabled={!p.canEditInput} title="Run on your own input">
          <SlidersHorizontal size={16} /> <span className="hidden xl:inline">Custom input</span>
        </button>
        <button type="button" className="btn hidden sm:inline-flex" onClick={p.onOpenCheatSheet} title="Cheat sheet for every algorithm">
          <BookOpenText size={16} /> <span className="hidden xl:inline">Cheat sheet</span>
        </button>
        <button type="button" className="btn btn-icon hidden md:inline-flex" onClick={p.onOpenShortcuts} aria-label="Keyboard shortcuts" title="Keyboard shortcuts (?)">
          <Keyboard size={16} />
        </button>
        <button type="button" className="btn btn-icon" onClick={p.onToggleTheme} aria-label={p.theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'} title={p.theme === 'dark' ? 'Light theme (for projectors)' : 'Dark theme (for night study)'}>
          {p.theme === 'dark' ? <Sun size={16} /> : <Moon size={16} />}
        </button>
      </div>
    </header>
  )
}
