import { useEffect, useState } from 'react'
import { Check, X, ArrowRight } from 'lucide-react'
import type { Algorithm } from '../lib/algo'
import { complexityOf, stripStepNumber, CATEGORY_ORDER } from '../lib/algo'

interface Question { prompt: string; options: string[]; correct: number }

const POOL = ['O(1)', 'O(log N)', 'O(N)', 'O(N log N)', 'O(N²)', 'O(N³)', 'O(2^N)', 'O(N!)', 'O(V + E)', 'O(E log V)']
const key = (s: string) => s.toLowerCase().replace(/\s+/g, '').replace(/\^2/g, '²').replace(/\^3/g, '³')

function shuffle<T>(a: T[]): T[] {
  const out = [...a]
  for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [out[i], out[j]] = [out[j], out[i]] }
  return out
}

function distractors(target: string, pool: string[], n = 3): string[] {
  const seen = new Set([key(target)])
  const out: string[] = []
  for (const p of shuffle(pool)) {
    if (seen.has(key(p))) continue
    seen.add(key(p)); out.push(p)
    if (out.length === n) break
  }
  return out
}

function makeQuestion(algo: Algorithm, avoid?: string): Question {
  const c = complexityOf(algo)
  const steps = (algo.algorithm_desc || []).map(stripStepNumber)
  const gens: (() => { prompt: string; answer: string; wrong: string[] })[] = []
  if (c.worst !== '—') gens.push(() => ({ prompt: `What is the worst-case time complexity of ${algo.name}?`, answer: c.worst, wrong: distractors(c.worst, POOL) }))
  if (c.best !== '—' && key(c.best) !== key(c.worst)) gens.push(() => ({ prompt: `What is the best-case time complexity of ${algo.name}?`, answer: c.best, wrong: distractors(c.best, POOL) }))
  if (c.avg !== '—') gens.push(() => ({ prompt: `What is the average-case time complexity of ${algo.name}?`, answer: c.avg, wrong: distractors(c.avg, POOL) }))
  if (c.space !== '—') gens.push(() => ({ prompt: `How much extra space does ${algo.name} use?`, answer: c.space, wrong: distractors(c.space, POOL) }))
  gens.push(() => ({ prompt: `Which family of algorithms does ${algo.name} belong to?`, answer: algo.category, wrong: distractors(algo.category, CATEGORY_ORDER) }))
  if (steps.length > 2) {
    gens.push(() => {
      const i = Math.floor(Math.random() * (steps.length - 1))
      return {
        prompt: `In ${algo.name}, what comes right after: “${steps[i]}”`,
        answer: steps[i + 1],
        wrong: shuffle(steps.filter((_, j) => j !== i + 1 && j !== i)).slice(0, 3),
      }
    })
  }
  let g = gens[Math.floor(Math.random() * gens.length)]()
  for (let tries = 0; tries < 4 && g.prompt === avoid && gens.length > 1; tries++) g = gens[Math.floor(Math.random() * gens.length)]()
  const options = shuffle([g.answer, ...g.wrong])
  return { prompt: g.prompt, options, correct: options.indexOf(g.answer) }
}

/** One question at a time, marked like an exam: a green tick or a red cross. */
export default function QuizPanel({ algo }: { algo: Algorithm | null }) {
  const [q, setQ] = useState<Question | null>(null)
  const [pick, setPick] = useState<number | null>(null)
  const [score, setScore] = useState({ right: 0, asked: 0 })

  useEffect(() => {
    if (!algo) return
    setQ(makeQuestion(algo)); setPick(null); setScore({ right: 0, asked: 0 })
  }, [algo?.id])

  if (!algo || !q) return <p className="p-4 text-[14px] text-pencil">Pick an algorithm to be quizzed on it.</p>

  const answer = (i: number) => {
    if (pick !== null) return
    setPick(i)
    setScore(s => ({ right: s.right + (i === q.correct ? 1 : 0), asked: s.asked + 1 }))
  }

  return (
    <div className="flex flex-col gap-4 p-4">
      <div className="flex items-baseline justify-between gap-3">
        <h3 className="label-caps">Question {score.asked + (pick === null ? 1 : 0)}</h3>
        <span className="font-mono text-[13px] text-pencil">{score.right} / {score.asked} right</span>
      </div>
      <p className="max-w-[60ch] text-[16px] font-semibold leading-snug text-ink">{q.prompt}</p>
      <ol className="flex flex-col gap-2" aria-label="Answers">
        {q.options.map((opt, i) => {
          const isRight = i === q.correct
          const chosen = pick === i
          const state = pick === null ? '' : isRight ? 'border-ok bg-ok-wash' : chosen ? 'border-red bg-red-wash' : 'opacity-60'
          return (
            <li key={i}>
              <button
                type="button"
                onClick={() => answer(i)}
                disabled={pick !== null}
                className={`flex w-full items-start gap-3 rounded-md border-[1.5px] border-rule bg-surface px-3 py-2.5 text-left text-[15px] text-ink transition-colors duration-150 enabled:hover:border-ink ${state}`}
              >
                <span className="w-4 shrink-0 font-mono text-[13px] font-bold text-pencil">{String.fromCharCode(97 + i)}</span>
                <span className="flex-1">{opt}</span>
                {pick !== null && isRight && <Check size={18} className="shrink-0 text-ok" aria-label="Correct answer" />}
                {chosen && !isRight && <X size={18} className="shrink-0 text-red" aria-label="Your answer, wrong" />}
              </button>
            </li>
          )
        })}
      </ol>
      {pick !== null && (
        <div className="flex items-center justify-between gap-3">
          <p className={`text-[14px] font-semibold ${pick === q.correct ? 'text-ok' : 'text-red'}`} role="status">
            {pick === q.correct ? 'Correct.' : `Not quite. The answer is ${String.fromCharCode(97 + q.correct)}.`}
          </p>
          <button type="button" className="btn btn-primary" onClick={() => { setQ(makeQuestion(algo, q.prompt)); setPick(null) }}>
            Next question <ArrowRight size={16} />
          </button>
        </div>
      )}
    </div>
  )
}
