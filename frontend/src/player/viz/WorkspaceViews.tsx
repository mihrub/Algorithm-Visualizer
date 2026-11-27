import type { ReactNode } from 'react'
import { GridSnap, StageNote } from './common'
import { formatValue } from '../../lib/algo'

const has = (v: any) => v !== undefined && v !== null

function Matrix({ title, m, tone }: { title: string; m: any[][]; tone?: 'result' }) {
  return (
    <figure className="flex flex-col items-center gap-2">
      <figcaption className="text-[14px] font-bold text-ink">{title}</figcaption>
      <div className="grid" style={{ gridTemplateColumns: `repeat(${m[0]?.length || 1}, 52px)` }}>
        {m.flatMap((row, r) => row.map((v, c) => (
          <div key={`${r}-${c}`} className={`cell ${tone === 'result' ? (v ? 'cell--done' : 'cell--muted') : ''}`} style={{ width: 52, height: 52, fontSize: 17, marginLeft: c ? -2 : 0, marginTop: r ? -2 : 0 }}>
            {String(v)}
          </div>
        )))}
      </div>
    </figure>
  )
}

function Op({ children }: { children: ReactNode }) {
  return <span className="self-center px-1 pt-7 font-mono text-[22px] font-bold text-ink-2" aria-hidden>{children}</span>
}

function Product({ name, formula, value }: { name: string; formula: string; value: any }) {
  const known = has(value)
  return (
    <div className={`rounded-md border-[1.5px] px-3 py-2 ${known ? 'border-ink bg-surface' : 'border-dashed border-pencil-soft'}`}>
      <div className="flex items-baseline justify-between gap-3">
        <span className="font-mono text-[14px] font-bold text-ink">{name}</span>
        <span className="font-mono text-[12px] text-pencil">{formula}</span>
      </div>
      <div className={`mt-1 font-mono text-[18px] font-bold ${known ? 'text-ink' : 'text-pencil'}`}>{known ? String(value) : '—'}</div>
    </div>
  )
}

export function StrassenView({ data }: { data: any }) {
  const d = data || {}
  const A = Array.isArray(d.matrix_A) ? d.matrix_A : [[0, 0], [0, 0]]
  const B = Array.isArray(d.matrix_B) ? d.matrix_B : [[0, 0], [0, 0]]
  const C = Array.isArray(d.result) ? d.result : [[0, 0], [0, 0]]
  const P = [
    ['P1', 'a(f − h)'], ['P2', '(a + b)h'], ['P3', '(c + d)e'], ['P4', 'd(g − e)'],
    ['P5', '(a + d)(e + h)'], ['P6', '(b − d)(g + h)'], ['P7', '(a − c)(e + f)'],
  ]
  const done = P.filter(([k]) => has(d[k.toLowerCase()])).length
  return (
    <div className="relative h-full w-full">
      <StageNote lead="Strassen: 7 products instead of 8"><span className="font-mono text-[13px] font-medium text-pencil">{done} of 7 computed</span></StageNote>
      <GridSnap>
        <div className="flex flex-col items-center gap-8">
          <div className="flex items-start gap-4">
            <Matrix title="A" m={A} /><Op>×</Op><Matrix title="B" m={B} /><Op>=</Op><Matrix title="C" m={C} tone="result" />
          </div>
          <div className="grid w-[640px] max-w-full grid-cols-4 gap-2">
            {P.map(([k, f]) => <Product key={k} name={k} formula={f} value={d[k.toLowerCase()]} />)}
          </div>
        </div>
      </GridSnap>
    </div>
  )
}

export function KaratsubaView({ data }: { data: any }) {
  const d = data || {}
  const x = d.num1 ?? 1234, y = d.num2 ?? 5678
  const res = has(d.res) ? d.res : null
  const Half = ({ label, v }: { label: string; v: any }) => (
    <div className="flex flex-col items-center gap-1">
      <span className="font-mono text-[12px] text-pencil">{label}</span>
      <div className={`cell ${has(v) ? '' : 'cell--dim'}`} style={{ minWidth: 72, height: 52, padding: '0 10px', fontSize: 18 }}>{has(v) ? String(v) : '—'}</div>
    </div>
  )
  return (
    <div className="relative h-full w-full">
      <StageNote lead="Karatsuba: 3 half-size products instead of 4" />
      <GridSnap>
        <div className="flex flex-col items-center gap-8">
          <div className="flex items-start gap-6">
            <figure className="flex flex-col items-center gap-2">
              <figcaption className="font-mono text-[15px] font-bold text-ink">x = {String(x)}</figcaption>
              <div className="flex gap-2"><Half label="high x₁" v={d.high1} /><Half label="low x₀" v={d.low1} /></div>
            </figure>
            <Op>×</Op>
            <figure className="flex flex-col items-center gap-2">
              <figcaption className="font-mono text-[15px] font-bold text-ink">y = {String(y)}</figcaption>
              <div className="flex gap-2"><Half label="high y₁" v={d.high2} /><Half label="low y₀" v={d.low2} /></div>
            </figure>
          </div>
          <div className="grid w-[600px] max-w-full grid-cols-3 gap-2">
            <Product name="z₂" formula="x₁ · y₁" value={d.z2} />
            <Product name="z₁" formula="(x₁+x₀)(y₁+y₀) − z₂ − z₀" value={d.z1} />
            <Product name="z₀" formula="x₀ · y₀" value={d.z0} />
          </div>
          <div className={`rounded-md border-2 px-6 py-3 text-center ${res !== null ? 'border-ok bg-ok-wash' : 'border-dashed border-pencil-soft'}`}>
            <div className="text-[13px] font-semibold text-pencil">z₂·10²ᵐ + z₁·10ᵐ + z₀</div>
            <div className={`font-mono text-[24px] font-bold ${res !== null ? 'text-ok' : 'text-pencil'}`}>{res !== null ? String(res) : '—'}</div>
          </div>
        </div>
      </GridSnap>
    </div>
  )
}

/** Fallback for steps whose state is a plain object (a trie, a locals snapshot). */
export function ObjectView({ data }: { data: any }) {
  if (!data || typeof data !== 'object') return null
  const entries = Object.entries(data)
  return (
    <div className="relative h-full w-full">
      <StageNote><span>State</span><span className="font-mono text-[13px] font-medium text-pencil">{entries.length} fields</span></StageNote>
      <GridSnap>
        <dl className="grid w-[520px] max-w-full grid-cols-[max-content_1fr] overflow-hidden rounded-md border-[1.5px] border-rule-strong bg-surface">
          {entries.map(([k, v]) => (
            <div key={k} className="contents">
              <dt className="border-b border-rule px-3 py-2 font-mono text-[14px] font-bold text-ink">{k}</dt>
              <dd className="border-b border-rule px-3 py-2 font-mono text-[14px] break-all text-ink-2">{formatValue(v)}</dd>
            </div>
          ))}
        </dl>
      </GridSnap>
    </div>
  )
}
