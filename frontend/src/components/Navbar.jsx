import React from 'react'
import { Link, NavLink } from 'react-router-dom'

export default function Navbar() {
  const linkClass = ({ isActive }) =>
    `text-sm font-medium transition-colors ${
      isActive ? 'text-dial-amber' : 'text-slate-300 hover:text-white'
    }`

  return (
    <header className="sticky top-0 z-40 border-b border-graphite-700/60 bg-graphite-950/80 backdrop-blur">
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
        <Link to="/" className="flex items-center gap-2 font-display text-lg font-bold tracking-tight text-white">
          <span className="flex h-8 w-8 items-center justify-center rounded-full border-2 border-dial-amber text-dial-amber">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
              <path d="M12 2 L12 6 M12 18 L12 22 M2 12 L6 12 M18 12 L22 12" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <circle cx="12" cy="12" r="3.5" stroke="currentColor" strokeWidth="2" />
            </svg>
          </span>
          Drive<span className="text-dial-amber">Match</span>
        </Link>
        <div className="flex items-center gap-6">
          <NavLink to="/" className={linkClass} end>Home</NavLink>
          <NavLink to="/recommend" className={linkClass}>Find My Car</NavLink>
        </div>
      </nav>
    </header>
  )
}
