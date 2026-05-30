# Technical Requirements Document (TRD)
## JobMatchAI — AI-Powered Resume-Job Matching Engine

---

## 1. System Architecture

### 1.1 Architecture Pattern
**Monolithic Full-Stack Application** with clear separation of concerns:
- Frontend: React.js (Vite) with TailwindCSS
- Backend: FastAPI (Python)
- ML Pipeline: Offline model loading + real-time inference
- Database: SQLite
- All components run locally on a single machine

### 1.2 High-Level Architecture
```
┌─────────────────────────────────────────────────────┐
│                   Frontend (React + Vite)            │
│  ┌──────────┐ ┌──────────┐ ┌───────────────────┐   │
│  │  Upload  │ │  Match   │ │  Dashboard/Viz    │   │
│  │  Module  │ │  Results │ │  (Charts/Graphs)  │   │
│  └──────────┘ └──────────┘ └───────────────────┘   │
└─────────────────────┬───────────────────────────────┘
                      │ REST API (HTTP)
┌─────────────────────▼───────────────────────────────┐
│                Backend (FastAPI)                      │
│  ┌──────────┐ ┌──────────┐ ┌───────────────────┐   │
│  │  Resume  │ │ Matching │ │  Knowledge Graph  │   │
│  │  Parser  │ │  Engine  │ │  Service          │   │
│  └──────────┘ └──────────┘ └───────────────────┘   │
│  ┌──────────┐ ┌──────────┐                          │
│  │  NLP     │ │  Explain │                          │
│  │  Pipeline│ │  Module  │                          │
│  └──────────┘ └──────────┘                          │
└─────────────────────┬───────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────┐
│              Data Layer                              │
│  ┌──────────┐ ┌──────────┐ ┌───────────────────┐   │
│  │  SQLite  │ │  Model   │ │  Skills Graph     │   │
│  │  DB      │ │  Cache   │ │  (JSON/NetworkX)  │   │
│  └──────────┘ └──────────┘ └───────────────────┘   │
└─────────────────────────────────────────────────────┘
```

---

## 2. Technology Stack

### 2.1 Frontend
| Technology | Purpose | Version |
|-----------|---------|---------|
| React.js | UI Framework | 18.x |
| Vite | Build tool | 5.x |
| TailwindCSS | Styling | 3.x |
| Recharts | Charts & Gauges | 2.x |
| React-Force-Graph | Knowledge graph visualization | 1.x |
| Axios | HTTP client | 1.x |
| React-Dropzone | File upload | 14.x |

### 2.2 Backend
| Technology | Purpose | Version |
|-----------|---------|---------|
| Python | Core language | 3.10+ |
| FastAPI | Web framework | 0.100+ |
| Uvicorn | ASGI server | 0.23+ |
| Pydantic | Data validation | 2.x |
| python-multipart | File uploads | 0.0.6+ |

### 2.3 ML/NLP Stack (100% Local — No APIs)
| Technology | Purpose | Version |
|-----------|---------|---------|
| Sentence-Transformers | Semantic embeddings (local) | 2.x |
| SpaCy | NER & text processing (local) | 3.x |
| en_core_web_sm | SpaCy English model (local) | 3.x |
| scikit-learn | Cosine similarity, utilities | 1.x |
| NetworkX | Skills knowledge graph | 3.x |
| PyPDF2 | PDF parsing | 3.x |
| python-docx | DOCX parsing | 0.8+ |

### 2.4 Job Scraping Stack (No APIs — Pure Scraping)
| Technology | Purpose | Version |
|-----------|---------|---------|
| python-jobspy | Scrape LinkedIn, Indeed, Glassdoor, Google, ZipRecruiter | Latest |
| BeautifulSoup4 | Fallback HTML parsing | 4.x |
| requests | HTTP requests | 2.x |
| fake-useragent | Rotate user agents | 1.x |

### 2.5 Database & Storage
| Technology | Purpose |
|-----------|---------|
| SQLite | Persistent storage (resumes, jobs, matches, scraped cache) |
| JSON files | Skills taxonomy, graph data |
| Local filesystem | Uploaded files, model cache |

---

## 3. API Specification

### 3.1 Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/resume/upload` | Upload and parse a resume |
| GET | `/api/resume/{id}` | Get parsed resume data |
| POST | `/api/jobs/scrape` | Scrape live jobs by title + location |
| GET | `/api/jobs/cached` | Get previously scraped jobs |
| POST | `/api/job/create` | Create a manual job description entry |
| POST | `/api/match/single` | Match one resume to one job |
| POST | `/api/match/batch` | Match multiple resumes to one job |
| GET | `/api/match/{id}/explain` | Get detailed match explanation |
| GET | `/api/graph/skills` | Get skills knowledge graph data |
| GET | `/api/graph/skills/{skill}` | Get related skills for a skill |
| GET | `/api/stats/dashboard` | Get dashboard statistics |

### 3.2 Request/Response Examples

#### POST /api/resume/upload
```json
// Request: multipart/form-data with file field
// Response:
{
  "id": "uuid",
  "name": "Yash Patil",
  "email": "yashpatil7714@gmail.com",
  "skills": ["Python", "Machine Learning", "NLP", "TensorFlow"],
  "experience": [
    {
      "title": "Data Scientist",
      "company": "XYZ Corp",
      "duration": "2 years",
      "description": "..."
    }
  ],
  "education": [
    {
      "degree": "B.Tech IT",
      "institution": "...",
      "year": 2024
    }
  ],
  "certifications": ["CEH"],
  "parsed_at": "2026-05-30T10:00:00Z"
}
```

#### POST /api/match/single
```json
// Request:
{
  "resume_id": "uuid",
  "job_description": "We are looking for a Data Scientist with..."
}
// Response:
{
  "match_id": "uuid",
  "overall_score": 0.82,
  "breakdown": {
    "skills_score": 0.88,
    "experience_score": 0.75,
    "education_score": 0.90
  },
  "matched_skills": ["Python", "ML", "NLP"],
  "missing_skills": ["Spark", "Hadoop"],
  "bonus_skills": ["CEH", "Deep Learning"],
  "explanation": "Strong match based on core NLP skills..."
}
```

---

## 4. Performance Requirements

| Metric | Requirement |
|--------|-------------|
| Resume parsing time | < 3 seconds |
| Single match computation | < 2 seconds |
| Batch match (10 resumes) | < 15 seconds |
| Model loading (cold start) | < 10 seconds |
| Frontend initial load | < 2 seconds |
| API response time (p95) | < 500ms (after model warm) |

---

## 5. ML Model Details

### 5.1 Embedding Model
- **Model:** `all-MiniLM-L6-v2` (default) or `all-mpnet-base-v2` (higher accuracy)
- **Dimension:** 384 (MiniLM) or 768 (mpnet)
- **Source:** HuggingFace sentence-transformers
- **Inference:** Local CPU (no GPU required)

### 5.2 NER Model
- **Model:** SpaCy `en_core_web_sm` + custom skill patterns
- **Custom entities:** SKILL, CERTIFICATION, DEGREE, COMPANY
- **Pattern matching:** Rule-based + statistical NER

### 5.3 Matching Algorithm
```
composite_score = (
    w1 * skills_cosine_similarity +
    w2 * experience_similarity +
    w3 * education_match +
    w4 * graph_proximity_bonus
)
where w1=0.45, w2=0.25, w3=0.15, w4=0.15
```

---

## 6. Security Considerations
- Input validation on all file uploads (type, size limits)
- SQL injection prevention via parameterized queries (SQLAlchemy)
- File size limit: 5MB per resume
- Accepted formats: PDF, DOCX only
- No sensitive data stored beyond session (optional persistence)

---

## 7. Development Environment

### 7.1 Prerequisites
- Python 3.10+
- Node.js 18+
- npm/yarn
- 8GB+ RAM (for model inference)
- ~2GB disk space (models + dependencies)

### 7.2 Local Setup
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev  # runs on port 5173
```
