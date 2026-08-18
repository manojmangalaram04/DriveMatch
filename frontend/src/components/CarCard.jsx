import React from 'react'
import { Link } from 'react-router-dom'
import MatchGauge from './MatchGauge.jsx'

function Stat({ label, value }) {
  return (
    <div className="flex flex-col">
      <span className="text-[11px] uppercase tracking-wide text-slate-500">{label}</span>
      <span className="text-sm font-semibold text-slate-200">{value ?? '—'}</span>
    </div>
  )
}

export default function CarCard({ car, rank }) {
  const specs = car.specs_summary || {}
  return (
    <div className="group relative overflow-hidden rounded-2xl border border-graphite-700 bg-graphite-900 p-5 transition-all hover:border-dial-amber/40 hover:shadow-glow">
      <div className="absolute -right-3 -top-3 flex h-14 w-14 rotate-12 items-center justify-center rounded-xl bg-graphite-800 font-display text-lg font-bold text-slate-600">
        #{rank}
      </div>

      <div className="flex flex-col gap-4 sm:flex-row sm:items-start">
        <div className="shrink-0">
          <MatchGauge value={car.match_percentage} />
        </div>

        <div className="flex-1 min-w-0">
          <p className="text-xs font-medium uppercase tracking-wide text-dial-blue">{car.brand}</p>
          <h3 className="truncate font-display text-xl font-bold text-white">{car.model}</h3>
          <p className="text-sm text-slate-400">{car.variant}</p>
          <p className="mt-1 font-display text-lg font-semibold text-dial-amber">{car.price_display}</p>

          <div className="mt-4 grid grid-cols-3 gap-3 sm:grid-cols-6">
            <Stat label="Fuel" value={specs.fuel_type} />
            <Stat label="Gearbox" value={specs.transmission} />
            <Stat label="Mileage" value={specs.mileage_kmpl ? `${specs.mileage_kmpl} km/l` : 'N/A'} />
            <Stat label="Seats" value={specs.seating_capacity} />
            <Stat label="Boot" value={specs.boot_space_litres ? `${specs.boot_space_litres}L` : '—'} />
            <Stat label="Safety" value={specs.safety_rating ? `${specs.safety_rating}★` : '—'} />
          </div>
        </div>
      </div>

      <div className="mt-4 border-t border-graphite-700 pt-4">
        <p className="mb-2 text-[11px] font-semibold uppercase tracking-wide text-slate-500">Why this matches you</p>
        <ul className="space-y-1.5">
          {car.reasons.map((reason, i) => (
            <li key={i} className="flex items-start gap-2 text-sm text-slate-300">
              <svg className="mt-1 h-3 w-3 shrink-0 text-dial-teal" fill="none" viewBox="0 0 24 24">
                <path stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" d="m5 13 4 4L19 7" />
              </svg>
              {reason}
            </li>
          ))}
        </ul>
      </div>

      <Link
        to={`/cars/${car.car_id}`}
        className="mt-4 inline-flex items-center gap-1.5 text-sm font-semibold text-dial-blue hover:text-blue-300"
      >
        View full details
        <svg className="h-3.5 w-3.5" fill="none" viewBox="0 0 24 24">
          <path stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" d="M5 12h14m-6-6 6 6-6 6" />
        </svg>
      </Link>
    </div>
  )
}
