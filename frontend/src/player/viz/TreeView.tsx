import type { CSSProperties } from 'react'
import { SvgPenRing, StageNote, type LegendItem } from './common'
import { SVG_FONT } from './shared'
import { Frame, NullPointers, ExtrasRows, livePointer, tok, type Extra } from './StructViews'

/** A node-based binary tree (binary tree, BST, AVL). Nodes sit at their
 *  in-order column and depth and slide when the shape changes, so an AVL
 *  rotation is seen as a rotation. With heights, each node shows h and its
 *  balance factor; |bf| > 1 is marked in red. */

interface TreeState {
  nodes: Record<string, { val: any; left: number | null; right: number | null; h?: number }>
  root: number | null
  pointers?: Record<string, number | null>
  extras?: Extra[]
}

const R = 19, PX = 50, PY = 74
const EASE = 'cubic-bezier(0.2, 0.7, 0.2, 1)'

export function BinaryTreeView({ data, prevData, stepIdx }: { data: TreeState; prevData: TreeState | null; stepIdx: number }) {
  const nodes = data.nodes || {}
  const ids = Object.keys(nodes).map(Number)
  const hasH = ids.some(id => typeof nodes[String(id)].h === 'number')

  // In-order column, depth row. Pieces not hanging off the root (a node about
  // to be linked, the subtrees mid-rotation) are laid out to its right.
  const pos = new Map<number, { x: number; y: number }>()
  let col = 0
  let maxDepth = 0
  const seen = new Set<number>()
  const place = (id: number | null, depth: number) => {
    if (id == null || !nodes[String(id)] || seen.has(id)) return
    seen.add(id)
    const n = nodes[String(id)]
    place(n.left, depth + 1)
    pos.set(id, { x: col++, y: depth })
    maxDepth = Math.max(maxDepth, depth)
    place(n.right, depth + 1)
  }
  place(data.root, 0)
  const isChild = new Set<number>()
  for (const id of ids) {
    const n = nodes[String(id)]
    if (n.left != null) isChild.add(n.left)
    if (n.right != null) isChild.add(n.right)
  }
  for (const id of ids) if (!seen.has(id) && !isChild.has(id)) { col += 0.6; place(id, 0) }
  for (const id of ids) if (!seen.has(id)) place(id, 0)

  // Right margin leaves room for the last node's h/bf badge.
  const W = Math.max(col, 1) * PX + (hasH ? 96 : 48)
  const H = (maxDepth + 1) * PY + 30
  const at = (id: number) => { const p = pos.get(id)!; return { x: 24 + p.x * PX + PX / 2, y: 32 + p.y * PY } }

  const changed = new Set<number>()
  if (prevData?.nodes) {
    for (const id of ids) {
      const a = nodes[String(id)], b = prevData.nodes[String(id)]
      if (!b || a.val !== b.val || a.left !== b.left || a.right !== b.right || a.h !== b.h) changed.add(id)
    }
  }
  const live = livePointer(data.pointers, (data as any).live)
  const liveId = live ? data.pointers![live] : null
  const labels = new Map<number, string[]>()
  for (const [name, id] of Object.entries(data.pointers || {})) if (id != null && pos.has(id)) labels.set(id, [...(labels.get(id) || []), name])
  const hOf = (id: number | null) => (id == null || !nodes[String(id)] ? 0 : nodes[String(id)].h ?? 0)
  const unbalanced = hasH && ids.some(id => Math.abs(hOf(nodes[String(id)].left) - hOf(nodes[String(id)].right)) > 1)

  const legend: LegendItem[] = [{ label: 'Live pointer', ring: true }, { label: 'Changed this step', className: 'cell--write' }]
  const slide: CSSProperties = { transition: `transform 340ms ${EASE}` }

  return (
    <Frame
      w={W} h={H} label={`Binary tree with ${ids.length} nodes`} legend={legend}
      after={<><NullPointers pointers={data.pointers} /><ExtrasRows extras={data.extras} /></>}
      note={
        <StageNote>
          <span>{ids.length} {ids.length === 1 ? 'node' : 'nodes'}</span>
          <span>height {data.root != null ? maxDepthOf(nodes, data.root) : 0}</span>
          {hasH && <span className={unbalanced ? 'font-bold text-red' : ''}>{unbalanced ? 'unbalanced: |bf| > 1' : 'balanced'}</span>}
        </StageNote>
      }
    >
      {ids.length === 0 && <text x={W / 2} y={40} textAnchor="middle" fontSize={14} fontFamily={SVG_FONT} fill="var(--pencil)">root = NULL (empty tree)</text>}
      {ids.flatMap(id => {
        const n = nodes[String(id)]
        const a = at(id)
        return ([['l', n.left], ['r', n.right]] as const)
          .filter(([, c]) => c != null && pos.has(c))
          .map(([side, c]) => {
            const b = at(c!)
            const red = changed.has(c!) || changed.has(id)
            const edge = { transition: `d 340ms ${EASE}`, d: `path("M ${a.x} ${a.y} L ${b.x} ${b.y}")` } as CSSProperties
            return <path key={`${id}${side}`} style={edge} stroke={red ? 'var(--red)' : 'var(--ink-2)'} strokeWidth={red ? 2.5 : 1.75} fill="none" />
          })
      })}
      {ids.map(id => {
        const n = nodes[String(id)]
        const { x, y } = at(id)
        const red = changed.has(id)
        const bf = hOf(n.left) - hOf(n.right)
        const names = labels.get(id) || []
        const text = tok(n.val)
        return (
          <g key={id} style={{ ...slide, transform: `translate(${x}px, ${y}px)` }}>
            <circle r={R} fill={red ? 'var(--red-wash)' : 'var(--surface)'} stroke={red ? 'var(--red)' : 'var(--ink)'} strokeWidth={2} />
            <text y={5.5} textAnchor="middle" fontSize={text.length > 3 ? 12 : 15} fontWeight={700} fontFamily={SVG_FONT} fill={red ? 'var(--red)' : 'var(--ink)'}>{text}</text>
            {hasH && (
              <text x={R + 3} y={-R + 5} fontSize={10.5} fontWeight={700} fontFamily={SVG_FONT} fill={Math.abs(bf) > 1 ? 'var(--red)' : 'var(--pencil)'}>
                {`h${n.h ?? 0} bf${bf > 0 ? '+' : ''}${bf}`}
              </text>
            )}
            {names.map((name, i) => (
              <text key={name} y={R + 14 + i * 13} textAnchor="middle" fontSize={11.5} fontWeight={700} fontFamily={SVG_FONT}
                fill={name === live ? 'var(--red)' : name === 'root' ? 'var(--pencil)' : 'var(--ink-2)'}>{name}</text>
            ))}
            {liveId === id && <SvgPenRing cx={0} cy={0} r={R + 7} mark={`${stepIdx}-${id}`} />}
          </g>
        )
      })}
    </Frame>
  )
}

function maxDepthOf(nodes: TreeState['nodes'], root: number): number {
  const seen = new Set<number>()
  const go = (id: number | null): number => {
    if (id == null || !nodes[String(id)] || seen.has(id)) return 0
    seen.add(id)
    return 1 + Math.max(go(nodes[String(id)].left), go(nodes[String(id)].right))
  }
  return go(root)
}
