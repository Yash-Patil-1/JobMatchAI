"""
Matching endpoints — compute similarity between resumes and jobs.
"""

import uuid
import json
import numpy as np
from fastapi import APIRouter, HTTPException, Request
from models.schemas import MatchRequest, BatchMatchRequest, MatchResponse, MatchBreakdown
from models.database import get_connection
from services.matcher import MatcherService
from services.graph_service import GraphService

router = APIRouter()


def _get_matcher(request: Request) -> MatcherService:
    """Get matcher service with dependencies."""
    graph_service = GraphService()
    return MatcherService(
        embedding_service=request.app.state.embedding_service,
        graph_service=graph_service,
    )


@router.post("/single", response_model=MatchResponse)
async def match_single(request: Request, body: MatchRequest):
    """Match a resume against a specific job."""
    conn = get_connection()

    # Get resume
    resume_row = conn.execute("SELECT * FROM resumes WHERE id = ?", (body.resume_id,)).fetchone()
    if not resume_row:
        conn.close()
        raise HTTPException(status_code=404, detail="Resume not found.")

    # Get job
    job_row = conn.execute("SELECT * FROM jobs WHERE id = ?", (body.job_id,)).fetchone()
    if not job_row:
        conn.close()
        raise HTTPException(status_code=404, detail="Job not found.")

    # Deserialize embeddings
    resume_embedding = np.frombuffer(resume_row["embedding"], dtype=np.float32)
    job_embedding = np.frombuffer(job_row["embedding"], dtype=np.float32)

    # Compute match
    matcher = _get_matcher(request)
    result = matcher.compute_match(
        resume_skills=json.loads(resume_row["skills"]),
        resume_text=resume_row["raw_text"],
        resume_embedding=resume_embedding,
        job_skills=json.loads(job_row["required_skills"]),
        job_text=job_row["description"],
        job_embedding=job_embedding,
        resume_experience=json.loads(resume_row["experience"]),
        resume_education=json.loads(resume_row["education"]),
        job_experience_level=job_row["experience_level"],
    )

    # Store match result
    match_id = str(uuid.uuid4())
    conn.execute(
        """INSERT INTO matches (id, resume_id, job_id, overall_score, skills_score,
           experience_score, education_score, graph_bonus, matched_skills,
           missing_skills, bonus_skills, explanation)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            match_id,
            body.resume_id,
            body.job_id,
            result["overall_score"],
            result["breakdown"]["skills_score"],
            result["breakdown"]["experience_score"],
            result["breakdown"]["education_score"],
            result["breakdown"]["graph_bonus"],
            json.dumps(result["matched_skills"]),
            json.dumps(result["missing_skills"]),
            json.dumps(result["bonus_skills"]),
            result["explanation"],
        )
    )
    conn.commit()

    row = conn.execute("SELECT created_at FROM matches WHERE id = ?", (match_id,)).fetchone()
    conn.close()

    return MatchResponse(
        id=match_id,
        job_id=body.job_id,
        overall_score=result["overall_score"],
        breakdown=MatchBreakdown(**result["breakdown"]),
        matched_skills=result["matched_skills"],
        missing_skills=result["missing_skills"],
        bonus_skills=result["bonus_skills"],
        explanation=result["explanation"],
        created_at=row["created_at"],
    )


@router.post("/batch")
async def match_batch(request: Request, body: BatchMatchRequest):
    """Match a resume against multiple jobs. Returns ranked results."""
    conn = get_connection()

    # Get resume
    resume_row = conn.execute("SELECT * FROM resumes WHERE id = ?", (body.resume_id,)).fetchone()
    if not resume_row:
        conn.close()
        raise HTTPException(status_code=404, detail="Resume not found.")

    resume_embedding = np.frombuffer(resume_row["embedding"], dtype=np.float32)
    resume_skills = json.loads(resume_row["skills"])
    resume_experience = json.loads(resume_row["experience"])
    resume_education = json.loads(resume_row["education"])

    matcher = _get_matcher(request)
    results = []

    for job_id in body.job_ids:
        job_row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
        if not job_row:
            continue

        job_embedding = np.frombuffer(job_row["embedding"], dtype=np.float32)

        result = matcher.compute_match(
            resume_skills=resume_skills,
            resume_text=resume_row["raw_text"],
            resume_embedding=resume_embedding,
            job_skills=json.loads(job_row["required_skills"]),
            job_text=job_row["description"],
            job_embedding=job_embedding,
            resume_experience=resume_experience,
            resume_education=resume_education,
            job_experience_level=job_row["experience_level"],
        )

        # Store match
        match_id = str(uuid.uuid4())
        conn.execute(
            """INSERT INTO matches (id, resume_id, job_id, overall_score, skills_score,
               experience_score, education_score, graph_bonus, matched_skills,
               missing_skills, bonus_skills, explanation)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                match_id, body.resume_id, job_id,
                result["overall_score"], result["breakdown"]["skills_score"],
                result["breakdown"]["experience_score"], result["breakdown"]["education_score"],
                result["breakdown"]["graph_bonus"],
                json.dumps(result["matched_skills"]), json.dumps(result["missing_skills"]),
                json.dumps(result["bonus_skills"]), result["explanation"],
            )
        )

        results.append({
            "id": match_id,
            "job_id": job_id,
            "job_title": job_row["title"],
            "company": job_row["company"],
            "overall_score": result["overall_score"],
            "breakdown": result["breakdown"],
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"],
            "explanation": result["explanation"],
        })

    conn.commit()
    conn.close()

    # Sort by score descending
    results.sort(key=lambda x: x["overall_score"], reverse=True)

    return {
        "resume_id": body.resume_id,
        "results": results,
        "total_jobs": len(results),
    }


@router.get("/{match_id}/explain")
async def get_match_explanation(match_id: str):
    """Get detailed explanation for a match."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM matches WHERE id = ?", (match_id,)).fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Match not found.")

    return {
        "id": row["id"],
        "resume_id": row["resume_id"],
        "job_id": row["job_id"],
        "overall_score": row["overall_score"],
        "breakdown": {
            "skills_score": row["skills_score"],
            "experience_score": row["experience_score"],
            "education_score": row["education_score"],
            "graph_bonus": row["graph_bonus"],
        },
        "matched_skills": json.loads(row["matched_skills"]),
        "missing_skills": json.loads(row["missing_skills"]),
        "bonus_skills": json.loads(row["bonus_skills"]),
        "explanation": row["explanation"],
        "created_at": row["created_at"],
    }
