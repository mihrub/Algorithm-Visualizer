import { useMemo } from 'react'
import { Play, Pause, StepBack, StepForward, SkipBack, SkipForward } from 'lucide-react'
import type { TraceStep } from '../lib/algo'

interface Props {
  steps: TraceStep[]
  total: number
  index: number
  playing: boolean
  speed: number
  onIndex: (i: number) => void
  onPlay: () => void
  onSpeed: (s: number) => void
}

const SPEEDS = [0.25, 0.5, 1, 1.5, 2, 4]

/** Play controls and an exact scrubber: the steps that write are marked in red
 *  above the track, so you can see where the work happens before pressing play. */
export default function Transport({ steps, total, index, playing, speed, onIndex, onPlay, onSpeed }: Props) {
  const last = Math.max(0, total - 1)
  const writes = useMemo(() => {
    const n = Math.max(1, steps.length - 1)
    let w = ''
    for (let i = 1; i < steps.length; i++) {
      const x = ((i / n) * 1000).toFixed(1)
      if ((steps[i].swaps ?? 0) > (steps[i - 1].swaps ?? 0)) w += `M${x} 2V9`
    }
    return w
  }, [steps])
  const pct = last > 0 ? (index / last) * 100 : 0

  return (
    <div className="flex shrink-0 flex-wrap items-center gap-x-3 gap-y-2 border-t-2 border-rule-strong bg-sheet px-3 py-2.5 sm:flex-nowrap sm:px-4">
      <div className="flex items-center gap-1.5">
        <button type="button" className="btn btn-icon" onClick={() => onIndex(0)} disabled={index === 0} aria-label="First step (Home)" title="First step (Home)"><SkipBack size={16} /></button>
        <button type="button" className="btn btn-icon" onClick={() => onIndex(Math.max(0, index - 1))} disabled={index === 0} aria-label="Previous step (←)" title="Previous step (←)"><StepBack size={16} /></button>
        <button
          type="button"
          onClick={onPlay}
          disabled={total <= 1}
          className="grid size-11 place-items-center rounded-full bg-red transition-transform duration-150 ease-out active:scale-[0.94] disabled:opacity-40"
          style={{ color: 'var(--surface)' }}
          aria-label={playing ? 'Pause (Space)' : 'Play (Space)'}
          title={playing ? 'Pause (Space)' : 'Play (Space)'}
        >
          {playing ? <Pause size={19} fill="currentColor" /> : <Play size={19} fill="currentColor" className="ml-0.5" />}
        </button>
        <button type="button" className="btn btn-icon" onClick={() => onIndex(Math.min(last, index + 1))} disabled={index >= last} aria-label="Next step (→)" title="Next step (→)"><StepForward size={16} /></button>
        <button type="button" className="btn btn-icon" onClick={() => onIndex(last)} disabled={index >= last} aria-label="Last step (End)" title="Last step (End)"><SkipForward size={16} /></button>
      </div>

      <div className="relative order-last h-7 min-w-[160px] flex-1 basis-full sm:order-none sm:basis-auto">
        <svg className="absolute inset-0 h-full w-full" viewBox="0 0 1000 28" preserveAspectRatio="none" aria-hidden>
          <path d={writes} stroke="var(--red)" strokeWidth="1.25" vectorEffect="non-scaling-stroke" opacity={0.45} />
        </svg>
        <div className="absolute inset-x-0 top-[12px] h-[4px] rounded-full bg-rule" />
        <div className="absolute left-0 top-[12px] h-[4px] rounded-full bg-ink" style={{ width: `${pct}%` }} />
        <div className="absolute top-0 h-7 w-[3px] -translate-x-1/2 rounded-full bg-red" style={{ left: `${pct}%` }} />
        <input
          type="range"
          min={0}
          max={last}
          value={Math.min(index, last)}
          onChange={e => onIndex(Number(e.target.value))}
          className="absolute inset-0 h-full w-full cursor-pointer opacity-0"
          aria-label="Step"
          aria-valuetext={`Step ${index + 1} of ${total}`}
        />
      </div>

      <output className="shrink-0 font-mono text-[15px] font-bold text-ink" aria-live="off">
        {Math.min(index + 1, Math.max(total, 1))}<span className="font-normal text-pencil"> / {Math.max(total, 1)}</span>
      </output>

      <label className="flex shrink-0 items-center gap-1.5 text-[13px] text-pencil">
        <span className="sr-only sm:not-sr-only">Speed</span>
        <select value={speed} onChange={e => onSpeed(Number(e.target.value))} className="field h-[34px] w-[74px] px-2 font-mono font-bold">
          {SPEEDS.map(s => <option key={s} value={s}>{s}×</option>)}
        </select>
      </label>
    </div>
  )
}
