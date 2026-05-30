import { useState } from 'react'
import { Search, MapPin, Loader2, ExternalLink, Building2 } from 'lucide-react'
import { scrapeJobs } from '../utils/api'

export default function JobSearch() {
  const [searchTerm, setSearchTerm] = useState('')
  const [location, setLocation] = useState('')
  const [jobs, setJobs] = useState([])
  const [isLoading, setIsLoading] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState(null)

  const handleSearch = async (e) => {
    e.preventDefault()
    if (!searchTerm.trim()) return
    setIsLoading(true)
    setError(null)
    try {
      const response = await scrapeJobs(searchTerm, location, 15, ['indeed', 'linkedin'])
      setJobs(response.data.jobs || [])
      setMessage(response.data.message || '')
    } catch (err) {
      setError(err.response?.data?.detail || 'Scraping failed.')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="max-w-content mx-auto px-6 py-16">
      <h1 className="text-heading-lg text-frost tracking-tight">Jobs</h1>
      <p className="text-body text-fog mt-2 mb-10">
        Scrapes real jobs from LinkedIn, Indeed & Glassdoor. No API keys.
      </p>

      {/* Search */}
      <form onSubmit={handleSearch} className="card mb-8">
        <div className="grid grid-cols-1 md:grid-cols-[1fr_1fr_auto] gap-4">
          <div className="relative">
            <Search className="absolute left-3 top-3.5 w-4 h-4 text-ash" />
            <input
              type="text"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              placeholder="Job title..."
              className="input-field pl-10"
            />
          </div>
          <div className="relative">
            <MapPin className="absolute left-3 top-3.5 w-4 h-4 text-ash" />
            <input
              type="text"
              value={location}
              onChange={(e) => setLocation(e.target.value)}
              placeholder="Location..."
              className="input-field pl-10"
            />
          </div>
          <button
            type="submit"
            disabled={!searchTerm.trim() || isLoading}
            className="btn-solid"
          >
            {isLoading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Search className="w-4 h-4" />}
            Search
          </button>
        </div>
      </form>

      {error && (
        <div className="mb-6 px-4 py-3 border border-accent-red/30 rounded-btn text-accent-red text-body-sm">
          {error}
        </div>
      )}

      {message && <p className="text-caption text-ash mb-6">{message}</p>}

      {/* Results */}
      <div className="space-y-px border border-rail rounded-card overflow-hidden">
        {jobs.map((job, i) => (
          <div
            key={job.id || i}
            className="bg-void p-6 border-b border-rail last:border-b-0 animate-fade-in"
            style={{ animationDelay: `${i * 60}ms` }}
          >
            <div className="flex items-start justify-between gap-4">
              <div className="flex-1 min-w-0">
                <h3 className="text-body text-frost font-medium truncate">{job.title}</h3>
                <div className="flex items-center gap-4 mt-1">
                  {job.company && (
                    <span className="text-caption text-fog flex items-center gap-1">
                      <Building2 className="w-3 h-3" />{job.company}
                    </span>
                  )}
                  {job.location && (
                    <span className="text-caption text-ash flex items-center gap-1">
                      <MapPin className="w-3 h-3" />{job.location}
                    </span>
                  )}
                  {job.source && (
                    <span className="text-caption font-mono text-ash">{job.source}</span>
                  )}
                </div>
                {job.required_skills?.length > 0 && (
                  <div className="flex flex-wrap gap-1.5 mt-3">
                    {job.required_skills.slice(0, 6).map((s) => (
                      <span key={s} className="px-2 py-0.5 border border-rail rounded-badge text-caption font-mono text-fog">
                        {s}
                      </span>
                    ))}
                  </div>
                )}
              </div>
              {job.url && (
                <a
                  href={job.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-ash hover:text-brand-blue transition-colors shrink-0"
                >
                  <ExternalLink className="w-4 h-4" />
                </a>
              )}
            </div>
          </div>
        ))}
      </div>

      {jobs.length === 0 && !isLoading && (
        <div className="text-center py-20">
          <p className="text-ash text-body-sm">Search for jobs to see results.</p>
        </div>
      )}
    </div>
  )
}
