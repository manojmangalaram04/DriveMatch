import React, { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import LoadingSpinner from '../components/LoadingSpinner.jsx'
import ErrorBanner from '../components/ErrorBanner.jsx'
import { getCarDetail } from '../api/carService.js'

function SpecRow({ label, value }) {
  return (
    <div className="flex items-center justify-between border-b border-graphite-700/60 py-3 last:border-0">
      <span className="text-sm text-slate-400">{label}</span>
      <span className="text-sm font-semibold text-slate-100">{value ?? '—'}</span>
    </div>
  )
}

export default function CarDetailsPage() {
  const { id } = useParams()
  const [car, setCar] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const load = () => {
    setLoading(true)
    setError(null)
    getCarDetail(id)
      .then((data) => setCar(data.result))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false))
  }

  useEffect(() => {
    load()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id])

  if (loading) return <LoadingSpinner label="Loading car details..." />

  if (error) {
    return (
      <div className="mx-auto max-w-2xl px-6 py-16">
        <ErrorBanner message={error} onRetry={load} />
      </div>
    )
  }

  if (!car) return null

  return (
    <div className="mx-auto max-w-3xl px-6 py-14">
      <Link to="/results" className="text-sm font-semibold text-slate-400 hover:text-white">← Back to results</Link>

      <div className="mt-4 flex flex-wrap items-start justify-between gap-4">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-dial-blue">{car.brand}</p>
          <h1 className="font-display text-3xl font-bold text-white">{car.model}</h1>
          <p className="text-slate-400">{car.variant} · {car.condition_type}</p>
        </div>
        <p className="font-display text-2xl font-bold text-dial-amber">{car.price_display}</p>
      </div>

      <div className="mt-8 grid gap-6 sm:grid-cols-2">
        <div className="rounded-2xl border border-graphite-700 bg-graphite-900 p-6">
          <h2 className="mb-2 font-display text-sm font-semibold uppercase tracking-wide text-slate-500">Powertrain</h2>
          <SpecRow label="Fuel type" value={car.fuel_type} />
          <SpecRow label="Transmission" value={car.transmission} />
          <SpecRow label="Mileage" value={car.mileage_kmpl ? `${car.mileage_kmpl} km/l` : 'N/A (EV)'} />
          <SpecRow label="Performance score" value={car.performance_score ? `${car.performance_score}/10` : '—'} />
        </div>

        <div className="rounded-2xl border border-graphite-700 bg-graphite-900 p-6">
          <h2 className="mb-2 font-display text-sm font-semibold uppercase tracking-wide text-slate-500">Space & body</h2>
          <SpecRow label="Body type" value={car.body_type} />
          <SpecRow label="Seating capacity" value={car.seating_capacity} />
          <SpecRow label="Boot space" value={car.boot_space_litres ? `${car.boot_space_litres} L` : '—'} />
        </div>

        <div className="rounded-2xl border border-graphite-700 bg-graphite-900 p-6">
          <h2 className="mb-2 font-display text-sm font-semibold uppercase tracking-wide text-slate-500">Safety & value</h2>
          <SpecRow label="Safety rating" value={car.safety_rating ? `${car.safety_rating} / 5 stars` : '—'} />
          <SpecRow label="Resale value score" value={car.resale_value_score ? `${car.resale_value_score}/10` : '—'} />
          <SpecRow label="Est. annual service cost" value={car.avg_service_cost_annual ? `₹${car.avg_service_cost_annual.toLocaleString('en-IN')}` : '—'} />
        </div>

        <div className="rounded-2xl border border-graphite-700 bg-graphite-900 p-6">
          <h2 className="mb-2 font-display text-sm font-semibold uppercase tracking-wide text-slate-500">Usage fit</h2>
          <SpecRow label="City suitability" value={car.city_suitability_score ? `${car.city_suitability_score}/10` : '—'} />
          <SpecRow label="Highway suitability" value={car.highway_suitability_score ? `${car.highway_suitability_score}/10` : '—'} />
          <SpecRow label="Brand origin" value={car.brand_country_origin} />
        </div>
      </div>
    </div>
  )
}
