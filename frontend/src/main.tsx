import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { MotionConfig } from 'framer-motion'
import './index.css'
import App from './App.tsx'

// Monaco cancels its pending work (hover, word highlights) with a "Canceled" rejection when an editor
// unmounts mid-load, e.g. switching algorithms quickly. It is harmless; only that error is silenced.
window.addEventListener('unhandledrejection', e => {
  const r = e.reason as { name?: string; message?: string; type?: string } | undefined
  if (r && (r.name === 'Canceled' || r.message === 'Canceled' || r.type === 'cancelation')) e.preventDefault()
})

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <MotionConfig reducedMotion="user">
      <App />
    </MotionConfig>
  </StrictMode>,
)
