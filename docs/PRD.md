# Product Requirements Document (PRD)
## JobMatchAI — AI-Powered Resume-Job Matching Engine

---

## 1. Product Overview

**Product Name:** JobMatchAI  
**Version:** 1.0  
**Author:** Yash Patil  
**Date:** 2026-05-30  

### 1.1 Vision Statement
JobMatchAI is a **production-ready**, intelligent resume-job matching platform that actively scrapes real job postings from LinkedIn, Indeed, Glassdoor, and more — then uses local NLP and semantic search to match your resume against live opportunities. Unlike keyword-based ATS systems, it understands context, skills relationships, and career trajectories. **Zero cost to users — no API keys, no subscriptions, no cloud services.**

### 1.2 Problem Statement
- Traditional ATS systems rely on keyword matching, missing qualified candidates who use different terminology
- Job seekers waste hours applying to irrelevant positions
- Recruiters spend 23+ hours per hire screening resumes manually
- No transparency in why a candidate was matched or rejected
- Most job matching tools require paid APIs or subscriptions — this one is 100% free

### 1.3 Target Users
| User Type | Description |
|-----------|-------------|
| Job Seekers | Professionals looking for relevant job opportunities |
| Recruiters | HR professionals screening candidates for positions |
| Portfolio Viewers | Hiring managers evaluating Yash's technical skills |

---

## 2. Goals & Success Metrics

### 2.1 Primary Goals
1. Demonstrate advanced NLP and semantic search capabilities
2. Build a production-quality, end-to-end data science application
3. Showcase explainable AI — every match score is justified
4. Create a visually impressive, interactive web application

### 2.2 Success Metrics
| Metric | Target |
|--------|--------|
| Semantic match accuracy (vs human judgment) | > 85% |
| Resume parsing accuracy (skill extraction) | > 90% |
| Page load time | < 2 seconds |
| Match explanation clarity (user testing) | > 4/5 rating |

---

## 3. Features & Requirements

### 3.1 Core Features

#### F1: Resume Upload & Parsing
- Accept PDF and DOCX resume uploads
- Extract structured data: name, email, skills, experience, education, certifications
- Use SpaCy NER + custom rules for entity extraction (100% local, no AI APIs)
- Display parsed resume in structured card format

#### F2: Live Job Scraping (Free, No API Keys, No External APIs)
- **JobSpy library** (open-source, MIT) — scrapes LinkedIn, Indeed, Glassdoor, Google Jobs, ZipRecruiter directly
- **LinkedIn public guest endpoints** — no login, no API key, just HTTP requests
- **Google Jobs scraping** — BeautifulSoup/requests on public search results
- User enters: job title + location → system scrapes real, live job postings
- Caches scraped jobs in SQLite to avoid re-scraping
- Displays job cards with title, company, location, description
- **No third-party APIs at all** — pure web scraping from public pages

#### F3: Job Description Input (Manual Mode)
- Manual job description text input (for custom JDs)
- Paste from clipboard support
- Auto-extract: required skills, experience level, role title, responsibilities

#### F4: Semantic Matching Engine
- Generate embeddings using Sentence-BERT (all-MiniLM-L6-v2 or all-mpnet-base-v2) — **runs 100% locally**
- Compute cosine similarity between resume and job embeddings
- Multi-dimensional scoring: skills match, experience match, education match
- Weighted composite score with configurable weights
- **No AI APIs** — all inference happens on your machine

#### F5: Skills Knowledge Graph
- Build a graph of related skills (e.g., Python → Pandas, NumPy, Scikit-learn)
- Use NetworkX for graph construction
- Visualize skill relationships interactively
- Use graph proximity to boost partial matches

#### F6: Explainable Match Scores
- For each match, show:
  - Overall match percentage
  - Skills alignment breakdown (matched, missing, bonus)
  - Experience gap analysis
  - Specific reasons for the score
- Visual indicators (green/yellow/red) for each dimension

#### F7: Live Job Search & Match
- User uploads resume once → searches for jobs by title/location
- System scrapes live jobs → matches all against resume
- Ranked results: best matches first with explainable scores
- One-click apply links (redirects to original job posting)

#### F8: Batch Matching
- Upload multiple resumes against one job description
- Rank candidates by match score
- Export results as CSV

#### F9: Interactive Dashboard
- Clean, modern UI with dark/light mode
- Resume visualization cards
- Match score gauges and charts
- Skills gap radar chart
- Comparison view for multiple candidates

### 3.2 Nice-to-Have Features (v2)
- Job recommendation feed based on uploaded resume
- Resume improvement suggestions
- Interview question generator based on gaps
- LinkedIn profile URL parsing

---

## 4. Constraints

| Constraint | Details |
|-----------|---------|
| No Docker | Application runs directly on local machine |
| No Cloud | No AWS/GCP/Azure — all processing local |
| No paid APIs | Use only free/open-source models and scraping |
| No AI APIs | No OpenAI, no Gemini, no Claude — all ML runs locally |
| No external APIs | Core features rely on scraping, not third-party APIs |
| Local-first | SQLite for storage, local model inference |
| Zero cost | Users never pay anything — all data sources are free |
| Performance | Must run on a machine with 8GB+ RAM |

---

## 5. User Stories

| ID | As a... | I want to... | So that... |
|----|---------|-------------|-----------|
| US1 | Job Seeker | Upload my resume and get matched jobs | I find relevant opportunities quickly |
| US2 | Job Seeker | See why I matched/didn't match | I can improve my resume |
| US3 | Recruiter | Paste a JD and rank candidates | I screen faster |
| US4 | Recruiter | See skill gap analysis | I know what training is needed |
| US5 | User | View the skills knowledge graph | I understand skill relationships |
| US6 | User | Export match results | I can share with stakeholders |

---

## 6. Out of Scope (v1)
- Real-time job scraping from external sites
- User authentication/accounts
- Cloud deployment
- Mobile app
- Payment/subscription features
