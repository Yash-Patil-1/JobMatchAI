"""Tests for the matching engine."""

import sys
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from services.embedding import EmbeddingService
from services.matcher import MatcherService
from services.graph_service import GraphService


class TestMatcherService:
    def setup_method(self):
        self.embedding_service = EmbeddingService()
        self.graph_service = GraphService()
        self.matcher = MatcherService(self.embedding_service, self.graph_service)

    def test_perfect_skill_match(self):
        """When all job skills are in resume, skills score should be high."""
        resume_skills = ["Python", "Machine Learning", "NLP", "TensorFlow"]
        job_skills = ["Python", "Machine Learning", "NLP"]

        resume_text = "Python Machine Learning NLP TensorFlow developer"
        job_text = "Looking for Python Machine Learning NLP developer"

        resume_emb = self.embedding_service.encode(resume_text)
        job_emb = self.embedding_service.encode(job_text)

        result = self.matcher.compute_match(
            resume_skills=resume_skills,
            resume_text=resume_text,
            resume_embedding=resume_emb,
            job_skills=job_skills,
            job_text=job_text,
            job_embedding=job_emb,
        )

        assert result["overall_score"] > 0.7
        assert "Python" in result["matched_skills"]
        assert len(result["missing_skills"]) == 0
        assert "TensorFlow" in result["bonus_skills"]

    def test_no_skill_match(self):
        """When no skills overlap, score should be low."""
        resume_skills = ["Cooking", "Baking", "Pastry"]
        job_skills = ["Python", "Machine Learning", "NLP"]

        resume_text = "Expert chef with cooking and baking experience"
        job_text = "Looking for Python Machine Learning NLP developer"

        resume_emb = self.embedding_service.encode(resume_text)
        job_emb = self.embedding_service.encode(job_text)

        result = self.matcher.compute_match(
            resume_skills=resume_skills,
            resume_text=resume_text,
            resume_embedding=resume_emb,
            job_skills=job_skills,
            job_text=job_text,
            job_embedding=job_emb,
        )

        assert result["overall_score"] < 0.5
        assert len(result["matched_skills"]) == 0
        assert len(result["missing_skills"]) == 3

    def test_partial_match(self):
        """Partial skill overlap should give medium score."""
        resume_skills = ["Python", "SQL", "Pandas"]
        job_skills = ["Python", "Machine Learning", "SQL", "TensorFlow"]

        resume_text = "Python SQL Pandas data analyst"
        job_text = "Python Machine Learning SQL TensorFlow data scientist"

        resume_emb = self.embedding_service.encode(resume_text)
        job_emb = self.embedding_service.encode(job_text)

        result = self.matcher.compute_match(
            resume_skills=resume_skills,
            resume_text=resume_text,
            resume_embedding=resume_emb,
            job_skills=job_skills,
            job_text=job_text,
            job_embedding=job_emb,
        )

        assert 0.4 < result["overall_score"] < 0.85
        assert "Python" in result["matched_skills"]
        assert "SQL" in result["matched_skills"]
        assert "Machine Learning" in result["missing_skills"]

    def test_explanation_generated(self):
        """Match should always produce an explanation."""
        resume_skills = ["Python"]
        job_skills = ["Python", "Java"]

        resume_emb = self.embedding_service.encode("Python developer")
        job_emb = self.embedding_service.encode("Python Java developer")

        result = self.matcher.compute_match(
            resume_skills=resume_skills,
            resume_text="Python developer",
            resume_embedding=resume_emb,
            job_skills=job_skills,
            job_text="Python Java developer",
            job_embedding=job_emb,
        )

        assert result["explanation"] is not None
        assert len(result["explanation"]) > 10

    def test_breakdown_sums_correctly(self):
        """Breakdown scores should all be between 0 and 1."""
        resume_emb = self.embedding_service.encode("test")
        job_emb = self.embedding_service.encode("test")

        result = self.matcher.compute_match(
            resume_skills=["Python"],
            resume_text="test",
            resume_embedding=resume_emb,
            job_skills=["Python"],
            job_text="test",
            job_embedding=job_emb,
        )

        assert 0 <= result["breakdown"]["skills_score"] <= 1
        assert 0 <= result["breakdown"]["experience_score"] <= 1
        assert 0 <= result["breakdown"]["education_score"] <= 1
        assert 0 <= result["breakdown"]["graph_bonus"] <= 1
        assert 0 <= result["overall_score"] <= 1


class TestEmbeddingService:
    def setup_method(self):
        self.emb = EmbeddingService()

    def test_encode_returns_vector(self):
        vec = self.emb.encode("Hello world")
        assert isinstance(vec, np.ndarray)
        assert vec.shape == (384,)

    def test_similar_texts_high_score(self):
        v1 = self.emb.encode("Python machine learning engineer")
        v2 = self.emb.encode("ML developer skilled in Python")
        sim = self.emb.similarity(v1, v2)
        assert sim > 0.5

    def test_different_texts_low_score(self):
        v1 = self.emb.encode("Python machine learning engineer")
        v2 = self.emb.encode("Professional chef specializing in Italian cuisine")
        sim = self.emb.similarity(v1, v2)
        assert sim < 0.4

    def test_batch_encode(self):
        texts = ["Hello", "World", "Test"]
        vecs = self.emb.encode_batch(texts)
        assert vecs.shape == (3, 384)


class TestGraphService:
    def setup_method(self):
        self.graph = GraphService()

    def test_get_related_skills(self):
        related = self.graph.get_related_skills("Python")
        assert len(related) > 0
        assert "Pandas" in related or "NumPy" in related

    def test_unknown_skill_returns_empty(self):
        related = self.graph.get_related_skills("NonExistentSkill123")
        assert related == []

    def test_get_graph_data(self):
        data = self.graph.get_graph_data()
        assert data["total_skills"] > 50
        assert len(data["nodes"]) > 50
        assert len(data["edges"]) > 50
        assert len(data["categories"]) > 3

    def test_get_skill_info(self):
        info = self.graph.get_skill_info("Python")
        assert info is not None
        assert info["name"] == "Python"
        assert info["category"] == "programming_languages"
        assert len(info["related"]) > 0
