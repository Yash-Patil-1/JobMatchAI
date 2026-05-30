import { Link } from 'react-router-dom'
import { ArrowRight } from 'lucide-react'

export default function Dashboard() {
  return (
    <div className="max-w-content mx-auto px-6">
      {/* Hero */}
      <section className="section text-center">
        <h1 className="text-display-sm md:text-display font-medium text-frost tracking-tight">
          Match resumes to jobs
          <br />
          <span className="text-brand-blue">with precision.</span>
        </h1>
        <p className="mt-6 text-subheading text-fog max-w-2xl mx-auto">
          Upload your resume, search real jobs from LinkedIn & Indeed,
          and get explainable match scores. No APIs. No cloud. 100% local.
        </p>
        <div className="mt-10 flex flex-col sm:flex-row gap-4 justify-center">
          <Link to="/match" className="btn-solid">
            Start Matching
            <ArrowRight className="w-4 h-4" />
          </Link>
          <Link to="/jobs" className="btn-ghost">
            Search Live Jobs
          </Link>
        </div>
      </section>

      {/* Features grid */}
      <section className="pb-20">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-px bg-rail rounded-card overflow-hidden border border-rail">
          <Feature
            title="Semantic Matching"
            description="Sentence-BERT understands context. 'ML Engineer' matches 'Machine Learning Developer'."
          />
          <Feature
            title="Live Scraping"
            description="Scrapes LinkedIn, Indeed, Glassdoor in real-time. No API keys — pure web scraping."
          />
          <Feature
            title="Explainable Scores"
            description="Every match shows which skills aligned, what's missing, and why."
          />
          <Feature
            title="Skills Graph"
            description="190+ skills with relationship mapping. Python → Pandas → Data Analysis."
          />
          <Feature
            title="Smart Parsing"
            description="Upload PDF/DOCX — SpaCy NER extracts skills, experience, education."
          />
          <Feature
            title="Zero Cost"
            description="No OpenAI, no cloud, no subscriptions. Runs locally. Forever free."
          />
        </div>
      </section>

      {/* Tech */}
      <section className="pb-20 text-center">
        <p className="text-caption text-ash uppercase tracking-widest mb-6">Built with</p>
        <div className="flex flex-wrap justify-center gap-3">
          {['Python', 'FastAPI', 'React', 'Sentence-BERT', 'SpaCy', 'NetworkX', 'Tailwind', 'SQLite'].map((t) => (
            <span key={t} className="px-3 py-1.5 border border-rail rounded-tag text-caption font-mono text-fog">
              {t}
            </span>
          ))}
        </div>
      </section>
    </div>
  )
}

function Feature({ title, description }) {
  return (
    <div className="bg-void p-8">
      <h3 className="text-body text-frost font-medium mb-2">{title}</h3>
      <p className="text-body-sm text-ash leading-relaxed">{description}</p>
    </div>
  )
}
