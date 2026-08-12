export const API_BASE_URL = import.meta.env.VITE_BACKEND_URL 
  ? import.meta.env.VITE_BACKEND_URL.replace(/\/$/, '') 
  : (import.meta.env.DEV ? 'http://localhost:8000' : '')

