# Backend Schema
## JobMatchAI — AI-Powered Resume-Job Matching Engine

---

## 1. Database Schema (SQLite)

### 1.1 Entity Relationship Diagram

```
┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│   resumes    │       │   matches    │       │    jobs      │
├──────────────┤       ├──────────────┤       ├──────────────┤
│ id (PK)      │◄──────│ resume_id(FK)│       │ id (PK)      │
│ filename     │       │ job_id (FK)  │──────►│ title        │
│ raw_text     │       │ overall_score│       │ description  │
│ parsed_data  │       │ skills_score │       │ required_skills│
│ embedding    │       │ exp_score    │       │ experience_lvl│
│ skills       │       │ edu_score    │       │ embedding    │
│ experience   │       │ explanation  │       │ parsed_data  │
│ education    │       │ matched_skills│      │ created_at   │
│ created_at   │       │ missing_skills│      └──────────────┘
└──────────────┘       │ bonus_skills │
                       │ created_at   │
                       └──────────────┘

┌──────────────────┐
│  skills_graph    │
├──────────────────┤
│ id (PK)          │
│ skill_name       │
│ category         │
│ related_skills   │
│ frequency        │
└──────────────────┘
```

### 1.2 Table Definitions

#### `resumes`
```sql
CREATE TABLE resumes (
    id TEXT PRIMARY KEY,
    filename TEXT NOT NULL,
    file_type TEXT NOT NULL CHECK(file_type IN ('pdf', 'docx')),
    raw_text TEXT NOT NULL,
    parsed_data JSON NOT NULL,
    embedding BLOB,
    skills JSON NOT NULL DEFAULT '[]',
    experience JSON NOT NULL DEFAULT '[]',
    education JSON NOT NULL DEFAULT '[]',
    certifications JSON NOT NULL DEFAULT '[]',
    name TEXT,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### `jobs`
```sql
CREATE TABLE jobs (
    id TEXT PRIMARY KEY,
    title TEXT,
    description TEXT NOT NULL,
    required_skills JSON NOT NULL DEFAULT '[]',
    preferred_skills JSON NOT NULL DEFAULT '[]',
    experience_level TEXT,
    education_requirement TEXT,
    embedding BLOB,
    parsed_data JSON NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### `matches`
```sql
CREATE TABLE matches (
    id TEXT PRIMARY KEY,
    resume_id TEXT NOT NULL,
    job_id TEXT NOT NULL,
    overall_score REAL NOT NULL,
    skills_score REAL NOT NULL,
    experience_score REAL NOT NULL,
    education_score REAL NOT NULL,
    graph_bonus REAL DEFAULT 0.0,
    matched_skills JSON NOT NULL DEFAULT '[]',
    missing_skills JSON NOT NULL DEFAULT '[]',
    bonus_skills JSON NOT NULL DEFAULT '[]',
    explanation TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (resume_id) REFERENCES resumes(id),
    FOREIGN KEY (job_id) REFERENCES jobs(id)
);
```

#### `skills_graph`
```sql
CREATE TABLE skills_graph (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    skill_name TEXT UNIQUE NOT NULL,
    category TEXT NOT NULL,
    related_skills JSON NOT NULL DEFAULT '[]',
    frequency INTEGER DEFAULT 0,
    embedding BLOB
);
```

---

## 2. Data Models (Pydantic)

### 2.1 Resume Models

```python
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Experience(BaseModel):
    title: str
    company: Optional[str] = None
    duration: Optional[str] = None
    description: Optional[str] = None

class Education(BaseModel):
    degree: str
    institution: Optional[str] = None
    year: Optional[int] = None
    field: Optional[str] = None

class ResumeCreate(BaseModel):
    # Created from file upload - no body needed
    pass

class ResumeResponse(BaseModel):
    id: str
    filename: str
    name: Optional[str] = None
    email: Optional[str] = None
    skills: list[str]
    experience: list[Experience]
    education: list[Education]
    certifications: list[str]
    created_at: datetime

class ResumeParsed(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: list[str]
    experience: list[Experience]
    education: list[Education]
    certifications: list[str]
    summary: Optional[str] = None
```

### 2.2 Job Models

```python
class JobCreate(BaseModel):
    title: Optional[str] = None
    description: str
    
class JobResponse(BaseModel):
    id: str
    title: Optional[str] = None
    description: str
    required_skills: list[str]
    preferred_skills: list[str]
    experience_level: Optional[str] = None
    created_at: datetime
```

### 2.3 Match Models

```python
class MatchRequest(BaseModel):
    resume_id: str
    job_description: str

class BatchMatchRequest(BaseModel):
    resume_ids: list[str]
    job_description: str

class MatchBreakdown(BaseModel):
    skills_score: float
    experience_score: float
    education_score: float
    graph_bonus: float

class MatchResponse(BaseModel):
    id: str
    overall_score: float
    breakdown: MatchBreakdown
    matched_skills: list[str]
    missing_skills: list[str]
    bonus_skills: list[str]
    explanation: str
    created_at: datetime

class BatchMatchResponse(BaseModel):
    job_id: str
    results: list[MatchResponse]
    total_candidates: int
```

### 2.4 Graph Models

```python
class SkillNode(BaseModel):
    id: str
    name: str
    category: str
    frequency: int
    
class SkillEdge(BaseModel):
    source: str
    target: str
    weight: float

class SkillGraphResponse(BaseModel):
    nodes: list[SkillNode]
    edges: list[SkillEdge]
    total_skills: int
    categories: list[str]
```

---

## 3. Skills Taxonomy Structure

```json
{
  "categories": {
    "programming_languages": {
      "skills": ["Python", "JavaScript", "Java", "C++", "R", "Go", "Rust"],
      "relationships": {
        "Python": ["Pandas", "NumPy", "Scikit-learn", "TensorFlow", "PyTorch", "Flask", "FastAPI"],
        "JavaScript": ["React", "Node.js", "TypeScript", "Vue.js", "Angular"]
      }
    },
    "machine_learning": {
      "skills": ["Supervised Learning", "Unsupervised Learning", "Deep Learning", "NLP", "Computer Vision"],
      "relationships": {
        "Deep Learning": ["CNN", "RNN", "LSTM", "Transformer", "GAN", "Autoencoder"],
        "NLP": ["BERT", "GPT", "SpaCy", "NLTK", "Sentiment Analysis", "NER"]
      }
    },
    "data_engineering": {
      "skills": ["SQL", "ETL", "Data Pipelines", "Spark", "Kafka", "Airflow"],
      "relationships": {
        "SQL": ["PostgreSQL", "MySQL", "SQLite", "MongoDB"],
        "Spark": ["PySpark", "Spark SQL", "Spark Streaming"]
      }
    },
    "tools_platforms": {
      "skills": ["Git", "Linux", "Jupyter", "VS Code", "Tableau", "Power BI"],
      "relationships": {
        "Git": ["GitHub", "GitLab", "CI/CD"],
        "Tableau": ["Data Visualization", "Dashboard Design"]
      }
    }
  }
}
```

---

## 4. File Storage Structure

```
data/
├── uploads/           # Uploaded resume files
│   ├── {uuid}.pdf
│   └── {uuid}.docx
├── models/            # Cached ML models
│   └── sentence-transformers/
├── database/
│   └── jobmatchai.db  # SQLite database
├── skills/
│   ├── taxonomy.json   # Skills taxonomy
│   └── graph.json      # Pre-built graph data
└── exports/
    └── {uuid}.csv      # Exported batch results
```

---

## 5. Embedding Storage Strategy

- Embeddings stored as BLOB in SQLite (serialized numpy arrays)
- On application start, frequently used embeddings loaded into memory
- Cache layer using Python dict for session-level caching
- Model loaded once at startup, kept in memory for inference

```python
# Embedding serialization
import numpy as np
import pickle

def serialize_embedding(embedding: np.ndarray) -> bytes:
    return pickle.dumps(embedding)

def deserialize_embedding(blob: bytes) -> np.ndarray:
    return pickle.loads(blob)
```

---

## 6. API Error Response Schema

```python
class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
    code: str  # e.g., "PARSE_FAILED", "FILE_TOO_LARGE"
    timestamp: datetime
```

Standard HTTP status codes:
- 200: Success
- 201: Created (resume/job)
- 400: Bad request (invalid input)
- 404: Not found (resume/job/match ID)
- 413: File too large
- 422: Unprocessable (parse failure)
- 500: Internal server error
