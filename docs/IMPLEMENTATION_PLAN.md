# Implementation Plan
## JobMatchAI — AI-Powered Resume-Job Matching Engine

---

## 1. Project Timeline Overview

**Total Estimated Duration:** 3-4 weeks  
**Development Approach:** Backend-first, then Frontend, then Integration

```
Week 1: Backend Core (ML Pipeline + API)
Week 2: Frontend (UI Components + Pages)
Week 3: Integration + Knowledge Graph + Polish
Week 4: Testing + Documentation + Portfolio Prep
```

---

## 2. Phase Breakdown

### Phase 1: Project Setup & Infrastructure (Day 1-2)

| Task | Details | Priority |
|------|---------|----------|
| Initialize monorepo structure | `/backend`, `/frontend`, `/data`, `/docs` | P0 |
| Setup Python virtual environment | Python 3.10+, requirements.txt | P0 |
| Setup React + Vite + Tailwind | Frontend scaffolding | P0 |
| Configure SQLite database | Schema creation, migrations | P0 |
| Create skills taxonomy JSON | Initial skill categories + relationships | P0 |
| Setup .gitignore, README | Project documentation | P1 |

**Deliverable:** Empty but runnable project skeleton

---

### Phase 2: ML Pipeline & NLP Engine (Day 3-7)

| Task | Details | Priority |
|------|---------|----------|
| Resume parser (PDF) | PyPDF2 text extraction | P0 |
| Resume parser (DOCX) | python-docx text extraction | P0 |
| SpaCy NER pipeline | Custom entity recognition for skills | P0 |
| Skill extraction & normalization | Map variations to canonical names | P0 |
| Section classifier | Identify experience/education/skills sections | P0 |
| Sentence-BERT embedding generation | Load model, generate embeddings | P0 |
| Cosine similarity matching | Multi-dimensional scoring | P0 |
| Knowledge graph builder | NetworkX graph from taxonomy | P1 |
| Graph proximity scoring | Boost partial matches via graph | P1 |
| Explanation generator | Natural language match reasoning | P1 |

**Deliverable:** Working ML pipeline that can parse resumes and compute match scores via CLI

---

### Phase 3: Backend API (Day 8-11)

| Task | Details | Priority |
|------|---------|----------|
| FastAPI app structure | Routers, services, models | P0 |
| POST /api/resume/upload | File upload + parsing endpoint | P0 |
| GET /api/resume/{id} | Retrieve parsed resume | P0 |
| POST /api/job/create | Create job entry | P0 |
| POST /api/match/single | Single match endpoint | P0 |
| POST /api/match/batch | Batch matching endpoint | P1 |
| GET /api/match/{id}/explain | Detailed explanation | P1 |
| GET /api/graph/skills | Full graph data | P1 |
| GET /api/stats/dashboard | Aggregate statistics | P2 |
| Error handling middleware | Consistent error responses | P0 |
| CORS configuration | Allow frontend origin | P0 |
| Input validation | File type, size, format checks | P0 |

**Deliverable:** Fully functional REST API testable via Swagger UI

---

### Phase 4: Frontend Development (Day 12-17)

| Task | Details | Priority |
|------|---------|----------|
| Layout & Navigation | Navbar, routing, theme toggle | P0 |
| Landing/Dashboard page | Hero, stats cards, recent matches | P0 |
| Resume upload component | Drag-drop zone, file preview | P0 |
| Parsed resume display | Structured card with skill tags | P0 |
| Job description input | Textarea with skill highlighting | P0 |
| Match results page | Score gauge, breakdown, explanation | P0 |
| Skills radar chart | Multi-axis comparison (Recharts) | P1 |
| Knowledge graph page | Force-directed graph (react-force-graph) | P1 |
| Batch mode page | Multi-upload, ranked table | P1 |
| Dark/Light theme | Full theme system | P1 |
| Loading states & animations | Skeleton loaders, score animation | P2 |
| Export functionality | CSV download for batch results | P2 |

**Deliverable:** Complete, polished frontend connected to backend

---

### Phase 5: Integration & Polish (Day 18-21)

| Task | Details | Priority |
|------|---------|----------|
| Frontend-Backend integration | Connect all API calls | P0 |
| End-to-end testing | Full flow: upload → match → results | P0 |
| Performance optimization | Lazy loading, caching | P1 |
| Error boundary implementation | Graceful error handling in UI | P1 |
| Responsive design testing | Mobile/tablet breakpoints | P1 |
| Accessibility audit | Keyboard nav, screen reader, contrast | P1 |
| Animation polish | Micro-interactions, transitions | P2 |
| Edge case handling | Empty states, large files, no skills | P1 |

**Deliverable:** Production-quality integrated application

---

### Phase 6: Documentation & Portfolio (Day 22-25)

| Task | Details | Priority |
|------|---------|----------|
| README.md (comprehensive) | Setup, features, screenshots, architecture | P0 |
| Demo GIF/video | Screen recording of key flows | P0 |
| Architecture diagram | Clean SVG/PNG for README | P1 |
| Code comments & docstrings | All public functions documented | P1 |
| Sample data | Include sample resumes + JDs for demo | P0 |
| GitHub repo setup | Topics, description, license | P0 |
| Performance benchmarks | Document speed/accuracy metrics | P2 |

**Deliverable:** Portfolio-ready GitHub repository

---

## 3. File Structure

```
JobMatchAI/
├── backend/
│   ├── main.py                 # FastAPI app entry
│   ├── requirements.txt
│   ├── routers/
│   │   ├── resume.py           # Resume endpoints
│   │   ├── job.py              # Job endpoints
│   │   ├── match.py            # Match endpoints
│   │   └── graph.py            # Graph endpoints
│   ├── services/
│   │   ├── parser.py           # Resume parsing logic
│   │   ├── nlp_pipeline.py     # SpaCy NER + skill extraction
│   │   ├── embedding.py        # Sentence-BERT operations
│   │   ├── matcher.py          # Matching algorithm
│   │   ├── explainer.py        # Explanation generation
│   │   └── graph_service.py    # Knowledge graph operations
│   ├── models/
│   │   ├── database.py         # SQLite connection + setup
│   │   └── schemas.py          # Pydantic models
│   ├── data/
│   │   ├── skills_taxonomy.json
│   │   └── sample_resumes/
│   └── tests/
│       ├── test_parser.py
│       ├── test_matcher.py
│       └── test_api.py
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── components/
│   │   │   ├── ScoreGauge.jsx
│   │   │   ├── SkillTag.jsx
│   │   │   ├── FileDropzone.jsx
│   │   │   ├── RadarChart.jsx
│   │   │   ├── ForceGraph.jsx
│   │   │   ├── ExplanationCard.jsx
│   │   │   └── ThemeToggle.jsx
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Match.jsx
│   │   │   ├── Results.jsx
│   │   │   ├── SkillsGraph.jsx
│   │   │   └── BatchMode.jsx
│   │   ├── hooks/
│   │   │   └── useApi.js
│   │   ├── utils/
│   │   │   └── api.js
│   │   └── styles/
│   │       └── globals.css
│   └── public/
├── data/
│   ├── uploads/
│   ├── database/
│   ├── models/
│   └── exports/
├── docs/
│   ├── PRD.md
│   ├── TRD.md
│   ├── APP_FLOW.md
│   ├── UI_UX_DESIGN_BRIEF.md
│   ├── BACKEND_SCHEMA.md
│   └── IMPLEMENTATION_PLAN.md
├── README.md
├── .gitignore
└── LICENSE
```

---

## 4. Development Commands

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python -m spacy download en_core_web_sm
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev

# Testing
cd backend
pytest tests/ -v

# Full app (both terminals)
# Terminal 1: Backend on :8000
# Terminal 2: Frontend on :5173
```

---

## 5. Risk Mitigation

| Risk | Impact | Mitigation |
|------|--------|-----------|
| Model too slow on CPU | Poor UX | Use MiniLM (smaller, faster) as default |
| Resume parsing failures | Broken flow | Fallback to raw text + manual skill input |
| Skills taxonomy incomplete | Poor matches | Allow user to add custom skills |
| Large file uploads | Memory issues | Enforce 5MB limit, stream processing |
| SpaCy model download | Setup friction | Include in setup script, document clearly |

---

## 6. Definition of Done

A feature is "done" when:
- [ ] Code is written and follows project conventions
- [ ] Unit tests pass (backend)
- [ ] UI is responsive across breakpoints
- [ ] Error states are handled gracefully
- [ ] Loading states are implemented
- [ ] Accessibility basics are met (keyboard nav, labels)
- [ ] Code is documented (docstrings/comments)
