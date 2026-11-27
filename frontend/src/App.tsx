import { lazy, Suspense, useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { RefreshCw, WifiOff } from 'lucide-react'
import { API_BASE_URL } from './config'
import { FALLBACK_ALGORITHMS } from './data/algorithmsCatalog'
import { defaultInputFor } from './lib/defaultInputs'
import { useTheme } from './lib/theme'
import { useMedia } from './lib/useMedia'
import {
  type Algorithm, type Trace, type Lang,
  buildCatalog, indexOf, offlineTrace, activeLineFor, hasLineMap, sourceFor,
} from './lib/algo'
import TopBar from './components/TopBar'
import Sidebar from './components/Sidebar'
import AlgoHeader from './components/AlgoHeader'
import Transport from './components/Transport'
import SidePanel, { type PanelTab } from './components/SidePanel'
import CodeView from './components/CodeView'
import VariableTracker from './components/VariableTracker'
import NotesPanel from './components/NotesPanel'
import QuizPanel from './components/QuizPanel'
import CompareMetricsPanel from './components/CompareMetricsPanel'
import CustomInputModal from './components/CustomInputModal'
import CheatSheetModal from './components/CheatSheetModal'
import HelpShortcutsModal from './components/HelpShortcutsModal'
import TracePlayer from './player/TracePlayer'

// Recharts is the heaviest dependency and only the Complexity tab needs it.
const ComplexityChart = lazy(() => import('./components/ComplexityChart'))

type Mode = 'visualize' | 'compare'
// O was the old Complexity tab; the chart now lives in Notes, so O still opens it.
const TAB_KEYS: Record<string, string> = { c: 'code', v: 'variables', e: 'notes', o: 'notes', q: 'quiz' }
const START_ID = 'merge-sort'

async function fetchTrace(id: string, input: any): Promise<Trace> {
  let res: Response
  try {
    res = await fetch(`${API_BASE_URL}/api/trace`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ algorithm_id: id, input_data: input }),
    })
  } catch {
    throw Object.assign(new Error("Can't reach the tracer. Check that the backend is running, then try again."), { offline: true })
  }
  let data: any
  try { data = await res.json() } catch {
    throw new Error(`The tracer answered with an error page (HTTP ${res.status}). Try again in a moment.`)
  }
  if (!res.ok || data?.error || data?.detail) {
    const raw = String(data?.error || (typeof data?.detail === 'string' ? data.detail : JSON.stringify(data?.detail)) || `HTTP ${res.status}`)
    throw new Error(raw.replace(/^Execution error with custom input:\s*/, 'The algorithm stopped with an error on this input: '))
  }
  if (!Array.isArray(data?.steps) || data.steps.length === 0) {
    throw new Error('That input finished without running a single traced line. Try a larger input.')
  }
  return data as Trace
}

function initialId(): string {
  const h = decodeURIComponent(location.hash.replace(/^#/, ''))
  return FALLBACK_ALGORITHMS.some((a: Algorithm) => a.id === h) ? h : START_ID
}

export default function App() {
  const { theme, toggle: toggleTheme } = useTheme()
  const isDesktop = useMedia('(min-width: 1024px)')

  const [algorithms, setAlgorithms] = useState<Algorithm[]>(FALLBACK_ALGORITHMS)
  const catalog = useMemo(() => buildCatalog(algorithms), [algorithms])
  const byId = useMemo(() => new Map(algorithms.map(a => [a.id, a])), [algorithms])

  const [mode, setMode] = useState<Mode>('visualize')
  const [selected, setSelected] = useState<string[]>(() => [initialId()])
  const lastPrimary = useRef(selected[0])
  const [traces, setTraces] = useState<Record<string, Trace>>({})
  const [loading, setLoading] = useState(true)
  const [offline, setOffline] = useState(false)
  const [reloadKey, setReloadKey] = useState(0)
  // Benchmark result, keyed by the algorithm (and reload) it was measured for.
  const [complexity, setComplexity] = useState<{ key: string; data: any[] } | null>(null)

  const [stepIdx, setStepIdx] = useState(0)
  const [playing, setPlaying] = useState(false)
  const [speed, setSpeed] = useState(1)
  const [tab, setTab] = useState('code')
  const [lang, setLang] = useState<Lang>(() => (localStorage.getItem('algobench-lang') as Lang) || 'cpp')

  const [railOpen, setRailOpen] = useState(true)
  const [drawerOpen, setDrawerOpen] = useState(false)
  // The code panel takes about a third of a laptop screen (340 to 440px), so the stage keeps room at 1024px.
  const [sideW, setSideW] = useState(() => Math.round(Math.max(340, Math.min(440, window.innerWidth * 0.32))))
  const [inputOpen, setInputOpen] = useState(false)
  const [cheatOpen, setCheatOpen] = useState(false)
  const [keysOpen, setKeysOpen] = useState(false)
  const searchRef = useRef<HTMLInputElement>(null)
  const reqId = useRef(0)

  const selectedAlgos = selected.map(id => byId.get(id)).filter(Boolean) as Algorithm[]
  const primary = selectedAlgos[0] ?? null

  // Catalog from the API (falls back to the bundled copy).
  useEffect(() => {
    fetch(`${API_BASE_URL}/api/algorithms`)
      .then(r => r.json())
      .then(d => { if (Array.isArray(d) && d.length) setAlgorithms(prev => d.map((a: Algorithm) => ({ ...prev.find(p => p.id === a.id), ...a }))) })
      .catch(() => setOffline(true))
  }, [])

  // Trace whatever is selected. A newer selection always wins over a slower, older request.
  const selKey = selected.join('|')
  useEffect(() => {
    const algos = selected.map(id => byId.get(id)).filter(Boolean) as Algorithm[]
    if (!algos.length) { setLoading(false); return }
    const my = ++reqId.current
    setLoading(true); setPlaying(false); setStepIdx(0)
    let anyOffline = false
    Promise.all(algos.map(async a => {
      try { return [a.id, await fetchTrace(a.id, defaultInputFor(a.id, a))] as const }
      catch { anyOffline = true; return [a.id, offlineTrace(a)] as const }
    })).then(pairs => {
      if (my !== reqId.current) return
      setTraces(Object.fromEntries(pairs))
      setOffline(anyOffline)
      setLoading(false)
    })
    // byId changes when the API catalog lands; the trace does not depend on it.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selKey, reloadKey])

  // Benchmark for the Notes tab. It runs the algorithm at several sizes, so it is
  // fetched only when Notes is open, never alongside the trace a reader waits for.
  const cxKey = primary ? `${primary.id}|${reloadKey}` : ''
  const wantCx = !!primary && mode === 'visualize' && tab === 'notes'
  useEffect(() => {
    if (!wantCx || complexity?.key === cxKey) return
    let live = true
    fetch(`${API_BASE_URL}/api/complexity/${primary!.id}`)
      .then(r => r.json())
      .then(d => { if (live) setComplexity({ key: cxKey, data: Array.isArray(d?.data) ? d.data : [] }) })
      .catch(() => { if (live) setComplexity({ key: cxKey, data: [] }) })
    return () => { live = false }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [cxKey, wantCx])

  // Keep the URL and title on the current algorithm, so a link opens it.
  useEffect(() => {
    if (!primary) return
    lastPrimary.current = primary.id
    if (mode === 'visualize') history.replaceState(null, '', `#${primary.id}`)
    document.title = `${primary.name} · AlgoBench`
  }, [primary?.id, mode])

  useEffect(() => { localStorage.setItem('algobench-lang', lang) }, [lang])

  // Links like /app/#dijkstra (and back/forward) switch the algorithm in place.
  useEffect(() => {
    const onHash = () => {
      const id = decodeURIComponent(location.hash.replace(/^#/, ''))
      if (id && byId.has(id)) { setMode('visualize'); setSelected([id]) }
    }
    window.addEventListener('hashchange', onHash)
    return () => window.removeEventListener('hashchange', onHash)
  }, [byId])

  const changeMode = (m: Mode) => {
    setMode(m)
    if (m === 'visualize') setSelected(s => (s.length ? [s[0]] : [lastPrimary.current]))
  }

  const select = (a: Algorithm) => {
    setDrawerOpen(false)
    if (mode === 'visualize') { setSelected([a.id]); return }
    setSelected(s => s.includes(a.id) ? s.filter(x => x !== a.id) : s.length < 2 ? [...s, a.id] : [s[1], a.id])
  }

  const primaryTrace = primary ? traces[primary.id] ?? null : null
  const maxSteps = mode === 'compare'
    ? Math.max(0, ...selectedAlgos.map(a => traces[a.id]?.steps.length ?? 0))
    : primaryTrace?.steps.length ?? 0
  const clampIdx = (i: number) => Math.max(0, Math.min(i, Math.max(0, maxSteps - 1)))
  const idx = clampIdx(stepIdx)
  const step = primaryTrace?.steps[Math.min(idx, (primaryTrace?.steps.length ?? 1) - 1)] ?? null
  const prevStep = idx > 0 ? primaryTrace?.steps[idx - 1] ?? null : null
  const activeLine = activeLineFor(step, lang, primaryTrace)
  // Until the trace arrives, the code panel shows the bundled source (no line marked yet),
  // rather than an empty sheet with a "not line-mapped" warning.
  const codeTrace = primaryTrace ?? (primary?.code ? {
    code: primary.code, cpp_code: primary.cpp_code || '', pseudocode: primary.pseudocode || '',
    line_map: primary.line_map || {}, pseudo_line_map: primary.pseudo_line_map || {},
  } as Trace : null)
  const mapped = hasLineMap(lang, codeTrace)
  const lineText = activeLine ? (sourceFor(primaryTrace, lang).split('\n')[activeLine - 1] || '').trim() : ''

  // Steps arriving faster than the pen stroke (held arrow keys, fast playback) skip its draw-on.
  const lastStepAt = useRef(0)
  useEffect(() => {
    const now = performance.now()
    if (now - lastStepAt.current < 220) document.documentElement.dataset.fastSteps = ''
    else delete document.documentElement.dataset.fastSteps
    lastStepAt.current = now
  }, [idx])

  // Playback. Pressing play at the end starts over.
  useEffect(() => {
    if (!playing) return
    if (idx >= maxSteps - 1) { setPlaying(false); return }
    const t = setTimeout(() => setStepIdx(i => clampIdx(i + 1)), Math.round(700 / speed))
    return () => clearTimeout(t)
  }, [playing, idx, maxSteps, speed])

  const togglePlay = useCallback(() => {
    if (maxSteps <= 1) return
    setPlaying(p => {
      if (!p && idx >= maxSteps - 1) setStepIdx(0)
      return !p
    })
  }, [idx, maxSteps])

  const goTo = useCallback((i: number) => { setPlaying(false); setStepIdx(Math.max(0, Math.min(i, Math.max(0, maxSteps - 1)))) }, [maxSteps])

  const focusSearch = useCallback(() => {
    if (isDesktop) setRailOpen(true)
    else setDrawerOpen(true)
    requestAnimationFrame(() => requestAnimationFrame(() => searchRef.current?.focus()))
  }, [isDesktop])

  // Keyboard: the primary controller.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (inputOpen || cheatOpen || keysOpen || e.metaKey || e.ctrlKey || e.altKey) return
      const t = e.target instanceof HTMLElement ? e.target : document.body
      const inMonaco = Boolean(t.closest('.monaco-editor'))
      const typing = !inMonaco && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)
      if (typing) return
      const onControl = !inMonaco && (t.tagName === 'BUTTON' || t.tagName === 'A' || t.getAttribute('role') === 'tab')

      if (e.key === ' ' && !onControl) { e.preventDefault(); togglePlay(); return }
      if (e.key === 'ArrowRight') { e.preventDefault(); goTo(idx + 1); return }
      if (e.key === 'ArrowLeft') { e.preventDefault(); goTo(idx - 1); return }
      if (e.key === 'Home') { e.preventDefault(); goTo(0); return }
      if (e.key === 'End') { e.preventDefault(); goTo(maxSteps - 1); return }
      if (e.key === '/') { e.preventDefault(); focusSearch(); return }
      if (e.key === '?') { e.preventDefault(); setKeysOpen(true); return }
      const k = e.key.toLowerCase()
      if (k === 'b') { if (isDesktop) setRailOpen(o => !o); else setDrawerOpen(o => !o); return }
      if (TAB_KEYS[k] && mode === 'visualize') { setTab(TAB_KEYS[k]); return }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [inputOpen, cheatOpen, keysOpen, togglePlay, goTo, idx, maxSteps, focusSearch, isDesktop, mode])

  const applyInput = async (input: any) => {
    if (!primary) return
    const trace = await fetchTrace(primary.id, input)
    reqId.current++ // a pending default trace must not overwrite this one
    setTraces(prev => ({ ...prev, [primary.id]: trace }))
    setOffline(false); setPlaying(false); setStepIdx(0); setLoading(false)
  }

  const startResize = (e: React.PointerEvent) => {
    e.preventDefault()
    const x0 = e.clientX, w0 = sideW
    const move = (ev: PointerEvent) => setSideW(Math.max(340, Math.min(Math.min(780, window.innerWidth - 600), w0 + (x0 - ev.clientX))))
    const up = () => { window.removeEventListener('pointermove', move); document.body.style.cursor = '' }
    document.body.style.cursor = 'col-resize'
    window.addEventListener('pointermove', move)
    window.addEventListener('pointerup', up, { once: true })
  }

  const tabs: PanelTab[] = [
    { id: 'code', label: 'Code', key: 'C', content: <CodeView source={sourceFor(codeTrace, lang)} lang={lang} onLang={setLang} activeLine={activeLine} mapped={mapped} theme={theme} /> },
    { id: 'variables', label: 'Variables', key: 'V', content: <VariableTracker step={loading ? null : step} prevStep={prevStep} onOpenInput={primary ? () => setInputOpen(true) : undefined} /> },
    {
      id: 'notes', label: 'Notes', key: 'E',
      content: (
        <>
          <NotesPanel algo={primary} />
          <div className="border-t-[1.5px] border-rule">
            <Suspense fallback={<div className="m-4 h-[300px] animate-pulse rounded-md bg-sheet" />}><ComplexityChart data={complexity?.key === cxKey ? complexity.data : []} algo={primary} loading={complexity?.key !== cxKey} /></Suspense>
          </div>
        </>
      ),
    },
    { id: 'quiz', label: 'Quiz', key: 'Q', content: <QuizPanel algo={primary} /> },
  ]

  const rail = (
    <Sidebar ref={searchRef} catalog={catalog} total={algorithms.length} selectedIds={selected} mode={mode} onSelect={select} />
  )

  const stageBody = (algo: Algorithm | null) => {
    if (!algo) return <EmptyStage mode={mode} />
    const t = traces[algo.id]
    if (loading || !t) return <LoadingStage name={algo.name} />
    return mode === 'visualize'
      ? <TracePlayer steps={t.steps} currentStepIdx={idx} algoId={algo.id} fallbackLine={lineText} />
      : <TracePlayer steps={t.steps} currentStepIdx={idx} algoId={algo.id} showCounts={false} />
  }

  return (
    <div className="flex h-dvh flex-col bg-sheet text-ink">
      <a href="#stage" className="sr-only z-[60] rounded-md bg-ink px-3 py-2 text-surface focus:not-sr-only focus:fixed focus:left-3 focus:top-3">Skip to the visualizer</a>
      <TopBar
        mode={mode} onModeChange={changeMode}
        theme={theme} onToggleTheme={toggleTheme}
        onOpenInput={() => setInputOpen(true)} canEditInput={Boolean(primary) && mode === 'visualize'}
        onOpenCheatSheet={() => setCheatOpen(true)} onOpenShortcuts={() => setKeysOpen(true)}
        onToggleRail={() => setRailOpen(o => !o)} onOpenDrawer={() => setDrawerOpen(true)}
      />

      <div className="flex min-h-0 flex-1">
        {isDesktop && railOpen && <div className="w-[284px] shrink-0 border-r-[1.5px] border-rule">{rail}</div>}

        {!isDesktop && drawerOpen && (
          <div className="fixed inset-0 z-40 flex" role="dialog" aria-modal="true" aria-label="Algorithms" onKeyDown={e => { if (e.key === 'Escape') setDrawerOpen(false) }}>
            <div className="h-full w-[min(320px,86vw)] border-r-2 border-rule-strong shadow-[8px_0_24px_rgba(0,0,0,0.18)]">{rail}</div>
            <button type="button" className="flex-1" style={{ background: 'var(--overlay)' }} onClick={() => setDrawerOpen(false)} aria-label="Close algorithm list" />
          </div>
        )}

        <main className="flex min-h-0 min-w-0 flex-1 flex-col overflow-y-auto lg:flex-row lg:overflow-hidden">
          <div className="flex min-w-0 flex-1 flex-col lg:min-h-0">
            {offline && (
              <div role="status" className="flex shrink-0 flex-wrap items-center gap-x-3 gap-y-1 border-b-[1.5px] border-rule bg-hl px-4 py-2 text-[14px] text-hl-ink">
                <WifiOff size={16} />
                <span className="font-semibold">Can’t reach the tracer.</span>
                <span>Showing starting states and code only.</span>
                <button type="button" className="ml-auto inline-flex items-center gap-1.5 font-bold underline underline-offset-4" onClick={() => setReloadKey(k => k + 1)}>
                  <RefreshCw size={14} /> Try again
                </button>
              </div>
            )}

            {mode === 'visualize' ? (
              <>
                {primary && <AlgoHeader algo={primary} index={indexOf(catalog, primary.id)} />}
                <div id="stage" tabIndex={-1} className="graph-paper relative min-h-[380px] flex-1 outline-none lg:min-h-[260px]" aria-label="Visualizer" aria-busy={loading}>
                  {stageBody(primary)}
                </div>
                <Transport steps={primaryTrace?.steps ?? []} total={maxSteps} index={idx} playing={playing} speed={speed} onIndex={goTo} onPlay={togglePlay} onSpeed={setSpeed} />
              </>
            ) : (
              <>
                <div className="grid min-h-0 flex-1 grid-cols-1 md:grid-cols-2">
                  {[0, 1].map(slot => {
                    const a = selectedAlgos[slot] ?? null
                    return (
                      <div key={slot} className={`flex min-h-[340px] min-w-0 flex-col ${slot === 1 ? 'border-t-[1.5px] border-rule md:border-l-[1.5px] md:border-t-0' : ''}`}>
                        {a ? <AlgoHeader algo={a} index={indexOf(catalog, a.id)} compact tag={slot === 0 ? 'A' : 'B'} /> : <div className="border-b-[1.5px] border-rule bg-sheet px-4 py-3 text-[15px] font-bold text-pencil">{slot === 0 ? 'A' : 'B'} · not chosen</div>}
                        <div id={slot === 0 ? 'stage' : undefined} className="graph-paper relative min-h-[300px] flex-1">
                          {a ? stageBody(a) : <EmptyStage mode="compare" slot={slot} />}
                        </div>
                      </div>
                    )
                  })}
                </div>
                <Transport steps={primaryTrace?.steps ?? []} total={maxSteps} index={idx} playing={playing} speed={speed} onIndex={goTo} onPlay={togglePlay} onSpeed={setSpeed} />
                <CompareMetricsPanel algos={selectedAlgos} traces={traces} index={idx} />
              </>
            )}
          </div>

          {mode === 'visualize' && (
            <>
              <div
                role="separator"
                aria-orientation="vertical"
                aria-label="Resize code panel"
                aria-valuenow={sideW}
                aria-valuemin={340}
                aria-valuemax={780}
                tabIndex={0}
                onPointerDown={startResize}
                onKeyDown={e => {
                  if (e.key === 'ArrowLeft') { e.preventDefault(); e.stopPropagation(); setSideW(w => Math.min(780, w + 24)) }
                  if (e.key === 'ArrowRight') { e.preventDefault(); e.stopPropagation(); setSideW(w => Math.max(340, w - 24)) }
                }}
                className="hidden w-[7px] shrink-0 cursor-col-resize border-l-[1.5px] border-rule bg-sheet transition-colors hover:bg-rule lg:block"
              />
              <div className="flex min-h-[560px] w-full shrink-0 flex-col border-t-2 border-rule-strong lg:h-auto lg:min-h-0 lg:border-t-0" style={isDesktop ? { width: sideW } : undefined}>
                <SidePanel tabs={tabs} active={tab} onChange={setTab} />
              </div>
            </>
          )}
        </main>
      </div>

      <CustomInputModal algorithm={primary} open={inputOpen} onClose={() => setInputOpen(false)} onApply={applyInput} />
      <CheatSheetModal algorithms={algorithms} open={cheatOpen} onClose={() => setCheatOpen(false)} />
      <HelpShortcutsModal open={keysOpen} onClose={() => setKeysOpen(false)} />
    </div>
  )
}

function LoadingStage({ name }: { name: string }) {
  return (
    <div className="absolute inset-0 grid place-items-center" role="status">
      <div className="flex items-center gap-3 rounded-md border-[1.5px] border-rule-strong bg-surface px-4 py-2.5 text-[15px] font-semibold text-ink">
        <span className="size-3 animate-pulse rounded-full bg-red" aria-hidden />
        Tracing {name}…
      </div>
    </div>
  )
}

function EmptyStage({ mode, slot }: { mode: Mode; slot?: number }) {
  return (
    <div className="absolute inset-0 grid place-items-center p-6">
      <div className="max-w-sm rounded-md border-[1.5px] border-rule-strong bg-surface px-5 py-4 text-center">
        <p className="text-[16px] font-bold text-ink">
          {mode === 'compare' ? (slot === 1 ? 'Pick a second algorithm' : 'Pick the first algorithm') : 'Pick an algorithm'}
        </p>
        <p className="mt-1 text-[14px] text-ink-2">
          {mode === 'compare'
            ? 'Both run on the same timeline, so you can watch which one does less work.'
            : 'Choose one from the list, then press Space to play or → to step.'}
        </p>
      </div>
    </div>
  )
}
