import { ChevronDown, ChevronUp } from 'lucide-react'
import { useState } from 'react'

export default function ExplanationCard({ explanation, breakdown }) {
  const [expanded, setExpanded] = useState(true)

  return (
    <div className="card">
      <button
        onClick={() => setExpanded(!expanded)}
        className="flex items-center justify-between w-full text-left"
      >
        <h3 className="text-heading-sm text-frost">Explanation</h3>
        {expanded ? (
          <ChevronUp className="w-4 h-4 text-ash" />
        ) : (
          <ChevronDown className="w-4 h-4 text-ash" />
        )}
      </button>

      {expanded && (
        <div className="mt-6 space-y-6 animate-fade-in">
          <p className="text-body text-fog leading-relaxed">{explanation}</p>

          {breakdown && (
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <MetricBar label="Skills" value={breakdown.skills_score} />
              <MetricBar label="Experience" value={breakdown.experience_score} />
              <MetricBar label="Education" value={breakdown.education_score} />
              <MetricBar label="Graph" value={breakdown.graph_bonus} />
            </div>
          )}
        </div>
      )}
    </div>
  )
}

function MetricBar({ label, value }) {
  const pct = Math.round((value || 0) * 100)
  const getColor = () => {
    if (pct >= 80) return 'bg-accent-green'
    if (pct >= 60) return 'bg-brand-blue'
    if (pct >= 40) return 'bg-accent-yellow'
    return 'bg-accent-red'
  }

  return (
    <div className="space-y-2">
      <div className="flex justify-between">
        <span className="text-caption text-ash">{label}</span>
        <span className="text-caption font-mono text-fog">{pct}%</span>
      </div>
      <div className="h-1 bg-rail rounded-full overflow-hidden">
        <div
          className={`h-full rounded-full transition-all duration-1000 ease-out ${getColor()}`}
          style={{ width: `${pct}%` }}
        />
      </div>
    </div>
  )
}
