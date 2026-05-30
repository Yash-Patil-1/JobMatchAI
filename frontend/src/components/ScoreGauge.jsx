import { useEffect, useState } from 'react'

export default function ScoreGauge({ score, size = 180, label = 'Match Score' }) {
  const [animatedScore, setAnimatedScore] = useState(0)
  const radius = (size - 16) / 2
  const circumference = 2 * Math.PI * radius
  const offset = circumference - (animatedScore / 100) * circumference

  useEffect(() => {
    const timer = setTimeout(() => setAnimatedScore(Math.round(score * 100)), 300)
    return () => clearTimeout(timer)
  }, [score])

  const getColor = () => {
    if (animatedScore >= 80) return '#3ad389'  // accent-green
    if (animatedScore >= 60) return '#3b9eff'  // brand-blue
    if (animatedScore >= 40) return '#ffca16'  // accent-yellow
    return '#ff9592'  // accent-red
  }

  return (
    <div className="flex flex-col items-center gap-4">
      <div className="relative" style={{ width: size, height: size }}>
        <svg width={size} height={size} className="transform -rotate-90">
          {/* Background ring */}
          <circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            fill="none"
            stroke="#292d30"
            strokeWidth="3"
          />
          {/* Score ring */}
          <circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            fill="none"
            stroke={getColor()}
            strokeWidth="3"
            strokeLinecap="round"
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            className="score-circle"
          />
        </svg>
        {/* Center text */}
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span
            className="font-mono text-4xl font-medium"
            style={{ color: getColor() }}
          >
            {animatedScore}
          </span>
          <span className="text-caption text-ash">/ 100</span>
        </div>
      </div>
      <span className="text-body-sm text-fog">{label}</span>
    </div>
  )
}
