import { useState, useEffect } from 'react'
import { Search } from 'lucide-react'
import { getSkillsGraph, getSkillInfo } from '../utils/api'

export default function SkillsGraph() {
  const [graphData, setGraphData] = useState(null)
  const [selectedSkill, setSelectedSkill] = useState(null)
  const [searchQuery, setSearchQuery] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    getSkillsGraph()
      .then((res) => setGraphData(res.data))
      .catch(() => {})
      .finally(() => setLoading(false))
  }, [])

  const handleSkillClick = async (name) => {
    try {
      const res = await getSkillInfo(name)
      setSelectedSkill(res.data)
    } catch {}
  }

  const filteredNodes = graphData?.nodes?.filter(
    (n) => n.name.toLowerCase().includes(searchQuery.toLowerCase())
  ) || []

  if (loading) {
    return (
      <div className="max-w-content mx-auto px-6 py-20 text-center text-ash">
        Loading graph...
      </div>
    )
  }

  return (
    <div className="max-w-content mx-auto px-6 py-16">
      <h1 className="text-heading-lg text-frost tracking-tight">Skills Graph</h1>
      <p className="text-body text-fog mt-2 mb-10">
        {graphData?.total_skills} skills · {graphData?.categories?.length} categories
      </p>

      <div className="grid grid-cols-1 lg:grid-cols-[2fr_1fr] gap-8">
        {/* Grid */}
        <div className="card">
          <div className="relative mb-6">
            <Search className="absolute left-3 top-3 w-4 h-4 text-ash" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search skills..."
              className="input-field pl-10"
            />
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2 max-h-[450px] overflow-y-auto">
            {(searchQuery ? filteredNodes : graphData?.nodes || []).map((node) => (
              <button
                key={node.id}
                onClick={() => handleSkillClick(node.name)}
                className={`px-3 py-2 rounded-btn text-left transition-colors text-caption font-mono
                  ${selectedSkill?.name === node.name
                    ? 'border border-brand-blue text-brand-blue'
                    : 'border border-rail text-fog hover:border-smoke hover:text-frost'
                  }`}
              >
                {node.name}
              </button>
            ))}
          </div>
        </div>

        {/* Detail */}
        <div className="card">
          {selectedSkill ? (
            <div className="animate-fade-in">
              <h3 className="text-heading-sm text-frost mb-1">{selectedSkill.name}</h3>
              <p className="text-caption text-ash mb-1">
                {selectedSkill.category.replace(/_/g, ' ')}
              </p>
              <p className="text-caption text-fog mb-6">
                {selectedSkill.connections} connections
              </p>

              <p className="text-caption text-ash uppercase tracking-wider mb-3">Related</p>
              <div className="flex flex-wrap gap-2">
                {selectedSkill.related?.map((s) => (
                  <button
                    key={s}
                    onClick={() => handleSkillClick(s)}
                    className="px-2.5 py-1 border border-brand-blue/30 rounded-tag text-caption font-mono text-brand-blue hover:bg-brand-blue/5 transition-colors"
                  >
                    {s}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="flex items-center justify-center h-full text-center py-16">
              <p className="text-ash text-body-sm">Click a skill to explore</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
