import React from 'react'

const COLS_CLASS = {
  2: 'sm:grid-cols-2',
  3: 'sm:grid-cols-3',
  4: 'sm:grid-cols-4',
  5: 'sm:grid-cols-5',
}

export default function MultiChoiceGroup({ options, value = [], onChange, columns = 4 }) {
  const toggle = (opt) => {
    if (value.includes(opt)) onChange(value.filter((v) => v !== opt))
    else onChange([...value, opt])
  }

  return (
    <div className={`grid grid-cols-2 gap-2 ${COLS_CLASS[columns] || COLS_CLASS[4]}`}>
      {options.map((opt) => {
        const active = value.includes(opt)
        return (
          <button
            key={opt}
            type="button"
            onClick={() => toggle(opt)}
            aria-pressed={active}
            className={`rounded-lg border px-3 py-2.5 text-sm font-medium transition-all ${
              active
                ? 'border-dial-blue bg-dial-blue/10 text-dial-blue'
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
