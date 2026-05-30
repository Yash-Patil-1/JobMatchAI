"""
Resume upload and parsing endpoints.
"""

import uuid
import json
from fastapi import APIRouter, UploadFile, File, HTTPException, Request
from models.schemas import ResumeResponse
from models.database import get_connection
from services.parser import parse_resume_file

router = APIRouter()

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
ALLOWED_TYPES = {".pdf", ".docx"}


@router.post("/upload", response_model=ResumeResponse)
async def upload_resume(request: Request, file: UploadFile = File(...)):
    """Upload and parse a resume (PDF or DOCX)."""
    # Validate file type
    filename = file.filename or "unknown"
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail=f"Unsupported format: {ext}. Use PDF or DOCX.")

    # Read file
    file_bytes = await file.read()
    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large. Max 5MB.")

    # Parse raw text
    try:
        raw_text = parse_resume_file(file_bytes, filename)
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Failed to parse file: {str(e)}")

    if not raw_text or len(raw_text.strip()) < 50:
        raise HTTPException(status_code=422, detail="Could not extract meaningful text from file.")

    # NLP extraction
    nlp_pipeline = request.app.state.nlp_pipeline
    parsed = nlp_pipeline.parse_resume(raw_text)

    # Generate embedding
    embedding_service = request.app.state.embedding_service
    embedding = embedding_service.encode(raw_text)

    # Store in database
    resume_id = str(uuid.uuid4())
    file_type = ext.lstrip(".")

    conn = get_connection()
    conn.execute(
        """INSERT INTO resumes (id, filename, file_type, raw_text, parsed_data, embedding,
           skills, experience, education, certifications, name, email)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            resume_id,
            filename,
            file_type,
            raw_text,
            json.dumps(parsed),
            embedding.tobytes(),
            json.dumps(parsed["skills"]),
            json.dumps(parsed["experience"]),
            json.dumps(parsed["education"]),
            json.dumps(parsed["certifications"]),
            parsed.get("name"),
            parsed.get("email"),
        )
    )
    conn.commit()

    # Fetch and return
    row = conn.execute("SELECT * FROM resumes WHERE id = ?", (resume_id,)).fetchone()
    conn.close()

    return ResumeResponse(
        id=row["id"],
        filename=row["filename"],
        name=row["name"],
        email=row["email"],
        skills=json.loads(row["skills"]),
        experience=json.loads(row["experience"]),
        education=json.loads(row["education"]),
        certifications=json.loads(row["certifications"]),
        created_at=row["created_at"],
    )


@router.get("/{resume_id}", response_model=ResumeResponse)
async def get_resume(resume_id: str):
    """Get a parsed resume by ID."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM resumes WHERE id = ?", (resume_id,)).fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Resume not found.")

    return ResumeResponse(
        id=row["id"],
        filename=row["filename"],
        name=row["name"],
        email=row["email"],
        skills=json.loads(row["skills"]),
        experience=json.loads(row["experience"]),
        education=json.loads(row["education"]),
        certifications=json.loads(row["certifications"]),
        created_at=row["created_at"],
    )


@router.get("/")
async def list_resumes():
    """List all uploaded resumes."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, filename, name, email, skills, created_at FROM resumes ORDER BY created_at DESC"
    ).fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "filename": row["filename"],
            "name": row["name"],
            "email": row["email"],
            "skills": json.loads(row["skills"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]
