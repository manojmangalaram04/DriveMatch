import React from 'react'

// Tailwind's JIT compiler only picks up class names that appear as literal
// strings in source, so `sm:grid-cols-${columns}` would silently produce no
// CSS. This lookup keeps the classes static and discoverable at build time.
const COLS_CLASS = {
  2: 'sm:grid-cols-2',
  3: 'sm:grid-cols-3',
  4: 'sm:grid-cols-4',
  5: 'sm:grid-cols-5',
}

export default function ChoiceGroup({ options, value, onChange, columns = 4 }) {
  return (
    <div className={`grid grid-cols-2 gap-2 ${COLS_CLASS[columns] || COLS_CLASS[4]}`}>
      {options.map((opt) => {
        const active = value === opt
        return (
          <button
            key={opt}
            type="button"
            onClick={() => onChange(opt)}
            aria-pressed={active}
            className={`rounded-lg border px-3 py-2.5 text-sm font-medium transition-all ${
              active
                ? 'border-dial-amber bg-dial-amber/10 text-dial-amber shadow-glow'
                : 'border-graphite-600 bg-graphite-800 text-slate-300 hover:border-graphite-500 hover:text-white'
            }`}
          >
            {opt}
          </button>
        )
      })}
    </div>
  )
}
