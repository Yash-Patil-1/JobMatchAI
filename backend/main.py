"""
JobMatchAI — AI-Powered Resume-Job Matching Engine
Main FastAPI application entry point.

Author: Yash Patil
No AI APIs. No cloud. 100% local inference.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from routers import resume, job, match, graph, stats
from models.database import init_db
from services.embedding import EmbeddingService
from services.nlp_pipeline import NLPPipeline


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load ML models on startup, cleanup on shutdown."""
    print("🚀 Loading ML models (first run downloads ~90MB)...")
    app.state.embedding_service = EmbeddingService()
    app.state.nlp_pipeline = NLPPipeline()
    print("✅ Models loaded. Ready to match!")
    
    # Initialize database
    await init_db()
    print("✅ Database initialized.")
    
    yield
    
    # Cleanup
    print("👋 Shutting down JobMatchAI.")


app = FastAPI(
    title="JobMatchAI",
    description="AI-Powered Resume-Job Matching Engine. No APIs. No cloud. 100% local.",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS — allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(resume.router, prefix="/api/resume", tags=["Resume"])
app.include_router(job.router, prefix="/api/jobs", tags=["Jobs"])
app.include_router(match.router, prefix="/api/match", tags=["Matching"])
app.include_router(graph.router, prefix="/api/graph", tags=["Skills Graph"])
app.include_router(stats.router, prefix="/api/stats", tags=["Statistics"])


@app.get("/")
async def root():
    return {
        "name": "JobMatchAI",
        "version": "1.0.0",
        "status": "running",
        "author": "Yash Patil",
        "description": "AI-Powered Resume-Job Matching. No APIs. No cloud. 100% local.",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
