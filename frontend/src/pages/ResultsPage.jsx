import React from 'react'
import { Link } from 'react-router-dom'
import CarCard from '../components/CarCard.jsx'
import { useRecommendation } from '../context/RecommendationContext.jsx'

export default function ResultsPage() {
  const { results } = useRecommendation()

  if (!results) {
    return (
      <div className="mx-auto max-w-2xl px-6 py-24 text-center">
        <h1 className="font-display text-2xl font-bold text-white">No results yet</h1>
        <p className="mt-2 text-slate-400">Fill out your preferences first and we'll surface your Top 5 matches.</p>
        <Link
          to="/recommend"
          className="mt-6 inline-flex items-center gap-2 rounded-xl bg-dial-amber px-6 py-3 font-display text-sm font-bold text-graphite-950"
        >
          Start the form
        </Link>
      </div>
    )
  }

  const { results: cars, count, note } = results

  return (
    <div className="mx-auto max-w-3xl px-6 py-14">
      <div className="flex items-end justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-dial-blue">Your matches</p>
          <h1 className="font-display text-3xl font-bold text-white">Top {count} recommended cars</h1>
        </div>
        <Link to="/recommend" className="text-sm font-semibold text-slate-400 hover:text-white">
          Refine search
        </Link>
      </div>

      {note && (
        <div className="mt-4 rounded-xl border border-dial-amber/30 bg-dial-amber/10 px-4 py-3 text-sm text-dial-amber">
          {note}
        </div>
      )}

      {count === 0 ? (
        <div className="mt-10 rounded-2xl border border-graphite-700 bg-graphite-900 p-8 text-center">
          <p className="text-slate-300">We couldn't find cars that fit your seating and condition requirements.</p>
          <Link to="/recommend" className="mt-4 inline-block font-semibold text-dial-blue hover:text-blue-300">
            Adjust your preferences →
          </Link>
        </div>
      ) : (
        <div className="mt-8 space-y-5">
          {cars.map((car, i) => (
            <CarCard key={car.car_id} car={car} rank={i + 1} />
          ))}
        </div>
      )}
    </div>
  )
}
