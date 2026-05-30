# Application Flow
## JobMatchAI — AI-Powered Resume-Job Matching Engine

---

## 1. User Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        LANDING PAGE                              │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────┐     │
│  │ Upload      │    │ Paste Job   │    │ View Skills     │     │
│  │ Resume      │    │ Description │    │ Graph           │     │
│  └──────┬──────┘    └──────┬──────┘    └────────┬────────┘     │
└─────────┼──────────────────┼────────────────────┼───────────────┘
          │                  │                    │
          ▼                  ▼                    ▼
┌──────────────┐   ┌──────────────┐    ┌──────────────────┐
│ RESUME       │   │ JOB INPUT    │    │ KNOWLEDGE GRAPH  │
│ PARSER VIEW  │   │ VIEW         │    │ EXPLORER         │
│              │   │              │    │                  │
│ • Drag/Drop  │   │ • Text area  │    │ • Interactive    │
│ • Preview    │   │ • Auto-parse │    │   force graph    │
│ • Edit tags  │   │ • Skill tags │    │ • Search skills  │
│ • Confirm    │   │ • Save       │    │ • Relationships  │
└──────┬───────┘   └──────┬───────┘    └──────────────────┘
       │                  │
       └────────┬─────────┘
                │
                ▼
┌───────────────────────────────────────┐
│          MATCHING ENGINE              │
│                                       │
│  • Generates embeddings               │
│  • Computes similarity scores         │
│  • Applies knowledge graph boost      │
│  • Produces explanations              │
│                                       │
└───────────────────┬───────────────────┘
                    │
                    ▼
┌───────────────────────────────────────────────────────────┐
│                    RESULTS DASHBOARD                        │
│                                                            │
│  ┌────────────┐  ┌────────────┐  ┌─────────────────┐     │
│  │ Match      │  │ Skills     │  │ Explanation     │     │
│  │ Score Gauge│  │ Radar Chart│  │ Panel           │     │
│  └────────────┘  └────────────┘  └─────────────────┘     │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │ Detailed Breakdown                                  │   │
│  │ • Matched Skills (green tags)                       │   │
│  │ • Missing Skills (red tags)                         │   │
│  │ • Bonus Skills (blue tags)                          │   │
│  │ • Experience Gap Analysis                           │   │
│  │ • Improvement Suggestions                           │   │
│  └────────────────────────────────────────────────────┘   │
│                                                            │
│  ┌──────────────┐  ┌──────────────┐                       │
│  │ Export CSV   │  │ New Match    │                       │
│  └──────────────┘  └──────────────┘                       │
└───────────────────────────────────────────────────────────┘
```

---

## 2. Detailed Flow Steps

### Flow 1: Single Resume Match

```
Step 1: User lands on homepage
    → Sees hero section with two CTAs: "Upload Resume" | "Explore Skills Graph"

Step 2: User uploads resume (PDF/DOCX)
    → File is sent to POST /api/resume/upload
    → Backend parses file → extracts entities
    → Returns structured resume data
    → Frontend displays parsed resume card with editable skill tags

Step 3: User inputs job description
    → Pastes JD text into textarea
    → Frontend auto-highlights detected skills in real-time
    → User clicks "Match"

Step 4: Matching computation
    → POST /api/match/single with resume_id + job_description
    → Backend generates embeddings for both
    → Computes multi-dimensional similarity
    → Applies knowledge graph proximity boost
    → Generates natural language explanation
    → Returns match result

Step 5: Results displayed
    → Animated score gauge fills to match percentage
    → Skills radar chart shows dimension breakdown
    → Explanation panel shows reasoning
    → Matched/Missing/Bonus skills shown as colored tags
    → User can export or start new match
```

### Flow 2: Batch Matching (Recruiter Mode)

```
Step 1: User selects "Batch Mode" tab
Step 2: Uploads multiple resumes (drag & drop zone)
Step 3: Inputs single job description
Step 4: Clicks "Rank Candidates"
Step 5: Results show ranked table:
    → Candidate name | Score | Top Skills | Gaps
    → Click any row to expand full explanation
Step 6: Export full results as CSV
```

### Flow 3: Skills Graph Explorer

```
Step 1: User navigates to "Skills Graph" page
Step 2: Interactive force-directed graph loads
    → Nodes = skills, Edges = relationships
    → Node size = frequency in dataset
    → Edge thickness = relationship strength
Step 3: User can:
    → Search for a skill → graph centers on it
    → Click a node → see related skills panel
    → Zoom/pan/drag nodes
    → Filter by category (Programming, ML, Data, etc.)
```

---

## 3. Data Flow

```
Resume (PDF/DOCX)
    │
    ▼
┌─────────────────┐
│ File Parser     │ → Raw text extraction
│ (PyPDF2/docx)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ NLP Pipeline    │ → Entity extraction (SpaCy + custom)
│ (SpaCy NER)    │ → Skill normalization
└────────┬────────┘ → Section classification
         │
         ▼
┌─────────────────┐
│ Embedding Gen   │ → 384/768-dim vector
│ (Sentence-BERT) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Matching Engine │ → Cosine similarity
│                 │ → Graph proximity boost
│                 │ → Weighted composite score
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Explainer       │ → Natural language reasoning
│                 │ → Dimension breakdown
│                 │ → Actionable suggestions
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Response/UI     │ → JSON API response
│                 │ → Dashboard visualization
└─────────────────┘
```

---

## 4. State Management (Frontend)

```
AppState
├── resume: { parsed data, file info, status }
├── job: { description text, extracted skills, status }
├── match: { score, breakdown, explanation, status }
├── graph: { nodes, edges, selected node, filters }
├── batch: { resumes[], results[], export status }
└── ui: { theme, active tab, loading states }
```

---

## 5. Error Handling Flow

| Scenario | User Sees | System Does |
|----------|-----------|-------------|
| Invalid file type | "Please upload PDF or DOCX" | Reject at frontend |
| File too large (>5MB) | "File exceeds 5MB limit" | Reject at frontend |
| Parse failure | "Could not parse resume. Try a different format" | Log error, show retry |
| Model not loaded | Loading spinner + "Warming up AI..." | Auto-retry after model loads |
| Empty JD input | "Please enter a job description" | Disable match button |
| No skills found | "No skills detected. Try adding manually" | Show manual tag input |
