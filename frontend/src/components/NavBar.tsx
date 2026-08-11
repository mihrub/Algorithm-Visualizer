import { Zap, Brain, Play, Pause, SkipBack, SkipForward, Sliders, BookOpen, HelpCircle } from 'lucide-react'

interface NavBarProps {
  mode: 'visualize' | 'compare'
  onModeChange: (mode: 'visualize' | 'compare') => void
  speed: number
  onSpeedChange: (speed: number) => void
  onAITutor: () => void
  selectedAlgoId?: string | null
  categoryName?: string
  algorithmName?: string
  currentStepIdx?: number
  maxSteps?: number
  isPlaying?: boolean
  onPlayPause?: () => void
  onStepChange?: (idx: number) => void
  onOpenCustomInput?: () => void
  onOpenCheatSheet?: () => void
  onOpenShortcuts?: () => void
}

export default function NavBar({
  mode,
  onModeChange,
  speed,
  onSpeedChange,
  onAITutor,
  selectedAlgoId,
  categoryName,
  algorithmName,
  currentStepIdx = 0,
  maxSteps = 1,
  isPlaying = false,
  onPlayPause,
  onStepChange,
  onOpenCustomInput,
  onOpenCheatSheet,
  onOpenShortcuts
}: NavBarProps) {
  const speeds = [0.1, 0.25, 0.5, 1, 1.5, 2, 3]

  return (
    <nav className="h-12 bg-panel border-b border-token flex items-center justify-between px-3 gap-2 shrink-0 select-none z-40 w-full overflow-hidden">
      {/* Left: App Logo & Breadcrumb */}
      <div className="flex items-center gap-2 shrink-0 max-w-[30%] overflow-hidden">
        <div className="flex items-center gap-1.5 shrink-0">
          <Zap size={17} className="text-amber" />
          <span className="font-display font-bold text-chalk text-sm tracking-tight hidden sm:inline">AlgoBench</span>
        </div>

        {algorithmName && (
          <div className="flex items-center gap-1 text-xs font-mono text-chalk-muted truncate min-w-0">
            <span className="text-chalk-muted/40">/</span>
            {categoryName && <span className="hidden xl:inline text-chalk-muted/70 truncate">{categoryName} &gt;</span>}
            <span className="text-amber font-medium truncate">{algorithmName}</span>
          </div>
        )}
      </div>

      {/* Center: Playback Controls (if algorithm active) OR Mode Switcher */}
      <div className="flex items-center gap-2 justify-center flex-1 max-w-md mx-auto min-w-0">
        {/* Mode Switcher */}
        <div className="flex items-center bg-graphite rounded border border-token p-0.5 shrink-0">
          <button
            onClick={() => onModeChange('visualize')}
            className={`px-2 py-0.5 text-[11px] font-medium rounded transition-colors ${mode === 'visualize' ? 'bg-amber text-graphite font-bold' : 'text-chalk-muted hover:text-chalk'}`}
          >
            Visualize
          </button>
          <button
            onClick={() => onModeChange('compare')}
            className={`px-2 py-0.5 text-[11px] font-medium rounded transition-colors ${mode === 'compare' ? 'bg-amber text-graphite font-bold' : 'text-chalk-muted hover:text-chalk'}`}
          >
            Compare
          </button>
        </div>

        {/* Playback Controls */}
        {selectedAlgoId && onStepChange && onPlayPause && (
          <div className="flex items-center gap-1.5 flex-1 min-w-0 max-w-xs">
            <button
              onClick={() => onStepChange(Math.max(0, currentStepIdx - 1))}
              className="p-1 text-chalk-muted hover:text-chalk transition-colors rounded hover:bg-graphite shrink-0"
              title="Previous Step (Left Arrow)"
            >
              <SkipBack size={13} />
            </button>

            <button
              onClick={onPlayPause}
              className="w-6 h-6 rounded-full bg-amber flex items-center justify-center text-graphite hover:opacity-90 transition-opacity shrink-0 shadow"
              title="Play / Pause (Space)"
            >
              {isPlaying ? <Pause size={12} /> : <Play size={12} className="ml-0.5" />}
            </button>

            <button
              onClick={() => onStepChange(Math.min(maxSteps - 1, currentStepIdx + 1))}
              className="p-1 text-chalk-muted hover:text-chalk transition-colors rounded hover:bg-graphite shrink-0"
              title="Next Step (Right Arrow)"
            >
              <SkipForward size={13} />
            </button>

            {/* Timeline Slider */}
            <div className="flex-1 h-1.5 bg-graphite rounded-full relative flex items-center group cursor-pointer min-w-[50px]">
              <input
                type="range"
                min="0"
                max={Math.max(0, maxSteps - 1)}
                value={currentStepIdx}
                onChange={(e) => onStepChange(parseInt(e.target.value))}
                className="absolute w-full h-full opacity-0 cursor-pointer z-10"
              />
              <div
                className="h-full rounded-full bg-amber"
                style={{
                  width: `${maxSteps > 1 ? (currentStepIdx / (maxSteps - 1)) * 100 : 0}%`
                }}
              />
              <div
                className="w-2.5 h-2.5 bg-chalk rounded-full shadow absolute -translate-x-1/2 transition-transform group-hover:scale-125"
                style={{ left: `${maxSteps > 1 ? (currentStepIdx / (maxSteps - 1)) * 100 : 0}%` }}
              />
            </div>

            {/* Step Counter */}
            <span className="text-[10px] font-mono text-chalk-muted bg-graphite border border-token px-1.5 py-0.5 rounded shrink-0">
              {currentStepIdx + 1}/{maxSteps || 1}
            </span>
          </div>
        )}
      </div>

      {/* Right: Actions, Speed, Tutor */}
      <div className="flex items-center gap-1.5 shrink-0">
        {selectedAlgoId && onOpenCustomInput && (
          <button
            onClick={onOpenCustomInput}
            className="flex items-center gap-1 px-2 py-1 text-[11px] font-mono text-chalk-muted hover:text-chalk bg-graphite border border-token hover:border-amber transition-colors rounded"
            title="Set custom input"
          >
            <Sliders size={12} className="text-amber" />
            <span className="hidden lg:inline">Input</span>
          </button>
        )}

        <div className="flex items-center gap-1 text-[11px] font-mono text-chalk-muted">
          <select
            value={speed}
            onChange={(e) => onSpeedChange(parseFloat(e.target.value))}
            className="bg-graphite border border-token text-chalk text-[11px] font-mono px-1 py-0.5 outline-none cursor-pointer rounded"
          >
            {speeds.map(s => (
              <option key={s} value={s}>{s}x</option>
            ))}
          </select>
        </div>

        <button
          onClick={onOpenCheatSheet}
          className="flex items-center gap-1 px-2 py-1 text-[11px] font-medium text-chalk bg-graphite border border-token hover:border-amber transition-colors rounded"
          title="Cheat Sheet"
        >
          <BookOpen size={12} className="text-teal" />
          <span className="hidden xl:inline">Cheat Sheet</span>
        </button>

        <button
          onClick={onOpenShortcuts}
          className="p-1 text-chalk-muted hover:text-chalk bg-graphite border border-token rounded transition-colors"
          title="Shortcuts"
        >
          <HelpCircle size={14} />
        </button>

        {selectedAlgoId && (
          <button
            onClick={onAITutor}
            className="flex items-center gap-1 px-2 py-1 text-[11px] font-medium text-chalk bg-graphite border border-token hover:border-amber transition-colors rounded"
          >
            <Brain size={13} className="text-amber" />
            <span className="hidden sm:inline">AI Tutor</span>
          </button>
        )}
      </div>
    </nav>
  )
}


