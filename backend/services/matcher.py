"""
Matching engine — computes multi-dimensional similarity scores
between resumes and job descriptions.
All computation is local. No APIs.
"""

import numpy as np
from typing import Optional


class MatcherService:
    """Compute match scores between resume and job."""

    # Scoring weights
    WEIGHTS = {
        "skills": 0.45,
        "experience": 0.25,
        "education": 0.15,
        "graph_bonus": 0.15,
    }

    def __init__(self, embedding_service, graph_service=None):
        self.embedding_service = embedding_service
        self.graph_service = graph_service

    def compute_match(
        self,
        resume_skills: list[str],
        resume_text: str,
        resume_embedding: np.ndarray,
        job_skills: list[str],
        job_text: str,
        job_embedding: np.ndarray,
        resume_experience: list[dict] = None,
        resume_education: list[dict] = None,
        job_experience_level: str = None,
    ) -> dict:
        """
        Compute a comprehensive match score.
        Returns breakdown with explanation.
        """
        # 1. Skills score (set overlap + semantic similarity)
        skills_score, matched, missing, bonus = self._compute_skills_score(
            resume_skills, job_skills
        )

        # 2. Semantic similarity (embedding cosine)
        semantic_score = self.embedding_service.similarity(resume_embedding, job_embedding)

        # 3. Experience score
        experience_score = self._compute_experience_score(
            resume_experience or [], job_experience_level
        )

        # 4. Education score
        education_score = self._compute_education_score(resume_education or [])

        # 5. Graph proximity bonus
        graph_bonus = 0.0
        if self.graph_service:
            graph_bonus = self._compute_graph_bonus(resume_skills, job_skills)

        # Blend skills overlap with semantic similarity
        blended_skills = 0.6 * skills_score + 0.4 * semantic_score

        # Composite score
        overall = (
            self.WEIGHTS["skills"] * blended_skills +
            self.WEIGHTS["experience"] * experience_score +
            self.WEIGHTS["education"] * education_score +
            self.WEIGHTS["graph_bonus"] * graph_bonus
        )

        # Clamp to [0, 1]
        overall = max(0.0, min(1.0, overall))

        # Generate explanation
        explanation = self._generate_explanation(
            overall, blended_skills, experience_score, education_score,
            matched, missing, bonus
        )

        return {
            "overall_score": round(overall, 4),
            "breakdown": {
                "skills_score": round(blended_skills, 4),
                "experience_score": round(experience_score, 4),
                "education_score": round(education_score, 4),
                "graph_bonus": round(graph_bonus, 4),
            },
            "matched_skills": matched,
            "missing_skills": missing,
            "bonus_skills": bonus,
            "explanation": explanation,
        }

    def _compute_skills_score(
        self, resume_skills: list[str], job_skills: list[str]
    ) -> tuple[float, list[str], list[str], list[str]]:
        """Compute skills overlap score."""
        resume_set = {s.lower() for s in resume_skills}
        job_set = {s.lower() for s in job_skills}

        if not job_set:
            return 1.0, list(resume_skills), [], []

        matched = resume_set & job_set
        missing = job_set - resume_set
        bonus = resume_set - job_set

        # Score = matched / required
        score = len(matched) / len(job_set) if job_set else 1.0

        # Map back to original casing
        matched_original = [s for s in resume_skills if s.lower() in matched]
        missing_original = [s for s in job_skills if s.lower() in missing]
        bonus_original = [s for s in resume_skills if s.lower() in bonus]

        return score, matched_original, missing_original, bonus_original[:10]

    def _compute_experience_score(
        self, experience: list[dict], required_level: Optional[str]
    ) -> float:
        """Estimate experience match score."""
        if not required_level:
            return 0.7  # Neutral if no requirement specified

        # Count experience entries as proxy for years
        exp_count = len(experience)

        level_map = {
            "entry": 1, "junior": 1,
            "mid": 3, "intermediate": 3,
            "senior": 5, "lead": 7,
            "principal": 8, "staff": 8,
            "director": 10, "vp": 12,
        }

        required_years = level_map.get(required_level.lower(), 3)

        # Rough estimate: each experience entry ≈ 1.5 years
        estimated_years = exp_count * 1.5

        if estimated_years >= required_years:
            return 1.0
        elif estimated_years >= required_years * 0.7:
            return 0.8
        elif estimated_years >= required_years * 0.5:
            return 0.6
        else:
            return 0.4

    def _compute_education_score(self, education: list[dict]) -> float:
        """Compute education match score."""
        if not education:
            return 0.5  # Neutral

        # Having any degree is a baseline
        score = 0.7

        for edu in education:
            degree = (edu.get("degree") or "").lower()
            if any(d in degree for d in ["ph.d", "phd", "doctorate"]):
                score = max(score, 1.0)
            elif any(d in degree for d in ["m.tech", "mtech", "m.sc", "msc", "master", "mba", "m.s"]):
                score = max(score, 0.9)
            elif any(d in degree for d in ["b.tech", "btech", "b.e", "b.sc", "bachelor"]):
                score = max(score, 0.8)

        return score

    def _compute_graph_bonus(
        self, resume_skills: list[str], job_skills: list[str]
    ) -> float:
        """Compute bonus from skills graph proximity."""
        if not self.graph_service:
            return 0.0

        # Check if resume has skills related to missing job skills
        resume_set = {s.lower() for s in resume_skills}
        job_set = {s.lower() for s in job_skills}
        missing = job_set - resume_set

        if not missing:
            return 1.0

        bonus_count = 0
        for missing_skill in missing:
            related = self.graph_service.get_related_skills(missing_skill)
            if any(r.lower() in resume_set for r in related):
                bonus_count += 1

        return bonus_count / len(missing) if missing else 0.0

    def _generate_explanation(
        self,
        overall: float,
        skills_score: float,
        exp_score: float,
        edu_score: float,
        matched: list[str],
        missing: list[str],
        bonus: list[str],
    ) -> str:
        """Generate a human-readable explanation."""
        parts = []

        # Overall assessment
        if overall >= 0.8:
            parts.append("Strong match.")
        elif overall >= 0.6:
            parts.append("Good match with some gaps.")
        elif overall >= 0.4:
            parts.append("Partial match — several skills missing.")
        else:
            parts.append("Weak match — significant gaps.")

        # Skills detail
        if matched:
            parts.append(f"Matched {len(matched)} key skills: {', '.join(matched[:5])}.")
        if missing:
            parts.append(f"Missing {len(missing)} required skills: {', '.join(missing[:5])}.")
        if bonus:
            parts.append(f"Bonus skills: {', '.join(bonus[:3])}.")

        # Experience
        if exp_score >= 0.8:
            parts.append("Experience level aligns well.")
        elif exp_score < 0.6:
            parts.append("May need more experience for this role.")

        return " ".join(parts)
