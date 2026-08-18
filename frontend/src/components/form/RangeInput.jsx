import React from 'react'

export default function RangeInput({ minValue, maxValue, onMinChange, onMaxChange, unit = '₹L' }) {
  return (
    <div className="flex items-center gap-3">
      <div className="relative flex-1">
        <span className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-sm text-slate-500">{unit}</span>
        <input
          type="number"
          min="0"
          step="0.5"
          value={minValue}
          onChange={(e) => onMinChange(e.target.value)}
          placeholder="Min"
          className="w-full rounded-lg border border-graphite-600 bg-graphite-800 py-2.5 pl-9 pr-3 text-sm text-white placeholder-slate-500 outline-none focus:border-dial-blue"
        />
      </div>
      <span className="text-slate-500">to</span>
      <div className="relative flex-1">
        <span className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-sm text-slate-500">{unit}</span>
        <input
          type="number"
          min="0"
          step="0.5"
          value={maxValue}
          onChange={(e) => onMaxChange(e.target.value)}
          placeholder="Max"
          className="w-full rounded-lg border border-graphite-600 bg-graphite-800 py-2.5 pl-9 pr-3 text-sm text-white placeholder-slate-500 outline-none focus:border-dial-blue"
        />
      </div>
    </div>
  )
}
