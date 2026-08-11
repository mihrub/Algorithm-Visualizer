import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import ReactMarkdown from 'react-markdown'
import { API_BASE_URL } from '../config'
import { Bot, Send, X, BookOpen, MessageSquare, Settings, Key, CheckCircle, AlertTriangle, Eye, EyeOff, ExternalLink, RefreshCw, Sparkles, Lightbulb } from 'lucide-react'

interface AITutorPanelProps {
  isOpen: boolean
  onClose: () => void
  algorithmId: string
  algorithmName: string
}

const getOfflineFallbackNotes = (algoId: string, algoName: string) => {
  const formattedName = algoName || algoId.toUpperCase().replace(/-/g, ' ')
  return `# Key Ideas & Notes for ${formattedName}

### 💡 Core Intuition & Concept
${formattedName} is a fundamental algorithm designed to solve subproblem optimization and traversal efficiently.

### ⚡ Key Execution Steps
1. **Initialize State**: Set up pointers, 1D array boxes, 2D DP matrices, or node network structures.
2. **Step-by-Step Traversal**: Evaluate conditions at each iteration, performing comparison and swap/mutation operations.
3. **Completion**: Terminate when boundary criteria are reached and return optimal results.

> ℹ️ *Note: To generate dynamic AI notes and interactive Q&A tutoring powered by Gemini 3.0 Flash, configure your free Gemini API key in Settings.*`
}

const getText = (node: any): string => {
  if (!node) return ''
  if (typeof node === 'string') return node
  if (typeof node === 'number') return String(node)
  if (Array.isArray(node)) return node.map(getText).join('')
  if (node && typeof node === 'object' && node.props && node.props.children) {
    return getText(node.props.children)
  }
  return String(node)
}

const formatMathText = (raw: string): string => {
  if (!raw) return ''
  return raw
    .replace(/\$(.*?)\$/g, (_, math) => {
      return math
        .replace(/\\times/g, '×')
        .replace(/\\cdot/g, '·')
        .replace(/\\min/g, 'min')
        .replace(/\\max/g, 'max')
        .replace(/\\log/g, 'log')
        .replace(/\\infty/g, '∞')
        .replace(/\\le/g, '≤')
        .replace(/\\ge/g, '≥')
        .replace(/\\neq/g, '≠')
        .replace(/\\/g, '')
    })
    .replace(/\\times/g, '×')
    .replace(/\\min/g, 'min')
    .replace(/\\max/g, 'max')
}

export default function AITutorPanel({ algorithmId, algorithmName, isOpen, onClose }: AITutorPanelProps) {
  const [activeTab, setActiveTab] = useState<'notes' | 'chat'>('notes')
  const [notes, setNotes] = useState<string>('')
  const [isLoadingNotes, setIsLoadingNotes] = useState<boolean>(false)
  const [notesError, setNotesError] = useState<string | null>(null)
  const [messages, setMessages] = useState<{role: 'user'|'tutor', content: string}[]>([])
  const [input, setInput] = useState('')
  const [isTyping, setIsTyping] = useState(false)

  // API Key management state
  const [apiKey, setApiKey] = useState<string>(() => localStorage.getItem('gemini_api_key') || '')
  const [tempKeyInput, setTempKeyInput] = useState<string>('')
  const [showSettings, setShowSettings] = useState(false)
  const [showKeyMask, setShowKeyMask] = useState(false)
  const [isVerifying, setIsVerifying] = useState(false)
  const [verifyResult, setVerifyResult] = useState<{ success?: boolean; message?: string } | null>(null)
  const [serverHasKey, setServerHasKey] = useState<boolean | null>(null)

  // Check server API key status on mount / open
  useEffect(() => {
    if (isOpen) {
      fetch(`${API_BASE_URL}/api/tutor/status`)
        .then(res => res.json())
        .then(data => setServerHasKey(Boolean(data.has_env_key)))
        .catch(() => setServerHasKey(false))
    }
  }, [isOpen])

  // Sync temp key input when settings modal opens
  useEffect(() => {
    if (showSettings) {
      setTempKeyInput(apiKey)
      setVerifyResult(null)
    }
  }, [showSettings, apiKey])

  // Fetch notes when open / activeTab / algorithmId / apiKey changes
  const loadNotes = () => {
    if (isOpen && activeTab === 'notes') {
      setIsLoadingNotes(true)
      setNotesError(null)
      const headers: Record<string, string> = {}
      if (apiKey.trim()) {
        headers['X-Gemini-API-Key'] = apiKey.trim()
      }

      fetch(`${API_BASE_URL}/api/tutor/notes/${algorithmId}`, { headers })
        .then(res => {
          if (!res.ok) throw new Error(`HTTP ${res.status}`)
          return res.json()
        })
        .then(data => {
          if (data.notes) {
            setNotes(data.notes)
            setNotesError(null)
          } else {
            setNotes(getOfflineFallbackNotes(algorithmId, algorithmName))
            setNotesError(null)
          }
        })
        .catch(() => {
          setNotes(getOfflineFallbackNotes(algorithmId, algorithmName))
          setNotesError(null)
        })
        .finally(() => setIsLoadingNotes(false))
    }
  }

  useEffect(() => {
    loadNotes()
  }, [isOpen, algorithmId, activeTab, apiKey])

  const handleTestAndSaveKey = async (keyToSave: string) => {
    const trimmed = keyToSave.trim()
    if (!trimmed) {
      localStorage.removeItem('gemini_api_key')
      setApiKey('')
      setVerifyResult({ success: true, message: 'Key cleared.' })
      return
    }

    setIsVerifying(true)
    setVerifyResult(null)

    try {
      const res = await fetch(`${API_BASE_URL}/api/tutor/verify`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ api_key: trimmed })
      })
      const data = await res.json()
      if (data.valid) {
        localStorage.setItem('gemini_api_key', trimmed)
        setApiKey(trimmed)
        setVerifyResult({ success: true, message: 'Key verified & saved successfully!' })
      } else {
        setVerifyResult({ success: false, message: data.message || 'Verification failed.' })
      }
    } catch {
      setVerifyResult({ success: false, message: 'Failed to connect to backend server for verification.' })
    } finally {
      setIsVerifying(false)
    }
  }

  const handleClearKey = () => {
    localStorage.removeItem('gemini_api_key')
    setApiKey('')
    setTempKeyInput('')
    setVerifyResult({ success: true, message: 'Custom API Key removed.' })
  }

  const handleSend = async () => {
    if (!input.trim()) return
    const userMsg = input
    setInput('')
    setMessages(prev => [...prev, { role: 'user', content: userMsg }])
    setIsTyping(true)

    const headers: Record<string, string> = { 'Content-Type': 'application/json' }
    if (apiKey.trim()) {
      headers['X-Gemini-API-Key'] = apiKey.trim()
    }
    
    try {
      const res = await fetch(`${API_BASE_URL}/api/tutor/chat`, {
        method: 'POST',
        headers,
        body: JSON.stringify({ 
          algorithm_id: algorithmId, 
          message: userMsg,
          api_key: apiKey.trim() || undefined
        })
      })
      const data = await res.json()
      setMessages(prev => [...prev, { role: 'tutor', content: data.response || data.error || 'No response received.' }])
    } catch {
      setMessages(prev => [...prev, { role: 'tutor', content: 'Could not reach AI Tutor backend. Please configure your free Gemini API Key in Settings ⚙️ to enable live AI responses.' }])
    } finally {
      setIsTyping(false)
    }
  }

  const isConfigured = Boolean(apiKey.trim() || serverHasKey)

  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ x: '100%', opacity: 0 }}
          animate={{ x: 0, opacity: 1 }}
          exit={{ x: '100%', opacity: 0 }}
          transition={{ type: 'spring', damping: 25, stiffness: 200 }}
          className="fixed top-0 right-0 w-full md:w-[420px] h-screen bg-black/75 backdrop-blur-2xl border-l border-white/10 z-50 flex flex-col shadow-2xl overflow-y-auto"
        >
          {/* Header */}
          <div className="flex items-center justify-between p-5 border-b border-white/10 shrink-0">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-full bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center shadow-lg shadow-indigo-500/20">
                <Bot className="text-white" size={20} />
              </div>
              <div>
                <h2 className="text-white font-bold text-lg tracking-tight leading-none font-display">AI Tutor</h2>
                <div className="flex items-center gap-1.5 mt-1">
                  <span className={`w-2 h-2 rounded-full ${apiKey.trim() ? 'bg-emerald-400 animate-pulse' : serverHasKey ? 'bg-amber animate-pulse' : 'bg-rose-500'}`} />
                  <span className="text-[11px] text-white/50 font-mono">
                    {apiKey.trim() ? 'Custom Key' : serverHasKey ? 'Server Key' : 'No Key Set'}
                  </span>
                </div>
              </div>
            </div>
            
            <div className="flex items-center gap-2">
              <button 
                onClick={() => setShowSettings(!showSettings)}
                className={`p-2 rounded-xl transition-colors ${showSettings ? 'bg-amber text-graphite font-bold' : 'text-white/60 hover:text-white hover:bg-white/10'}`}
                title="API Key Settings"
              >
                <Settings size={18} />
              </button>
              <button onClick={onClose} className="p-2 text-white/50 hover:text-white hover:bg-white/10 rounded-xl transition-colors">
                <X size={20} />
              </button>
            </div>
          </div>

          {/* Settings Drawer / View */}
          <AnimatePresence>
            {showSettings && (
              <motion.div
                initial={{ opacity: 0, height: 0 }}
                animate={{ opacity: 1, height: 'auto' }}
                exit={{ opacity: 0, height: 0 }}
                className="bg-white/5 border-b border-white/10 p-5 space-y-4 shrink-0 overflow-hidden"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2 text-white font-semibold text-sm font-display">
                    <Key size={16} className="text-amber" />
                    <span>Gemini API Key Settings</span>
                  </div>
                  <a
                    href="https://aistudio.google.com/app/apikey"
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-xs text-indigo-400 hover:text-indigo-300 flex items-center gap-1 hover:underline transition-colors"
                  >
                    <span>Get Key</span>
                    <ExternalLink size={12} />
                  </a>
                </div>

                <div className="space-y-2">
                  <label className="text-xs text-white/60 font-mono block">Enter Gemini API Key</label>
                  <div className="relative flex items-center">
                    <input
                      type={showKeyMask ? 'text' : 'password'}
                      value={tempKeyInput}
                      onChange={e => setTempKeyInput(e.target.value)}
                      placeholder="AIzaSy..."
                      className="w-full bg-black/50 border border-white/15 rounded-xl px-3 py-2 pr-10 text-xs text-white font-mono placeholder:text-white/30 focus:outline-none focus:border-amber transition-colors"
                    />
                    <button
                      type="button"
                      onClick={() => setShowKeyMask(!showKeyMask)}
                      className="absolute right-2.5 text-white/40 hover:text-white/80 transition-colors"
                    >
                      {showKeyMask ? <EyeOff size={15} /> : <Eye size={15} />}
                    </button>
                  </div>
                </div>

                {verifyResult && (
                  <div className={`p-2.5 rounded-xl text-xs flex items-start gap-2 ${verifyResult.success ? 'bg-emerald-500/10 text-emerald-300 border border-emerald-500/20' : 'bg-rose-500/10 text-rose-300 border border-rose-500/20'}`}>
                    {verifyResult.success ? <CheckCircle size={15} className="shrink-0 mt-0.5" /> : <AlertTriangle size={15} className="shrink-0 mt-0.5" />}
                    <span className="leading-snug">{verifyResult.message}</span>
                  </div>
                )}

                <div className="flex gap-2 pt-1">
                  <button
                    onClick={() => handleTestAndSaveKey(tempKeyInput)}
                    disabled={isVerifying}
                    className="flex-1 bg-amber text-graphite hover:bg-amber/90 disabled:opacity-50 text-xs font-bold py-2 px-3 rounded-xl transition-all flex items-center justify-center gap-1.5 shadow cursor-pointer"
                  >
                    {isVerifying ? (
                      <>
                        <RefreshCw size={14} className="animate-spin" />
                        <span>Verifying...</span>
                      </>
                    ) : (
                      <>
                        <CheckCircle size={14} />
                        <span>Save & Connect</span>
                      </>
                    )}
                  </button>
                  {apiKey && (
                    <button
                      onClick={handleClearKey}
                      className="bg-white/10 hover:bg-rose-500/20 hover:text-rose-300 text-white/70 text-xs font-medium py-2 px-3 rounded-xl transition-colors cursor-pointer"
                    >
                      Clear
                    </button>
                  )}
                </div>
              </motion.div>
            )}
          </AnimatePresence>

          {/* Navigation Tabs */}
          <div className="flex p-4 gap-2 shrink-0">
            <button 
              onClick={() => setActiveTab('notes')}
              className={`flex-1 flex items-center justify-center gap-2 py-2 rounded-xl text-sm font-medium transition-all cursor-pointer ${activeTab === 'notes' ? 'bg-white/10 text-white shadow font-semibold' : 'text-white/40 hover:text-white/70 hover:bg-white/5'}`}
            >
              <BookOpen size={16} /> Key Ideas
            </button>
            <button 
              onClick={() => setActiveTab('chat')}
              className={`flex-1 flex items-center justify-center gap-2 py-2 rounded-xl text-sm font-medium transition-all cursor-pointer ${activeTab === 'chat' ? 'bg-white/10 text-white shadow font-semibold' : 'text-white/40 hover:text-white/70 hover:bg-white/5'}`}
            >
              <MessageSquare size={16} /> Ask Question
            </button>
          </div>

          {/* Main Content Area */}
          <div className="flex-1 min-h-[300px] overflow-y-auto p-6 scrollbar-hide">
            {!isConfigured && !showSettings && (
              <div className="bg-amber/10 border border-amber/20 rounded-2xl p-5 text-center space-y-3 mb-4">
                <Key className="text-amber mx-auto" size={32} />
                <h3 className="text-white font-bold text-sm font-display">Gemini API Key Recommended</h3>
                <p className="text-xs text-white/70 leading-relaxed">
                  To get real-time AI explanations and answers, provide your free Gemini API Key.
                </p>
                <button
                  onClick={() => setShowSettings(true)}
                  className="bg-amber text-graphite hover:bg-amber/90 font-bold text-xs py-2 px-4 rounded-xl transition-all shadow inline-flex items-center gap-1.5 cursor-pointer"
                >
                  <Settings size={14} />
                  <span>Configure API Key Now</span>
                </button>
              </div>
            )}

            {activeTab === 'notes' ? (
              <div className="space-y-2">
                {isLoadingNotes ? (
                  <div className="flex flex-col items-center justify-center py-16 space-y-4 text-center">
                    <RefreshCw size={28} className="animate-spin text-amber" />
                    <p className="text-xs text-white/60 font-mono">Generating AI Key Ideas...</p>
                  </div>
                ) : notesError ? (
                  <div className="bg-rose-500/10 border border-rose-500/20 rounded-2xl p-6 text-center space-y-3 my-4">
                    <div className="w-12 h-12 rounded-full bg-rose-500/20 text-rose-400 flex items-center justify-center mx-auto">
                      <AlertTriangle size={24} />
                    </div>
                    <h3 className="text-white font-bold text-sm font-display">Connection Error</h3>
                    <p className="text-xs text-white/70 leading-relaxed max-w-xs mx-auto">
                      Could not connect to AI Tutor backend ({API_BASE_URL}). Please ensure the backend server is running.
                    </p>
                    <button
                      onClick={loadNotes}
                      className="bg-white/10 hover:bg-white/20 text-white font-semibold text-xs py-2 px-4 rounded-xl transition-all inline-flex items-center gap-2 border border-white/10 mt-2 cursor-pointer"
                    >
                      <RefreshCw size={14} className={isLoadingNotes ? 'animate-spin' : ''} />
                      <span>Retry Connection</span>
                    </button>
                  </div>
                ) : (
                  <ReactMarkdown
                    components={{
                      h1: ({ children }) => (
                        <div className="bg-gradient-to-r from-amber-500/15 via-amber-500/5 to-transparent p-4 rounded-2xl border border-amber-500/25 mb-5 shadow-lg backdrop-blur-md">
                          <h1 className="text-base sm:text-lg font-bold font-display text-transparent bg-clip-text bg-gradient-to-r from-amber-300 via-amber-400 to-amber-500 tracking-tight flex items-center gap-2.5">
                            <Sparkles size={18} className="text-amber-400 shrink-0" />
                            <span>{children}</span>
                          </h1>
                        </div>
                      ),
                      h2: ({ children }) => (
                        <div className="flex items-center gap-2.5 mt-6 mb-3 border-b border-amber-500/20 pb-2">
                          <div className="w-6 h-6 rounded-lg bg-amber-500/20 border border-amber-500/30 flex items-center justify-center shrink-0">
                            <Sparkles size={12} className="text-amber-400" />
                          </div>
                          <h2 className="text-sm font-bold font-display text-amber-300 tracking-wide">
                            {children}
                          </h2>
                        </div>
                      ),
                      h3: ({ children }) => (
                        <div className="flex items-center gap-2 mt-5 mb-2.5">
                          <span className="w-1.5 h-4 rounded-full bg-gradient-to-b from-amber-400 to-amber-600 shrink-0" />
                          <h3 className="text-xs font-bold font-mono text-amber-400 uppercase tracking-wider">
                            {children}
                          </h3>
                        </div>
                      ),
                      p: ({ children }) => (
                        <p className="text-[13px] text-chalk/90 leading-relaxed mb-3.5 font-body font-normal">
                          {children}
                        </p>
                      ),
                      blockquote: ({ children }) => (
                        <div className="bg-gradient-to-r from-amber-500/15 via-amber-500/5 to-transparent border-l-4 border-amber p-4 rounded-r-2xl my-4 text-[13px] text-amber-100 leading-relaxed shadow-md backdrop-blur-sm flex items-start gap-3">
                          <Lightbulb size={18} className="text-amber shrink-0 mt-0.5" />
                          <div className="flex-1 font-body">{children}</div>
                        </div>
                      ),
                      ul: ({ children }) => (
                        <ul className="space-y-2 my-3 pl-0">
                          {children}
                        </ul>
                      ),
                      ol: ({ children }) => (
                        <ol className="space-y-2 my-3 pl-0">
                          {children}
                        </ol>
                      ),
                      li: ({ children }) => (
                        <li className="flex items-start gap-2.5 text-[13px] text-chalk/90 leading-relaxed bg-white/[0.03] hover:bg-white/[0.06] p-2.5 rounded-xl border border-white/5 transition-all shadow-2xs group">
                          <span className="w-2 h-2 rounded-full bg-amber-400 group-hover:scale-125 transition-transform shrink-0 mt-1.5 shadow-2xs shadow-amber-400/50" />
                          <div className="flex-1">{children}</div>
                        </li>
                      ),
                      strong: ({ children }) => (
                        <strong className="font-bold text-amber font-sans">
                          {children}
                        </strong>
                      ),
                      table: ({ children }) => (
                        <div className="overflow-x-auto my-4 rounded-2xl border border-white/10 bg-slate-950/80 shadow-xl backdrop-blur-md">
                          <table className="w-full text-xs text-left border-collapse">{children}</table>
                        </div>
                      ),
                      th: ({ children }) => (
                        <th className="bg-white/10 px-3.5 py-2.5 text-amber font-mono text-[11px] uppercase tracking-wider border-b border-white/10 font-bold">
                          {children}
                        </th>
                      ),
                      td: ({ children }) => {
                        const text = getText(children)
                        let badgeStyle = ''
                        if (text.includes('O(1)') || text.includes('O(log')) {
                          badgeStyle = 'text-teal bg-teal-dim border border-teal/30 px-2 py-0.5 rounded-md font-bold inline-block'
                        } else if (text.includes('O(N)') || text.includes('O(n)') || text.includes('O(m')) {
                          badgeStyle = 'text-amber bg-amber-dim border border-amber/30 px-2 py-0.5 rounded-md font-bold inline-block'
                        } else if (text.includes('O(N²)') || text.includes('O(n²)') || text.includes('O(2^n)')) {
                          badgeStyle = 'text-coral bg-coral-dim border border-coral/30 px-2 py-0.5 rounded-md font-bold inline-block'
                        }
                        return (
                          <td className="px-3.5 py-2.5 border-b border-white/5 font-mono text-chalk/90 text-[12px]">
                            {badgeStyle ? <span className={badgeStyle}>{children}</span> : children}
                          </td>
                        )
                      },
                      hr: () => <hr className="my-5 border-none h-[1px] bg-gradient-to-r from-transparent via-amber-500/30 to-transparent" />,
                      code: ({ className, children, ...props }: any) => {
                        const match = /language-(\w+)/.exec(className || '')
                        const isInline = !match && !String(children).includes('\n')
                        if (isInline) {
                          return (
                            <code className="bg-amber/15 text-amber font-mono text-[11px] px-1.5 py-0.5 rounded-md border border-amber/25 font-semibold inline-block my-0.5" {...props}>
                              {children}
                            </code>
                          )
                        }
                        return (
                          <div className="my-3.5 rounded-2xl overflow-hidden border border-white/10 bg-slate-950 shadow-2xl font-mono text-[11px]">
                            <div className="flex items-center justify-between px-3.5 py-1.5 bg-white/5 border-b border-white/10 text-[10px] text-chalk-muted">
                              <div className="flex items-center gap-1.5">
                                <span className="w-2.5 h-2.5 rounded-full bg-rose-500/80" />
                                <span className="w-2.5 h-2.5 rounded-full bg-amber-500/80" />
                                <span className="w-2.5 h-2.5 rounded-full bg-emerald-500/80" />
                              </div>
                              <span className="uppercase tracking-wider font-semibold">{match ? match[1] : 'code snippet'}</span>
                            </div>
                            <div className="p-3.5 overflow-x-auto text-amber-200/90 leading-relaxed">
                              <code className={className} {...props}>{children}</code>
                            </div>
                          </div>
                        )
                      }
                    }}
                  >
                    {formatMathText(notes)}
                  </ReactMarkdown>
                )}
              </div>
            ) : (
              <div className="flex flex-col gap-4">
                {messages.length === 0 && (
                  <div className="text-center text-white/40 mt-10 text-sm font-body">
                    Ask me anything about how this algorithm works!
                  </div>
                )}
                {messages.map((m, i) => (
                  <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-[85%] rounded-2xl p-4 text-sm ${m.role === 'user' ? 'bg-blue-600/80 text-white' : 'bg-white/10 text-white/90'}`}>
                      <ReactMarkdown
                        components={{
                          p: ({ children }) => <p className="text-xs leading-relaxed mb-1 font-body">{children}</p>,
                          strong: ({ children }) => <strong className="font-bold text-white font-sans">{children}</strong>,
                          code: ({ className, children, ...props }: any) => {
                            const isInline = !className && !String(children).includes('\n')
                            if (isInline) {
                              return (
                                <code className="bg-white/15 px-1.5 py-0.5 rounded font-mono text-[11px]" {...props}>
                                  {children}
                                </code>
                              )
                            }
                            return (
                              <pre className="bg-black/50 p-3 rounded-xl font-mono text-[11px] overflow-x-auto my-2 border border-white/10 text-amber-200">
                                <code className={className} {...props}>{children}</code>
                              </pre>
                            )
                          }
                        }}
                      >
                        {formatMathText(m.content)}
                      </ReactMarkdown>
                    </div>
                  </div>
                ))}
                {isTyping && (
                  <div className="flex justify-start">
                    <div className="bg-white/10 text-white/50 rounded-2xl p-4 text-sm animate-pulse flex items-center gap-2">
                      <RefreshCw size={14} className="animate-spin text-amber" />
                      <span>AI Tutor is thinking...</span>
                    </div>
                  </div>
                )}
              </div>
            )}

          </div>

          {/* Chat Input */}
          {activeTab === 'chat' && (
            <div className="p-4 border-t border-white/10 shrink-0">
              <div className="flex items-center gap-2 bg-white/5 border border-white/10 rounded-2xl p-2 focus-within:border-white/30 transition-colors">
                <input 
                  type="text" 
                  value={input}
                  onChange={e => setInput(e.target.value)}
                  onKeyDown={e => e.key === 'Enter' && handleSend()}
                  placeholder="Ask a question..."
                  className="flex-1 bg-transparent text-white text-sm outline-none px-2 font-body"
                />
                <button 
                  onClick={handleSend}
                  className="w-10 h-10 rounded-xl bg-amber text-graphite hover:opacity-90 flex items-center justify-center transition-opacity shadow cursor-pointer"
                >
                  <Send size={16} />
                </button>
              </div>
            </div>
          )}
        </motion.div>
      )}
    </AnimatePresence>
  )
}

