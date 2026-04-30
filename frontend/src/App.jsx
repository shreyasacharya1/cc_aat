import { useState } from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import LandingPage from './pages/LandingPage'
import DashboardPage from './pages/DashboardPage'

export default function App() {
  const [analysisData, setAnalysisData] = useState(null)
  const [sessionId, setSessionId] = useState(null)
  const [loading, setLoading] = useState(false)

  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={
          <LandingPage
            setAnalysisData={setAnalysisData}
            setSessionId={setSessionId}
            setLoading={setLoading}
            loading={loading}
          />
        } />
        <Route path="/dashboard" element={
          <DashboardPage
            data={analysisData}
            sessionId={sessionId}
            setAnalysisData={setAnalysisData}
            setSessionId={setSessionId}
            loading={loading}
            setLoading={setLoading}
          />
        } />
      </Routes>
    </BrowserRouter>
  )
}
