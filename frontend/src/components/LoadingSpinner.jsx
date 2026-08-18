import React from 'react'

export default function LoadingSpinner({ label = 'Loading...' }) {
  return (
    <div className="flex flex-col items-center justify-center gap-4 py-20" role="status" aria-live="polite">
      <div className="relative h-14 w-14">
        <div className="absolute inset-0 rounded-full border-4 border-graphite-700" />
        <div className="absolute inset-0 animate-spin rounded-full border-4 border-transparent border-t-dial-amber" />
      </div>
      <p className="text-sm text-slate-400">{label}</p>
    </div>
  )
}
