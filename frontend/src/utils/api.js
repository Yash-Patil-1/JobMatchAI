import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 60000, // 60s for model inference
})

// Resume endpoints
export const uploadResume = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return api.post('/resume/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
}

export const getResume = (id) => api.get(`/resume/${id}`)
export const listResumes = () => api.get('/resume/')

// Job endpoints
export const scrapeJobs = (searchTerm, location, resultsWanted = 15, siteNames = ['indeed', 'linkedin']) =>
  api.post('/jobs/scrape', {
    search_term: searchTerm,
    location: location,
    results_wanted: resultsWanted,
    site_name: siteNames,
  })

export const createJob = (title, description) =>
  api.post('/jobs/create', { title, description })

export const getCachedJobs = (limit = 50) => api.get(`/jobs/cached?limit=${limit}`)
export const getJob = (id) => api.get(`/jobs/${id}`)

// Match endpoints
export const matchSingle = (resumeId, jobId) =>
  api.post('/match/single', { resume_id: resumeId, job_id: jobId })

export const matchBatch = (resumeId, jobIds) =>
  api.post('/match/batch', { resume_id: resumeId, job_ids: jobIds })

export const getMatchExplanation = (matchId) => api.get(`/match/${matchId}/explain`)

// Graph endpoints
export const getSkillsGraph = () => api.get('/graph/skills')
export const getSkillInfo = (skill) => api.get(`/graph/skills/${skill}`)

export default api
