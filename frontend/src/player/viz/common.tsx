import { createContext, useContext, useLayoutEffect, useRef, useState, type CSSProperties, type ReactNode } from 'react'
import { createPortal } from 'react-dom'
import { ringPath } from './shared'

/** The red-pen ring over an HTML box of known size. Remounts (and redraws)
 *  whenever `mark` changes, which is once per step. */
export function PenRing({ w, h, pad = 10, mark }: { w: number; h: number; pad?: number; mark: string | number }) {
  const W = w + pad * 2
  const H = h + pad * 2
  return (
    <svg
      key={mark}
      aria-hidden
      className="pen-ring absolute"
      width={W}
      height={H}
      style={{ left: -pad, top: -pad }}
      viewBox={`0 0 ${W} ${H}`}
    >
      <path d={ringPath(W / 2, H / 2, W / 2 - 2, H / 2 - 2)} pathLength={1} />
    </svg>
  )
}

/** The same ring inside an existing SVG. */
export function SvgPenRing({ cx, cy, r, mark }: { cx: number; cy: number; r: number; mark: string | number }) {
  return (
    <g key={mark} className="pen-ring" aria-hidden>
      <path d={ringPath(cx, cy, r, r * 0.92)} pathLength={1} />
    </g>
  )
}

/** Places its child on whole 20px graph-paper squares: centred in the stage,
 *  then rounded to the grid, so cells sit on the ruled lines. */
export function GridSnap({ children, className = '' }: { children: ReactNode; className?: string }) {
  const outer = useRef<HTMLDivElement>(null)
  const inner = useRef<HTMLDivElement>(null)
  const [pos, setPos] = useState<{ x: number; y: number } | null>(null)

  useLayoutEffect(() => {
    const o = outer.current, i = inner.current
    if (!o || !i) return
    const place = () => {
      const ow = o.clientWidth, oh = o.clientHeight
      const iw = i.offsetWidth, ih = i.offsetHeight
      const x = iw >= ow - 40 ? 20 : Math.round((ow - iw) / 2 / 20) * 20
      const y = ih >= oh - 40 ? 20 : Math.round((oh - ih) / 2 / 20) * 20
      setPos(p => (p && p.x === x && p.y === y ? p : { x, y }))
    }
    place()
    const ro = new ResizeObserver(place)
    ro.observe(o)
    ro.observe(i)
    return () => ro.disconnect()
  }, [])

  const style: CSSProperties = pos
    ? { position: 'absolute', left: pos.x, top: pos.y, paddingRight: 20, paddingBottom: 20 }
    : { position: 'absolute', left: 20, top: 20, visibility: 'hidden' }

  return (
    <div ref={outer} className={`relative h-full w-full overflow-auto ${className}`}>
      <div ref={inner} style={style}>{children}</div>
    </div>
  )
}

export interface LegendItem { label: string; className?: string; style?: CSSProperties; ring?: boolean }

export function Legend({ items }: { items: LegendItem[] }) {
  return (
    <div className="legend" role="list" aria-label="Legend">
      {items.map(it => (
        <span key={it.label} role="listitem">
          {it.ring ? (
            <svg width="18" height="16" viewBox="0 0 18 16" aria-hidden>
              <path d={ringPath(9, 8, 7.5, 6)} fill="none" stroke="var(--red)" strokeWidth="2" strokeLinecap="round" />
            </svg>
          ) : (
            <i className={`swatch ${it.className || ''}`} style={it.style} />
          )}
          {it.label}
        </span>
      ))}
    </div>
  )
}

/** Where a view's note goes: the caption strip above the stage (see StageCaption). */
export interface CaptionSlots { lead: HTMLElement | null; facts: HTMLElement | null }
export const CaptionContext = createContext<CaptionSlots>({ lead: null, facts: null })

/** A view's own words about the stage. `lead` is its headline, shown only when
 *  the tracer has no sentence for the step; the children are short facts
 *  (sizes, depth, mode) shown under it. Both land in the caption strip, so
 *  nothing floats over the drawing. */
export function StageNote({ lead, children }: { lead?: ReactNode; children?: ReactNode }) {
  const slots = useContext(CaptionContext)
  return (
    <>
      {lead && slots.lead && createPortal(lead, slots.lead)}
      {children && slots.facts && createPortal(children, slots.facts)}
    </>
  )
}

/** The key, as a quiet line along the stage's bottom edge: no box over the drawing. */
export function StageLegend({ items }: { items: LegendItem[] }) {
  return (
    <div className="pointer-events-none absolute bottom-2.5 left-4 right-4 z-10 [&_.legend]:text-[12px] [&_.legend]:text-pencil">
      <Legend items={items} />
    </div>
  )
}

