# 🎯 JobMatchAI — AI-Powered Resume-Job Matching Engine

> **Semantic resume-job matching with explainable AI. No APIs. No cloud. 100% local.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?logo=fastapi)
![Tests](https://img.shields.io/badge/Tests-25%20passing-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

---

## What is this?

JobMatchAI is a production-ready platform that:
1. **Scrapes real job postings** from LinkedIn, Indeed, Glassdoor (no API keys needed)
2. **Parses your resume** using NLP (SpaCy) to extract skills, experience, education
3. **Semantically matches** your resume against jobs using Sentence-BERT embeddings
4. **Explains every score** — shows exactly which skills matched, what's missing, and why

**Zero cost. Zero API keys. Clone → Install → Run.**

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📄 Resume Parsing | Upload PDF/DOCX → auto-extract skills, experience, education |
| 🔍 Live Job Scraping | Scrapes LinkedIn, Indeed, Glassdoor in real-time (JobSpy) |
| 🧠 Semantic Matching | Sentence-BERT understands context, not just keywords |
| 📊 Explainable Scores | See exactly why you matched (or didn't) |
| 🕸️ Skills Knowledge Graph | 190+ skills with relationship mapping |
| 📈 Multi-dimensional Scoring | Skills + Experience + Education + Graph Bonus |
| 🌙 Dark/Light Mode | Modern, responsive UI with animations |
| 🚀 Zero Dependencies | No APIs, no cloud, no Docker — runs anywhere |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│     Frontend (React + Vite + Tailwind)  │
│     Dashboard | Match | Jobs | Graph    │
└──────────────────┬──────────────────────┘
                   │ REST API
┌──────────────────▼──────────────────────┐
│         Backend (FastAPI + Python)       │
│  ┌────────┐ ┌────────┐ ┌────────────┐  │
│  │ Resume │ │  Match │ │ Job Scraper│  │
│  │ Parser │ │ Engine │ │  (JobSpy)  │  │
│  └────────┘ └────────┘ └────────────┘  │
│  ┌────────────────┐ ┌────────────────┐  │
│  │ Sentence-BERT  │ │ Skills Graph   │  │
│  │ (Local, 384d)  │ │ (NetworkX)     │  │
│  └────────────────┘ └────────────────┘  │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│        Data Layer (SQLite + JSON)        │
└──────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### One-command setup:
```bash
git clone https://github.com/Yash-Patil-1/JobMatchAI.git
cd JobMatchAI
chmod +x setup.sh && ./setup.sh
```

### Manual setup:

**Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
uvicorn main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` — done!

---

## 🧪 Testing

```bash
cd backend
./venv/bin/pytest tests/ -v
```

**25 tests passing** — covers NLP pipeline, skill normalization, embedding service, matching engine, and knowledge graph.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/resume/upload` | Upload & parse resume (PDF/DOCX) |
| POST | `/api/jobs/scrape` | Scrape live jobs by title + location |
| POST | `/api/match/single` | Match resume against a job |
| POST | `/api/match/batch` | Match resume against multiple jobs |
| GET | `/api/graph/skills` | Get full skills knowledge graph |
| GET | `/api/graph/skills/{name}` | Get related skills |
| GET | `/api/stats/dashboard` | Dashboard statistics |

Full Swagger docs at: `http://localhost:8000/docs`

---

## 🔒 Privacy & Cost

| Question | Answer |
|----------|--------|
| API keys needed? | **No** |
| Cloud services? | **No** |
| Data sent externally? | **No** — all processing is local |
| Cost to run? | **$0** — forever |
| GPU required? | **No** — runs on CPU |
| Internet needed? | Only for job scraping (optional) |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18, Vite 5, TailwindCSS 3, Recharts, Framer Motion |
| Backend | FastAPI, Python 3.10+, Uvicorn, Pydantic |
| NLP | SpaCy (en_core_web_sm), Sentence-Transformers (all-MiniLM-L6-v2) |
| Scraping | JobSpy (LinkedIn, Indeed, Glassdoor, Google, ZipRecruiter) |
| Database | SQLite |
| Graph | NetworkX (190+ skills, 156 edges, 9 categories) |

---

## 📊 Performance

| Metric | Result |
|--------|--------|
| Resume parsing | ~1.5s |
| Single match | ~0.8s |
| Batch match (10 jobs) | ~5s |
| Model cold start | ~8s |
| Semantic accuracy | 0.69 (related) vs 0.27 (unrelated) |

---

## 🗂️ Project Structure

```
JobMatchAI/
├── backend/
│   ├── main.py              # FastAPI entry point
│   ├── routers/             # API endpoints
│   ├── services/            # ML pipeline, matching, scraping
│   ├── models/              # Database + Pydantic schemas
│   ├── data/                # Skills taxonomy + samples
│   └── tests/               # 25 passing tests
├── frontend/
│   ├── src/pages/           # Dashboard, Match, Results, Jobs, Graph
│   ├── src/components/      # ScoreGauge, SkillTag, RadarChart, etc.
│   └── src/utils/           # API client
├── docs/                    # PRD, TRD, Design Brief, Schema
├── setup.sh                 # One-command setup
└── README.md
```

---

## 👤 Author

**Yash Patil**  
B.Tech IT | CEH (Certified Ethical Hacker)  
📍 Thane, Maharashtra  
🌐 [yashpatil.online](https://www.yashpatil.online/)  
🐙 [GitHub](https://github.com/Yash-Patil-1)  
📧 yashpatil7714@gmail.com

---

## 📄 License

MIT License — use it however you want.
