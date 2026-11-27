import { useEffect, useRef, useState } from 'react'
import Editor, { type OnMount } from '@monaco-editor/react'
import { Copy, Check } from 'lucide-react'
import type { Lang } from '../lib/algo'

interface Props {
  source: string
  lang: Lang
  onLang: (l: Lang) => void
  activeLine?: number
  mapped: boolean
  theme: 'light' | 'dark'
}

const LANGS: { id: Lang; label: string }[] = [
  { id: 'cpp', label: 'C++' },
  { id: 'python', label: 'Python' },
  { id: 'pseudocode', label: 'Pseudocode' },
]

// Monaco cannot read CSS variables, so the two editor themes carry hex values
// that match the paper and ink tokens in index.css.
function defineThemes(monaco: any) {
  monaco.editor.defineTheme('booklet-light', {
    base: 'vs', inherit: true,
    rules: [
      { token: 'keyword', foreground: '2350c8', fontStyle: 'bold' },
      { token: 'type', foreground: 'a3246f' },
      { token: 'string', foreground: '157647' },
      { token: 'number', foreground: 'a84d0c' },
      { token: 'comment', foreground: '6b746d', fontStyle: 'italic' },
      { token: 'delimiter', foreground: '3b4572' },
    ],
    colors: {
      'editor.background': '#ffffff', 'editor.foreground': '#18214d',
      'editorLineNumber.foreground': '#8a948c', 'editorLineNumber.activeForeground': '#18214d',
      'editor.selectionBackground': '#f6e05a88', 'editor.inactiveSelectionBackground': '#f6e05a55',
      'editorCursor.foreground': '#18214d', 'editorIndentGuide.background1': '#e6ece2',
      'scrollbarSlider.background': '#9aa49c55', 'scrollbarSlider.hoverBackground': '#5c665f77',
    },
  })
  monaco.editor.defineTheme('booklet-dark', {
    base: 'vs-dark', inherit: true,
    rules: [
      { token: 'keyword', foreground: '93abff', fontStyle: 'bold' },
      { token: 'type', foreground: 'f58ac7' },
      { token: 'string', foreground: '63d698' },
      { token: 'number', foreground: 'ffb070' },
      { token: 'comment', foreground: '8f99bf', fontStyle: 'italic' },
      { token: 'delimiter', foreground: 'bcc4e2' },
    ],
    colors: {
      'editor.background': '#182148', 'editor.foreground': '#e9edf9',
      'editorLineNumber.foreground': '#5a6596', 'editorLineNumber.activeForeground': '#e9edf9',
      'editor.selectionBackground': '#6b5f1caa', 'editor.inactiveSelectionBackground': '#6b5f1c77',
      'editorCursor.foreground': '#e9edf9', 'editorIndentGuide.background1': '#222c5c',
      'scrollbarSlider.background': '#5a659655', 'scrollbarSlider.hoverBackground': '#8f99bf77',
    },
  })
}

export default function CodeView({ source, lang, onLang, activeLine, mapped, theme }: Props) {
  const editorRef = useRef<any>(null)
  const monacoRef = useRef<any>(null)
  const decoRef = useRef<any>(null)
  const [ready, setReady] = useState(false)
  const [copied, setCopied] = useState(false)

  const onMount: OnMount = (editor, monaco) => {
    editorRef.current = editor
    monacoRef.current = monaco
    decoRef.current = editor.createDecorationsCollection([])
    setReady(true)
  }

  useEffect(() => {
    if (ready) monacoRef.current?.editor.setTheme(theme === 'dark' ? 'booklet-dark' : 'booklet-light')
  }, [theme, ready])

  // Underline the live line in red pen and keep it in view.
  useEffect(() => {
    const ed = editorRef.current, monaco = monacoRef.current
    if (!ready || !ed || !monaco || !decoRef.current) return
    const model = ed.getModel()
    if (!model || !activeLine) { decoRef.current.clear(); return }
    const line = Math.max(1, Math.min(activeLine, model.getLineCount()))
    const first = Math.max(1, model.getLineFirstNonWhitespaceColumn(line))
    const end = model.getLineMaxColumn(line)
    decoRef.current.set([
      { range: new monaco.Range(line, 1, line, 1), options: { isWholeLine: true, className: 'live-line', lineNumberClassName: 'live-line-number' } },
      { range: new monaco.Range(line, first, line, end), options: { inlineClassName: 'live-line-text' } },
    ])
    ed.revealLineInCenterIfOutsideViewport(line, 0)
  }, [activeLine, source, ready])

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(source)
      setCopied(true)
      setTimeout(() => setCopied(false), 1600)
    } catch { /* clipboard blocked: nothing to undo */ }
  }

  return (
    <div className="flex h-full min-h-[320px] flex-col">
      <div className="flex shrink-0 items-center gap-2 px-4 py-2.5">
        <div className="seg" role="group" aria-label="Language">
          {LANGS.map(l => (
            <button key={l.id} type="button" aria-pressed={lang === l.id} onClick={() => onLang(l.id)} className="!h-[28px] !px-2.5 !text-[13px]">{l.label}</button>
          ))}
        </div>
        <span className="ml-auto font-mono text-[13px] font-bold text-red">{activeLine ? `line ${activeLine}` : ''}</span>
        <button type="button" onClick={copy} className="btn btn-ghost btn-icon !h-8 !w-8" aria-label="Copy code" title="Copy code">
          {copied ? <Check size={15} className="text-ok" /> : <Copy size={15} />}
        </button>
      </div>
      {!mapped && (
        <p className="mx-4 mb-2 rounded-md border-[1.5px] border-dashed border-pencil-soft px-3 py-2 text-[13px] text-ink-2">
          This {lang === 'pseudocode' ? 'pseudocode' : 'C++'} isn’t line-mapped to the trace yet, so no line is marked. Python always follows the trace.
        </p>
      )}
      <div className="min-h-0 flex-1 border-t-[1.5px] border-rule">
        <Editor
          height="100%"
          language={lang === 'cpp' ? 'cpp' : 'python'}
          value={source}
          theme={theme === 'dark' ? 'booklet-dark' : 'booklet-light'}
          beforeMount={defineThemes}
          onMount={onMount}
          loading={<div className="p-4 text-[14px] text-pencil">Loading editor…</div>}
          options={{
            readOnly: true,
            domReadOnly: true,
            minimap: { enabled: false },
            fontSize: 14,
            lineHeight: 24,
            fontFamily: "'Atkinson Hyperlegible Mono', ui-monospace, monospace",
            lineNumbersMinChars: 3,
            padding: { top: 12, bottom: 12 },
            scrollBeyondLastLine: false,
            renderLineHighlight: 'none',
            overviewRulerLanes: 0,
            hideCursorInOverviewRuler: true,
            guides: { indentation: true },
            folding: false,
            stickyScroll: { enabled: false },
            contextmenu: false,
            scrollbar: { verticalScrollbarSize: 10, horizontalScrollbarSize: 10 },
          }}
        />
      </div>
    </div>
  )
}
