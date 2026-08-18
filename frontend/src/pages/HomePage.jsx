import React from 'react'
import { Link } from 'react-router-dom'

const STEPS = [
  { label: 'Tell us how you drive', detail: 'Budget, city or highway habits, family size, and how far you actually go each month.' },
  { label: 'We run it through the engine', detail: '14 weighted rules score every car in the catalog against your specific priorities.' },
  { label: 'Get your Top 5, ranked', detail: 'Each match comes with a percentage and the exact reasons it made the cut.' },
]

export default function HomePage() {
  return (
    <div>
      {/* Hero */}
      <section className="relative overflow-hidden">
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_at_top,_rgba(59,130,246,0.15),transparent_60%)]" />
        <div className="mx-auto max-w-6xl px-6 pb-20 pt-16 sm:pt-24">
          <div className="grid items-center gap-12 lg:grid-cols-2">
            <div>
              <p className="mb-4 inline-flex items-center gap-2 rounded-full border border-graphite-600 bg-graphite-800 px-3 py-1 text-xs font-semibold uppercase tracking-wide text-dial-amber">
                Rule-based recommendation engine
              </p>
              <h1 className="font-display text-4xl font-bold leading-tight text-white sm:text-5xl">
                Your next car, matched to how you actually drive.
              </h1>
              <p className="mt-5 max-w-lg text-base text-slate-400">
                Not a list of "popular cars." DriveMatch scores every model in the catalog against your budget,
                usage pattern, family size, and priorities — then shows you exactly why each one made your Top 5.
              </p>
              <div className="mt-8 flex flex-wrap gap-4">
                <Link
                  to="/recommend"
                  className="inline-flex items-center gap-2 rounded-xl bg-dial-amber px-6 py-3 font-display text-sm font-bold text-graphite-950 transition-transform hover:scale-[1.02] hover:shadow-glow"
                >
                  Find my car
                  <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24">
                    <path stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" d="M5 12h14m-6-6 6 6-6 6" />
                  </svg>
                </Link>
              </div>
            </div>

            {/* Dashboard-style illustrative panel */}
            <div className="relative mx-auto w-full max-w-md rounded-2xl border border-graphite-700 bg-graphite-900 p-6 shadow-2xl">
              <div className="mb-4 flex items-center justify-between text-xs text-slate-500">
                <span>MATCH READOUT</span>
                <span className="flex items-center gap-1"><span className="h-1.5 w-1.5 rounded-full bg-dial-teal" /> live</span>
              </div>
              {[
                { name: 'Hyundai Venue SX(O)', pct: 92 },
                { name: 'Tata Nexon Fearless+', pct: 87 },
                { name: 'Kia Sonet GTX+', pct: 83 },
              ].map((c) => (
                <div key={c.name} className="mb-4 last:mb-0">
                  <div className="mb-1 flex justify-between text-sm">
                    <span className="text-slate-300">{c.name}</span>
                    <span className="font-display font-bold text-dial-amber">{c.pct}%</span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-graphite-800">
                    <div
                      className="h-full rounded-full bg-gradient-to-r from-dial-blue to-dial-teal"
                      style={{ width: `${c.pct}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="border-t border-graphite-700/60 py-20">
        <div className="mx-auto max-w-6xl px-6">
          <h2 className="mb-12 font-display text-2xl font-bold text-white">How it works</h2>
          <div className="grid gap-8 sm:grid-cols-3">
            {STEPS.map((step, i) => (
              <div key={step.label} className="relative rounded-2xl border border-graphite-700 bg-graphite-900 p-6">
                <span className="font-display text-4xl font-bold text-graphite-700">{String(i + 1).padStart(2, '0')}</span>
                <h3 className="mt-3 font-display text-lg font-semibold text-white">{step.label}</h3>
                <p className="mt-2 text-sm text-slate-400">{step.detail}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Coverage strip */}
      <section className="border-t border-graphite-700/60 py-14">
        <div className="mx-auto max-w-6xl px-6 text-center">
          <p className="text-sm text-slate-500">Covering the Indian market across 12 brands and 5 fuel types</p>
          <div className="mt-4 flex flex-wrap justify-center gap-x-8 gap-y-3 text-sm font-medium text-slate-400">
            {['Maruti Suzuki', 'Hyundai', 'Tata', 'Mahindra', 'Kia', 'Toyota', 'Honda', 'Skoda', 'Volkswagen', 'MG', 'Renault', 'Nissan'].map((b) => (
              <span key={b}>{b}</span>
            ))}
          </div>
        </div>
      </section>
    </div>
  )
}
