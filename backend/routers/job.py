"""
Job scraping and management endpoints.
Scrapes real jobs from LinkedIn, Indeed, Glassdoor — no APIs.
"""

import uuid
import json
from fastapi import APIRouter, HTTPException, Request
from models.schemas import JobScrapeRequest, JobCreate, JobResponse
from models.database import get_connection
from services.job_scraper import JobScraperService

router = APIRouter()
scraper = JobScraperService()


@router.post("/scrape")
async def scrape_jobs(request: Request, body: JobScrapeRequest):
    """
    Scrape live job postings from the internet.
    No API keys needed — uses JobSpy (open-source scraper).
    """
    nlp_pipeline = request.app.state.nlp_pipeline
    embedding_service = request.app.state.embedding_service

    # Scrape jobs
    raw_jobs = scraper.scrape(
        search_term=body.search_term,
        location=body.location,
        results_wanted=body.results_wanted,
        site_name=body.site_name,
    )

    if not raw_jobs:
        return {"jobs": [], "total": 0, "message": "No jobs found. Try different keywords or location."}

    # Process and store each job
    conn = get_connection()
    stored_jobs = []

    for raw_job in raw_jobs:
        job_id = str(uuid.uuid4())
        description = raw_job.get("description") or ""

        # Extract skills from job description
        required_skills, preferred_skills = nlp_pipeline.extract_job_skills(description)

        # Generate embedding
        embedding = embedding_service.encode(description)

        # Store in database
        conn.execute(
            """INSERT OR IGNORE INTO jobs 
               (id, title, description, company, location, url, source,
                required_skills, preferred_skills, embedding, parsed_data)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                job_id,
                raw_job.get("title"),
                description,
                raw_job.get("company"),
                raw_job.get("location"),
                raw_job.get("url"),
                raw_job.get("source"),
                json.dumps(required_skills),
                json.dumps(preferred_skills),
                embedding.tobytes(),
                json.dumps(raw_job),
            )
        )

        stored_jobs.append({
            "id": job_id,
            "title": raw_job.get("title"),
            "company": raw_job.get("company"),
            "location": raw_job.get("location"),
            "url": raw_job.get("url"),
            "source": raw_job.get("source"),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "description_preview": description[:200] + "..." if len(description) > 200 else description,
        })

    conn.commit()
    conn.close()

    return {
        "jobs": stored_jobs,
        "total": len(stored_jobs),
        "message": f"Found {len(stored_jobs)} jobs from {', '.join(body.site_name)}.",
    }


@router.post("/create", response_model=JobResponse)
async def create_job(request: Request, body: JobCreate):
    """Manually create a job description entry."""
    nlp_pipeline = request.app.state.nlp_pipeline
    embedding_service = request.app.state.embedding_service

    job_id = str(uuid.uuid4())
    required_skills, preferred_skills = nlp_pipeline.extract_job_skills(body.description)
    embedding = embedding_service.encode(body.description)

    conn = get_connection()
    conn.execute(
        """INSERT INTO jobs (id, title, description, required_skills, preferred_skills, embedding, parsed_data)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (
            job_id,
            body.title,
            body.description,
            json.dumps(required_skills),
            json.dumps(preferred_skills),
            embedding.tobytes(),
            json.dumps({"title": body.title, "description": body.description}),
        )
    )
    conn.commit()

    row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    conn.close()

    return JobResponse(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        company=row["company"],
        location=row["location"],
        url=row["url"],
        source=row["source"],
        required_skills=json.loads(row["required_skills"]),
        preferred_skills=json.loads(row["preferred_skills"]),
        experience_level=row["experience_level"],
        created_at=row["created_at"],
    )


@router.get("/cached")
async def get_cached_jobs(limit: int = 50):
    """Get previously scraped/stored jobs."""
    conn = get_connection()
    rows = conn.execute(
        """SELECT id, title, company, location, url, source, required_skills, 
                  preferred_skills, created_at 
           FROM jobs ORDER BY created_at DESC LIMIT ?""",
        (limit,)
    ).fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "title": row["title"],
            "company": row["company"],
            "location": row["location"],
            "url": row["url"],
            "source": row["source"],
            "required_skills": json.loads(row["required_skills"]),
            "preferred_skills": json.loads(row["preferred_skills"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]


@router.get("/{job_id}")
async def get_job(job_id: str):
    """Get a specific job by ID."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Job not found.")

    return {
        "id": row["id"],
        "title": row["title"],
        "description": row["description"],
        "company": row["company"],
        "location": row["location"],
        "url": row["url"],
        "source": row["source"],
        "required_skills": json.loads(row["required_skills"]),
        "preferred_skills": json.loads(row["preferred_skills"]),
        "created_at": row["created_at"],
    }
