/** A hand-ringed loop: an ellipse that overshoots its start a little, the way
 *  an examiner circles an answer. Returned as an SVG path in local px. */
export function ringPath(cx: number, cy: number, rx: number, ry: number, tilt = -7): string {
  const pts: string[] = []
  const turns = 1.08
  const start = (-100 * Math.PI) / 180
  const steps = 44
  const t0 = (tilt * Math.PI) / 180
  for (let s = 0; s <= steps; s++) {
    const t = s / steps
    const a = start + t * Math.PI * 2 * turns
    // Radius swells slightly mid-stroke and pulls in at the overshoot.
    const k = 1 + 0.035 * Math.sin(t * Math.PI) - (t > 0.92 ? (t - 0.92) * 0.6 : 0)
    const x = rx * k * Math.cos(a)
    const y = ry * k * Math.sin(a)
    const xr = cx + x * Math.cos(t0) - y * Math.sin(t0)
    const yr = cy + x * Math.sin(t0) + y * Math.cos(t0)
    pts.push(`${s === 0 ? 'M' : 'L'}${xr.toFixed(1)} ${yr.toFixed(1)}`)
  }
  return pts.join(' ')
}

export const SVG_FONT = 'Atkinson Hyperlegible Mono, ui-monospace, monospace'
