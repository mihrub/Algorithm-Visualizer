// Dev default is 127.0.0.1, not localhost: on Windows "localhost" tries IPv6 first and
// uvicorn listens on IPv4 only, so every request would wait for the fallback.
export const API_BASE_URL = import.meta.env.VITE_BACKEND_URL 
  ? import.meta.env.VITE_BACKEND_URL.replace(/\/$/, '') 
  : (import.meta.env.DEV ? 'http://127.0.0.1:8000' : '')

