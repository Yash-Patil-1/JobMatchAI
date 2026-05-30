import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Dashboard from './pages/Dashboard'
import Match from './pages/Match'
import Results from './pages/Results'
import SkillsGraph from './pages/SkillsGraph'
import JobSearch from './pages/JobSearch'

export default function App() {
  return (
    <div className="min-h-screen bg-void text-frost">
      <Navbar />
      <main className="pt-14">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/match" element={<Match />} />
          <Route path="/results/:matchId" element={<Results />} />
          <Route path="/results" element={<Results />} />
          <Route path="/jobs" element={<JobSearch />} />
          <Route path="/skills-graph" element={<SkillsGraph />} />
        </Routes>
      </main>
    </div>
  )
}
