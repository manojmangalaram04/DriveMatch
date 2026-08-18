import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar.jsx'
import Footer from './components/Footer.jsx'
import HomePage from './pages/HomePage.jsx'
import RecommendationFormPage from './pages/RecommendationFormPage.jsx'
import ResultsPage from './pages/ResultsPage.jsx'
import CarDetailsPage from './pages/CarDetailsPage.jsx'
import { RecommendationProvider } from './context/RecommendationContext.jsx'

export default function App() {
  return (
    <RecommendationProvider>
      <div className="flex min-h-screen flex-col bg-graphite-950">
        <Navbar />
        <main className="flex-1">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/recommend" element={<RecommendationFormPage />} />
            <Route path="/results" element={<ResultsPage />} />
            <Route path="/cars/:id" element={<CarDetailsPage />} />
            <Route path="*" element={<HomePage />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </RecommendationProvider>
  )
}
