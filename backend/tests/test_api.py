"""Integration tests for the FastAPI endpoints."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    """Create test client."""
    with TestClient(app) as c:
        yield c


class TestHealthEndpoints:
    def test_root(self, client):
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "JobMatchAI"
        assert data["status"] == "running"

    def test_health(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestGraphEndpoints:
    def test_get_skills_graph(self, client):
        response = client.get("/api/graph/skills")
        assert response.status_code == 200
        data = response.json()
        assert data["total_skills"] > 50
        assert len(data["nodes"]) > 50
        assert len(data["edges"]) > 50

    def test_get_skill_info(self, client):
        response = client.get("/api/graph/skills/Python")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Python"
        assert "Pandas" in data["related"]

    def test_get_unknown_skill(self, client):
        response = client.get("/api/graph/skills/NonExistentSkill123")
        assert response.status_code == 404


class TestJobEndpoints:
    def test_create_job(self, client):
        response = client.post("/api/jobs/create", json={
            "title": "ML Engineer",
            "description": "Looking for ML Engineer with Python, TensorFlow, and NLP experience. Must know deep learning and model deployment."
        })
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "ML Engineer"
        assert "Python" in data["required_skills"]
        assert "TensorFlow" in data["required_skills"]

    def test_create_job_extracts_skills(self, client):
        response = client.post("/api/jobs/create", json={
            "description": "Required: React, Node.js, TypeScript, PostgreSQL. Nice to have: Docker, Kubernetes."
        })
        assert response.status_code == 200
        data = response.json()
        assert len(data["required_skills"]) >= 3

    def test_get_cached_jobs(self, client):
        response = client.get("/api/jobs/cached")
        assert response.status_code == 200
        assert isinstance(response.json(), list)


class TestStatsEndpoints:
    def test_dashboard_stats(self, client):
        response = client.get("/api/stats/dashboard")
        assert response.status_code == 200
        data = response.json()
        assert "resumes_uploaded" in data
        assert "jobs_scraped" in data
        assert "matches_computed" in data
        assert "top_skills" in data


class TestResumeEndpoints:
    def test_upload_invalid_format(self, client):
        """Reject non-PDF/DOCX files."""
        response = client.post(
            "/api/resume/upload",
            files={"file": ("test.txt", b"some text content", "text/plain")}
        )
        assert response.status_code == 400

    def test_upload_empty_file(self, client):
        """Reject empty files."""
        response = client.post(
            "/api/resume/upload",
            files={"file": ("test.pdf", b"", "application/pdf")}
        )
        assert response.status_code in (400, 413, 422)

    def test_get_nonexistent_resume(self, client):
        """404 for unknown resume ID."""
        response = client.get("/api/resume/nonexistent-id-123")
        assert response.status_code == 404

    def test_list_resumes(self, client):
        """List resumes returns array."""
        response = client.get("/api/resume/")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
