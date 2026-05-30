import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Loader2, ArrowRight } from 'lucide-react'
import FileDropzone from '../components/FileDropzone'
import SkillTag from '../components/SkillTag'
import { uploadResume, createJob, matchSingle } from '../utils/api'

export default function Match() {
  const navigate = useNavigate()
  const [resume, setResume] = useState(null)
  const [isUploading, setIsUploading] = useState(false)
  const [jobDescription, setJobDescription] = useState('')
  const [isMatching, setIsMatching] = useState(false)
  const [error, setError] = useState(null)

  const handleFileUpload = async (file) => {
    if (!file) { setResume(null); return }
    setIsUploading(true)
    setError(null)
    try {
      const response = await uploadResume(file)
      setResume(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to parse resume.')
    } finally {
      setIsUploading(false)
    }
  }

  const handleMatch = async () => {
    if (!resume || !jobDescription.trim()) return
    setIsMatching(true)
    setError(null)
    try {
      const jobResponse = await createJob(null, jobDescription)
      const matchResponse = await matchSingle(resume.id, jobResponse.data.id)
      navigate('/results', { state: { match: matchResponse.data, resume } })
    } catch (err) {
      setError(err.response?.data?.detail || 'Matching failed.')
    } finally {
      setIsMatching(false)
    }
  }

  return (
    <div className="max-w-content mx-auto px-6 py-16">
      <h1 className="text-heading-lg text-frost tracking-tight">Match</h1>
      <p className="text-body text-fog mt-2 mb-10">
        Upload your resume and paste a job description.
      </p>

      {error && (
        <div className="mb-8 px-4 py-3 border border-accent-red/30 rounded-btn text-accent-red text-body-sm">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Resume */}
        <div>
          <p className="text-body-sm text-fog mb-4 font-medium">1 — Resume</p>
          <FileDropzone
            onFileAccepted={handleFileUpload}
            isLoading={isUploading}
            uploadedFile={resume}
          />
          {resume?.skills?.length > 0 && (
            <div className="mt-4 flex flex-wrap gap-2">
              {resume.skills.slice(0, 12).map((skill, i) => (
                <SkillTag key={skill} skill={skill} type="neutral" delay={i * 40} />
              ))}
              {resume.skills.length > 12 && (
                <span className="text-caption text-ash self-center">+{resume.skills.length - 12}</span>
              )}
            </div>
          )}
        </div>

        {/* Job Description */}
        <div>
          <p className="text-body-sm text-fog mb-4 font-medium">2 — Job Description</p>
          <textarea
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            placeholder="Paste the full job description here..."
            className="input-field h-56 resize-none font-mono text-caption"
          />
          <p className="text-caption text-ash mt-2">
            {jobDescription.length > 0 && `${jobDescription.length} chars`}
          </p>
        </div>
      </div>

      {/* Action */}
      <div className="mt-12 flex justify-center">
        <button
          onClick={handleMatch}
          disabled={!resume || jobDescription.length < 50 || isMatching}
          className="btn-solid text-body px-8 py-3"
        >
          {isMatching ? (
            <><Loader2 className="w-4 h-4 animate-spin" /> Computing...</>
          ) : (
            <><ArrowRight className="w-4 h-4" /> Match & Analyze</>
          )}
        </button>
      </div>
    </div>
  )
}
