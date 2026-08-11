/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  safelist: [
    'bg-blue-500/30',
    'border-l-4',
    'border-blue-500'
  ],
  theme: {
    extend: {
      colors: {
        graphite: '#10141A',
        panel: '#1B212B',
        chalk: {
          DEFAULT: '#E9EDF1',
          muted: 'rgba(233, 237, 241, 0.6)',
        },
        amber: {
          DEFAULT: '#E8A23D',
          dim: 'rgba(232, 162, 61, 0.12)',
        },
        coral: {
          DEFAULT: '#E2604F',
          dim: 'rgba(226, 96, 79, 0.12)',
        },
        teal: {
          DEFAULT: '#4FB286',
          dim: 'rgba(79, 178, 134, 0.12)',
        },
      },
      fontFamily: {
        display: ['Space Grotesk', 'sans-serif'],
        body: ['IBM Plex Sans', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
    },
  },
  plugins: [],
}
