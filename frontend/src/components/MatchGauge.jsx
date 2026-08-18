import React from 'react'

// Renders a semi-circular instrument-cluster dial (0-100) with a needle,
// styled after a car's speedometer. This is the recurring signature visual
// across the results page - reinforcing "match %" as a dashboard reading.
export default function MatchGauge({ value = 0, size = 108 }) {
  const clamped = Math.max(0, Math.min(100, value))
  const angle = -90 + (clamped / 100) * 180 // -90deg (0%) to +90deg (100%)
  const radius = size / 2 - 10
  const cx = size / 2
  const cy = size / 2

  const color = clamped >= 80 ? '#22C1B8' : clamped >= 60 ? '#F5A524' : '#F87171'

  const polarToCartesian = (deg) => {
    const rad = ((deg - 90) * Math.PI) / 180
    return { x: cx + radius * Math.cos(rad), y: cy + radius * Math.sin(rad) }
  }

  const arcPath = (startDeg, endDeg) => {
    const start = polarToCartesian(startDeg)
    const end = polarToCartesian(endDeg)
    const largeArc = endDeg - startDeg <= 180 ? 0 : 1
    return `M ${start.x} ${start.y} A ${radius} ${radius} 0 ${largeArc} 1 ${end.x} ${end.y}`
  }

  const ticks = Array.from({ length: 9 }, (_, i) => -90 + i * 22.5)

  return (
    <div className="relative flex flex-col items-center" style={{ width: size, height: size * 0.62 }}>
      <svg width={size} height={size * 0.62} viewBox={`0 0 ${size} ${size * 0.62}`}>
        <path d={arcPath(-90, 90)} stroke="#1B212C" strokeWidth="8" fill="none" strokeLinecap="round" />
        <path d={arcPath(-90, -90 + (clamped / 100) * 180)} stroke={color} strokeWidth="8" fill="none" strokeLinecap="round" />
        {ticks.map((t, i) => {
          const p1 = polarToCartesian(t)
          const rad = ((t - 90) * Math.PI) / 180
          const p2 = { x: cx + (radius - 6) * Math.cos(rad), y: cy + (radius - 6) * Math.sin(rad) }
          return <line key={i} x1={p1.x} y1={p1.y} x2={p2.x} y2={p2.y} className="dial-tick" strokeWidth="1.5" />
        })}
        <line
          x1={cx} y1={cy}
          x2={cx + (radius - 14) * Math.cos((angle * Math.PI) / 180 - Math.PI / 2)}
          y2={cy + (radius - 14) * Math.sin((angle * Math.PI) / 180 - Math.PI / 2)}
          stroke={color} strokeWidth="2.5" strokeLinecap="round"
        />
        <circle cx={cx} cy={cy} r="4" fill={color} />
      </svg>
      <div className="absolute bottom-0 flex flex-col items-center">
        <span className="font-display text-2xl font-bold" style={{ color }}>{clamped}%</span>
        <span className="text-[10px] uppercase tracking-wider text-slate-500">match</span>
      </div>
    </div>
  )
}
