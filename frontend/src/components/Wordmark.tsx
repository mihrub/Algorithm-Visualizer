import { ringPath } from '../player/viz/shared'

/** AlgoBench's mark: one graph-paper square, ringed by the examiner's pen. */
export default function Wordmark({ size = 'md', compactOnMobile = false }: { size?: 'md' | 'lg'; compactOnMobile?: boolean }) {
  const s = size === 'lg' ? 34 : 26
  return (
    <span className="inline-flex items-center gap-2">
      <svg width={s} height={s} viewBox="0 0 26 26" aria-hidden>
        <rect x="6.5" y="6.5" width="13" height="13" fill="var(--surface)" stroke="var(--ink)" strokeWidth="2" />
        <path d={ringPath(13, 13, 11.2, 10.4)} fill="none" stroke="var(--red)" strokeWidth="2" strokeLinecap="round" />
      </svg>
      <span className={`font-extrabold tracking-[-0.01em] text-ink ${size === 'lg' ? 'text-[24px]' : 'text-[18px]'} ${compactOnMobile ? 'hidden sm:inline' : ''}`}>AlgoBench</span>
    </span>
  )
}
