import React from 'react'

export default function ErrorBanner({ message, onRetry }) {
  if (!message) return null
  return (
    <div className="flex items-start gap-3 rounded-xl border border-red-500/30 bg-red-500/10 px-5 py-4" role="alert">
      <svg className="mt-0.5 h-5 w-5 shrink-0 text-red-400" fill="none" viewBox="0 0 24 24">
        <path stroke="currentColor" strokeWidth="2" strokeLinecap="round" d="M12 9v4m0 4h.01M10.29 3.86l-8.18 14.18A2 2 0 0 0 3.82 21h16.36a2 2 0 0 0 1.71-3.01L13.71 3.86a2 2 0 0 0-3.42 0Z" />
      </svg>
      <div className="flex-1">
        <p className="text-sm font-medium text-red-200">{message}</p>
        {onRetry && (
          <button onClick={onRetry} className="mt-2 text-xs font-semibold text-red-300 underline underline-offset-2 hover:text-red-100">
            Try again
          </button>
        )}
      </div>
    </div>
  )
}
