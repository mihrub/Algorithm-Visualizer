import { useEffect, useMemo, useState } from 'react'
import { Play, RotateCcw, Shuffle } from 'lucide-react'
import Dialog from './Dialog'
import type { Algorithm } from '../lib/algo'
import { defaultInputFor } from '../lib/defaultInputs'

interface Props {
  algorithm: Algorithm | null
  open: boolean
  onClose: () => void
  /** Resolves when the new trace is showing; rejects with a message to show. */
  onApply: (input: any) => Promise<void>
}

type Shape = 'array' | 'object-array' | 'graph' | 'other'

function shapeOf(tmpl: any): Shape {
  if (Array.isArray(tmpl) && tmpl.every(v => typeof v === 'number')) return 'array'
  if (tmpl && typeof tmpl === 'object' && Array.isArray(tmpl.arr)) return 'object-array'
  if (tmpl && typeof tmpl === 'object' && ('graph' in tmpl || 'edges' in tmpl)) return 'graph'
  return 'other'
}

/** Checks the edited JSON against the template's shape before sending, so a
 *  graph algorithm never receives a plain list and fails on the server. */
function validate(value: any, tmpl: any): string | null {
  const shape = shapeOf(tmpl)
  if (shape === 'array') {
    if (!Array.isArray(value) || !value.every(v => typeof v === 'number')) return 'Expected a list of numbers, like [5, 2, 9, 1].'
    if (value.length < 2) return 'Use at least 2 numbers.'
    if (value.length > 40) return 'Use at most 40 numbers, or the trace gets too long to follow.'
    return null
  }
  if (!value || typeof value !== 'object' || Array.isArray(value)) return `Expected an object with ${Object.keys(tmpl).map(k => `"${k}"`).join(', ')}.`
  const missing = Object.keys(tmpl).filter(k => !(k in value))
  if (missing.length) return `Missing ${missing.map(k => `"${k}"`).join(', ')}.`
  if (shape === 'object-array' && !(Array.isArray(value.arr) && value.arr.every((v: any) => typeof v === 'number'))) return '"arr" must be a list of numbers.'
  if ('graph' in tmpl && (typeof value.graph !== 'object' || Array.isArray(value.graph))) return '"graph" must map each node to its neighbours, like {"A": {"B": 4}}.'
  if ('edges' in tmpl && !Array.isArray(value.edges)) return '"edges" must be a list like [{"u": "A", "v": "B", "w": 4}].'
  return null
}

export default function CustomInputModal({ algorithm, open, onClose, onApply }: Props) {
  const tmpl = useMemo(() => (algorithm ? defaultInputFor(algorithm.id, algorithm) : null), [algorithm])
  const shape = shapeOf(tmpl)
  const [text, setText] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [busy, setBusy] = useState(false)
  const [size, setSize] = useState(8)

  useEffect(() => {
    if (open && tmpl) { setText(JSON.stringify(tmpl, null, 2)); setError(null); setBusy(false) }
  }, [open, tmpl])

  if (!algorithm) return null

  const parsed = (() => { try { return { ok: true as const, value: JSON.parse(text) } } catch (e: any) { return { ok: false as const, msg: e.message as string } } })()

  const setArray = (arr: number[]) => {
    if (shape === 'array') setText(JSON.stringify(arr))
    else if (shape === 'object-array') {
      const next: any = { ...(parsed.ok && parsed.value && typeof parsed.value === 'object' ? parsed.value : tmpl), arr }
      if ('target' in tmpl) next.target = arr[Math.floor(arr.length / 2)]
      if ('k' in tmpl) next.k = Math.min(Math.max(1, tmpl.k), arr.length)
      setText(JSON.stringify(next, null, 2))
    }
    setError(null)
  }
  const presets: [string, () => number[]][] = [
    ['Random', () => Array.from({ length: size }, () => 10 + Math.floor(Math.random() * 90))],
    ['Sorted', () => Array.from({ length: size }, (_, i) => (i + 1) * 10)],
    ['Reversed', () => Array.from({ length: size }, (_, i) => (size - i) * 10)],
    ['Nearly sorted', () => { const a = Array.from({ length: size }, (_, i) => (i + 1) * 10); if (a.length > 3) [a[1], a[a.length - 2]] = [a[a.length - 2], a[1]]; return a }],
  ]
  const directed = parsed.ok && parsed.value && typeof parsed.value === 'object' && Boolean(parsed.value.directed)
  const setDirected = (d: boolean) => {
    if (!parsed.ok || !parsed.value || typeof parsed.value !== 'object') return
    setText(JSON.stringify({ ...parsed.value, directed: d }, null, 2))
  }

  const apply = async () => {
    if (!parsed.ok) { setError(`That isn't valid JSON: ${parsed.msg}`); return }
    const problem = validate(parsed.value, tmpl)
    if (problem) { setError(problem); return }
    setBusy(true); setError(null)
    try {
      await onApply(parsed.value)
      onClose()
    } catch (e: any) {
      setError(e?.message || 'The trace could not be built for this input.')
    } finally {
      setBusy(false)
    }
  }

  return (
    <Dialog
      open={open}
      onClose={onClose}
      title={`Your input for ${algorithm.name}`}
      footer={
        <>
          <button type="button" className="btn btn-ghost mr-auto" onClick={() => { setText(JSON.stringify(tmpl, null, 2)); setError(null) }}>
            <RotateCcw size={15} /> Reset
          </button>
          <button type="button" className="btn" onClick={onClose}>Cancel</button>
          <button type="button" className="btn btn-primary" onClick={apply} disabled={busy}>
            <Play size={15} /> {busy ? 'Tracing…' : 'Run trace'}
          </button>
        </>
      }
    >
      <div className="flex flex-col gap-4">
        {(shape === 'array' || shape === 'object-array') && (
          <fieldset className="flex flex-col gap-2">
            <legend className="mb-1 text-[14px] font-bold text-ink">Fill with</legend>
            <div className="flex flex-wrap items-center gap-2">
              {presets.map(([label, make]) => (
                <button key={label} type="button" className="btn" onClick={() => setArray(make())}>
                  {label === 'Random' && <Shuffle size={15} />} {label}
                </button>
              ))}
              <label className="ml-auto flex items-center gap-2 text-[14px] text-ink-2">
                Size
                <select className="field h-[34px] w-[70px] px-2 font-mono" value={size} onChange={e => setSize(Number(e.target.value))}>
                  {[5, 6, 8, 10, 12, 16].map(s => <option key={s} value={s}>{s}</option>)}
                </select>
              </label>
            </div>
          </fieldset>
        )}
        {shape === 'graph' && 'graph' in (tmpl || {}) && (
          <fieldset className="flex items-center justify-between gap-3">
            <legend className="sr-only">Edge direction</legend>
            <span className="text-[14px] font-bold text-ink">Edges</span>
            <div className="seg" role="group" aria-label="Edge direction">
              <button type="button" aria-pressed={!directed} onClick={() => setDirected(false)}>Undirected</button>
              <button type="button" aria-pressed={directed} onClick={() => setDirected(true)}>Directed</button>
            </div>
          </fieldset>
        )}
        <label className="flex flex-col gap-1.5">
          <span className="text-[14px] font-bold text-ink">Input as JSON</span>
          <textarea
            value={text}
            onChange={e => { setText(e.target.value); setError(null) }}
            rows={9}
            spellCheck={false}
            aria-invalid={Boolean(error) || !parsed.ok}
            aria-describedby="input-help"
            className={`field h-auto resize-y py-2.5 font-mono text-[14px] leading-relaxed ${error || !parsed.ok ? '!border-red' : ''}`}
          />
          <span id="input-help" className={`text-[13.5px] ${error || !parsed.ok ? 'font-semibold text-red' : 'text-pencil'}`} role={error ? 'alert' : undefined}>
            {error ?? (!parsed.ok ? 'Not valid JSON yet.' : 'Runs the real algorithm on this input in the tracer.')}
          </span>
        </label>
      </div>
    </Dialog>
  )
}
