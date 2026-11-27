import { PenRing, GridSnap, StageLegend, type LegendItem } from './common'
import type { TraceStep } from '../../lib/algo'
import { rootLocals, topLocals } from '../../lib/algo'
import { useBox } from '../../lib/useBox'

interface Props {
  matrix: any[][]
  prevMatrix?: any[][] | null
  step: TraceStep
  stepIdx: number
  algoId?: string
}

/** A DP table or board drawn as ruled squares, with the input strings or
 *  item labels on its edges so a cell reads as "dp[i][j] for these prefixes". */
export default function MatrixView({ matrix, prevMatrix, step, stepIdx, algoId }: Props) {
  const ptrs = step.pointers || {}
  const rows = matrix.length
  const cols = Math.max(0, ...matrix.map(r => (Array.isArray(r) ? r.length : 0)))
  const [boxRef, box] = useBox<HTMLDivElement>()
  // Fit the whole table, labels included, inside the stage: 44px squares down to 20px.
  const fitW = ((box.w || 900) - 60) / (cols + 1)
  const fitH = ((box.h || 600) - 110) / (rows + 1)
  const size = Math.max(20, Math.min(44, Math.floor(Math.min(fitW, fitH))))
  const font = size >= 40 ? 15 : size >= 32 ? 13 : size >= 26 ? 11.5 : 10

  const ptrRow = pick(ptrs.row, ptrs.i, ptrs.left)
  const ptrCol = pick(ptrs.col, ptrs.j, ptrs.w, ptrs.c, ptrs.right)
  const tuple = Object.values(ptrs).find(p => Array.isArray(p) && p.length === 2 && typeof p[0] === 'number' && typeof p[1] === 'number') as number[] | undefined
  const liveR = ptrRow ?? tuple?.[0]
  const liveC = ptrCol ?? tuple?.[1]

  const { rowLabels, colLabels } = headers(matrix, step, rows, cols)
  const isBoard = algoId === 'n-queens' || algoId === 'rat-in-a-maze' || algoId === 'sudoku'

  const written = new Set<string>()
  if (prevMatrix && prevMatrix.length === rows) {
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      if (JSON.stringify(prevMatrix[r]?.[c]) !== JSON.stringify(matrix[r]?.[c])) written.add(`${r},${c}`)
    }
  }

  const legend: LegendItem[] = [{ label: 'Live cell', ring: true }, { label: 'Written this step', className: 'cell--write' }]
  if (algoId === 'n-queens') legend.push({ label: 'Queen', className: 'cell--key' })
  else if (algoId === 'rat-in-a-maze') legend.push({ label: 'Open / on path', className: 'cell--done' })

  const headCls = (on: boolean) =>
    `flex items-center justify-center font-mono font-bold ${on ? 'text-red' : 'text-pencil'}`

  return (
    <div ref={boxRef} className="relative h-full w-full">
      <GridSnap>
        <div role="table" aria-label="Table" className="inline-block">
          <div role="row" className="flex">
            <div style={{ width: size, height: size, marginLeft: -2 }} />
            {Array.from({ length: cols }, (_, c) => (
              <div key={c} role="columnheader" className={headCls(liveC === c)} style={{ width: size, height: size, fontSize: font, marginLeft: -2 }}>
                {colLabels[c]}
              </div>
            ))}
          </div>
          {matrix.map((row, r) => (
            <div key={r} role="row" className="flex">
              <div role="rowheader" className={headCls(liveR === r)} style={{ width: size, height: size, fontSize: font, marginLeft: -2, marginTop: -2 }}>
                {rowLabels[r]}
              </div>
              {Array.from({ length: cols }, (_, c) => {
                const val = Array.isArray(row) ? row[c] : undefined
                const isLive = liveR === r && liveC === c
                let cls = ''
                let text = val === null || val === undefined ? '' : String(val)
                if (val === 999999) text = '∞'
                if (val === -999999) text = '−∞'
                if (typeof val === 'boolean') { text = val ? 'T' : 'F'; cls = val ? 'cell--done' : 'cell--muted' }
                if (isBoard) {
                  if (algoId === 'n-queens') { text = val ? 'Q' : ''; if (val) cls = 'cell--key' }
                  else if (algoId === 'rat-in-a-maze') { cls = val ? 'cell--done' : 'cell--muted' }
                  else if (algoId === 'sudoku' && val === 0) { text = ''; cls = 'cell--muted' }
                }
                if (written.has(`${r},${c}`)) cls = 'cell--write'
                // Sudoku's 3×3 boxes get a heavier rule.
                const box = algoId === 'sudoku' && rows === 9
                  ? { borderRightWidth: c % 3 === 2 && c < 8 ? 3 : undefined, borderBottomWidth: r % 3 === 2 && r < 8 ? 3 : undefined }
                  : {}
                return (
                  <div
                    key={c}
                    role="cell"
                    className={`cell ${cls}`}
                    style={{ width: size, height: size, fontSize: text.length > 4 ? font - 2 : font, marginLeft: -2, marginTop: -2, borderWidth: 2, ...box }}
                    title={`[${r}][${c}] = ${text || '·'}`}
                  >
                    {text}
                    {isLive && <PenRing w={size} h={size} pad={8} mark={`${stepIdx}-${r}-${c}`} />}
                  </div>
                )
              })}
            </div>
          ))}
        </div>
      </GridSnap>
      <StageLegend items={legend} />
    </div>
  )
}

function pick(...vals: any[]): number | undefined {
  for (const v of vals) if (typeof v === 'number') return v
  return undefined
}

function headers(matrix: any[][], step: TraceStep, rows: number, cols: number) {
  const root = rootLocals(step)
  const top = topLocals(step)
  const s1 = root.s1 ?? top.s1 ?? root.word1 ?? top.word1 ?? root.text ?? top.text
  const s2 = root.s2 ?? top.s2 ?? root.word2 ?? top.word2 ?? root.pattern ?? top.pattern
  const wt = root.wt ?? top.wt
  const coins = root.coins ?? top.coins
  const graph = root.graph ?? top.graph

  let rowLabels: string[]
  if (typeof s1 === 'string' && s1.length === rows - 1) rowLabels = ['∅', ...s1.split('')]
  else if (typeof s1 === 'string' && s1.length === rows) rowLabels = s1.split('')
  else if (Array.isArray(wt) && wt.length === rows - 1) rowLabels = ['∅', ...wt.map((w: any) => `w${w}`)]
  else if (Array.isArray(coins) && coins.length === rows) rowLabels = coins.map((c: any) => `¢${c}`)
  else if (graph && typeof graph === 'object' && Object.keys(graph).length === rows) rowLabels = Object.keys(graph)
  else rowLabels = Array.from({ length: rows }, (_, r) => String(r))

  let colLabels: string[]
  if (typeof s2 === 'string' && s2.length === cols - 1) colLabels = ['∅', ...s2.split('')]
  else if (typeof s2 === 'string' && s2.length === cols) colLabels = s2.split('')
  else if (graph && typeof graph === 'object' && Object.keys(graph).length === cols) colLabels = Object.keys(graph)
  else colLabels = Array.from({ length: cols }, (_, c) => String(c))

  void matrix
  return { rowLabels, colLabels }
}
