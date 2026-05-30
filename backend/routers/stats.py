"""
Dashboard statistics endpoint.
"""

import json
from fastapi import APIRouter
from models.database import get_connection

router = APIRouter()


@router.get("/dashboard")
async def get_dashboard_stats():
    """Get aggregate statistics for the dashboard."""
    conn = get_connection()

    # Count resumes
    resume_count = conn.execute("SELECT COUNT(*) as count FROM resumes").fetchone()["count"]

    # Count jobs
    job_count = conn.execute("SELECT COUNT(*) as count FROM jobs").fetchone()["count"]

    # Count matches
    match_count = conn.execute("SELECT COUNT(*) as count FROM matches").fetchone()["count"]

    # Average match score
    avg_score_row = conn.execute("SELECT AVG(overall_score) as avg FROM matches").fetchone()
    avg_score = round(avg_score_row["avg"] or 0, 4)

    # Top skills (most common across resumes)
    all_skills = []
    rows = conn.execute("SELECT skills FROM resumes").fetchall()
    for row in rows:
        skills = json.loads(row["skills"])
        all_skills.extend(skills)

    skill_freq = {}
    for skill in all_skills:
        skill_freq[skill] = skill_freq.get(skill, 0) + 1

    top_skills = sorted(skill_freq.items(), key=lambda x: x[1], reverse=True)[:10]

    # Recent matches
    recent_matches = conn.execute("""
        SELECT m.id, m.overall_score, m.created_at, r.name as resume_name, j.title as job_title
        FROM matches m
        LEFT JOIN resumes r ON m.resume_id = r.id
        LEFT JOIN jobs j ON m.job_id = j.id
        ORDER BY m.created_at DESC LIMIT 5
    """).fetchall()

    conn.close()

    return {
        "resumes_uploaded": resume_count,
        "jobs_scraped": job_count,
        "matches_computed": match_count,
        "average_score": avg_score,
        "top_skills": [{"skill": s, "count": c} for s, c in top_skills],
        "recent_matches": [
            {
                "id": row["id"],
                "score": row["overall_score"],
                "resume_name": row["resume_name"],
                "job_title": row["job_title"],
                "created_at": row["created_at"],
            }
            for row in recent_matches
        ],
    }
