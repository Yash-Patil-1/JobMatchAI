import { useLocation, Link } from 'react-router-dom'
import { ArrowLeft } from 'lucide-react'
import ScoreGauge from '../components/ScoreGauge'
import RadarChart from '../components/RadarChart'
import SkillTag from '../components/SkillTag'
import ExplanationCard from '../components/ExplanationCard'

export default function Results() {
  const location = useLocation()
  const { match, resume } = location.state || {}

  if (!match) {
    return (
      <div className="max-w-content mx-auto px-6 py-20 text-center">
        <p className="text-fog text-body">No match results.</p>
        <Link to="/match" className="btn-primary mt-6 inline-flex">Go to Match</Link>
      </div>
    )
  }

  return (
    <div className="max-w-content mx-auto px-6 py-16">
      {/* Header */}
      <div className="flex items-center gap-4 mb-12">
        <Link to="/match" className="text-ash hover:text-frost transition-colors">
          <ArrowLeft className="w-5 h-5" />
        </Link>
        <div>
          <h1 className="text-heading text-frost">Results</h1>
          <p className="text-body-sm text-ash">{resume?.name || resume?.filename}</p>
        </div>
      </div>

      {/* Score + Radar */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-px bg-rail rounded-card overflow-hidden border border-rail mb-8">
        <div className="bg-void p-10 flex justify-center items-center">
          <ScoreGauge score={match.overall_score} size={180} />
        </div>
        <div className="bg-void p-8">
          <p className="text-body-sm text-fog mb-4 font-medium">Breakdown</p>
          <RadarChart breakdown={match.breakdown} />
        </div>
      </div>

      {/* Skills */}
      <div className="card mb-8">
        <h3 className="text-heading-sm text-frost mb-6">Skills Analysis</h3>

        {match.matched_skills?.length > 0 && (
          <div className="mb-5">
            <p className="text-caption text-accent-green mb-2 uppercase tracking-wider">
              Matched · {match.matched_skills.length}
            </p>
            <div className="flex flex-wrap gap-2">
              {match.matched_skills.map((s, i) => (
                <SkillTag key={s} skill={s} type="matched" delay={i * 40} />
              ))}
            </div>
          </div>
        )}

        {match.missing_skills?.length > 0 && (
          <div className="mb-5">
            <p className="text-caption text-accent-red mb-2 uppercase tracking-wider">
              Missing · {match.missing_skills.length}
            </p>
            <div className="flex flex-wrap gap-2">
              {match.missing_skills.map((s, i) => (
                <SkillTag key={s} skill={s} type="missing" delay={i * 40} />
              ))}
            </div>
          </div>
        )}

        {match.bonus_skills?.length > 0 && (
          <div>
            <p className="text-caption text-accent-lavender mb-2 uppercase tracking-wider">
              Bonus · {match.bonus_skills.length}
            </p>
            <div className="flex flex-wrap gap-2">
              {match.bonus_skills.map((s, i) => (
                <SkillTag key={s} skill={s} type="bonus" delay={i * 40} />
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Explanation */}
      <ExplanationCard explanation={match.explanation} breakdown={match.breakdown} />

      {/* Actions */}
      <div className="mt-10 flex gap-4 justify-center">
        <Link to="/match" className="btn-primary">New Match</Link>
        <Link to="/jobs" className="btn-ghost">Search Jobs</Link>
      </div>
    </div>
  )
}
