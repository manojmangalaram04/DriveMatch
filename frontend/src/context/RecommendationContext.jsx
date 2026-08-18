import React, { createContext, useContext, useState, useCallback } from 'react'

const STORAGE_KEY = 'drivematch_last_results'

const RecommendationContext = createContext(null)

export function RecommendationProvider({ children }) {
  const [results, setResultsState] = useState(() => {
    try {
      const raw = sessionStorage.getItem(STORAGE_KEY)
      return raw ? JSON.parse(raw) : null
    } catch {
      return null
    }
  })

  const setResults = useCallback((payload) => {
    setResultsState(payload)
    try {
      sessionStorage.setItem(STORAGE_KEY, JSON.stringify(payload))
    } catch {
      // sessionStorage may be unavailable (private mode); fail silently, state still works in-memory
    }
  }, [])

  return (
    <RecommendationContext.Provider value={{ results, setResults }}>
      {children}
    </RecommendationContext.Provider>
  )
}

export function useRecommendation() {
  const ctx = useContext(RecommendationContext)
  if (!ctx) throw new Error('useRecommendation must be used within RecommendationProvider')
  return ctx
}
