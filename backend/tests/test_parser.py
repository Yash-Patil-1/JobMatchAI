"""Tests for resume parsing services."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from services.parser import parse_pdf, parse_docx
from services.nlp_pipeline import NLPPipeline
from services.skill_normalizer import normalize_skill, normalize_skills


class TestSkillNormalizer:
    def test_normalize_common_abbreviations(self):
        assert normalize_skill("ml") == "Machine Learning"
        assert normalize_skill("js") == "JavaScript"
        assert normalize_skill("k8s") == "Kubernetes"
        assert normalize_skill("ts") == "TypeScript"

    def test_normalize_preserves_unknown(self):
        assert normalize_skill("SomeRandomSkill") == "SomeRandomSkill"

    def test_normalize_case_insensitive(self):
        assert normalize_skill("ML") == "Machine Learning"
        assert normalize_skill("Ml") == "Machine Learning"

    def test_normalize_skills_deduplicates(self):
        skills = ["Python", "python", "PYTHON", "py"]
        result = normalize_skills(skills)
        assert "Python" in result
        assert len([s for s in result if s == "Python"]) == 1

    def test_normalize_skills_maps_variations(self):
        skills = ["ml", "dl", "nlp", "tensorflow"]
        result = normalize_skills(skills)
        assert "Machine Learning" in result
        assert "Deep Learning" in result
        assert "NLP" in result
        assert "TensorFlow" in result


class TestNLPPipeline:
    def setup_method(self):
        self.nlp = NLPPipeline()

    def test_extract_skills_from_text(self):
        text = "I have experience with Python, Machine Learning, and TensorFlow"
        skills = self.nlp.extract_skills(text)
        assert "Python" in skills
        assert "Machine Learning" in skills
        assert "TensorFlow" in skills

    def test_extract_email(self):
        text = "Contact me at yashpatil7714@gmail.com for more info"
        email = self.nlp.extract_email(text)
        assert email == "yashpatil7714@gmail.com"

    def test_extract_email_none(self):
        text = "No email here"
        email = self.nlp.extract_email(text)
        assert email is None

    def test_extract_phone(self):
        text = "Call me at +91 9876543210"
        phone = self.nlp.extract_phone(text)
        assert phone is not None
        assert "9876543210" in phone

    def test_extract_certifications(self):
        text = "I am a CEH certified professional with CompTIA Security+"
        certs = self.nlp.extract_certifications(text)
        assert "CEH" in certs

    def test_extract_job_skills(self):
        jd = """
        Required: Python, Machine Learning, SQL
        Preferred: Docker, Kubernetes
        """
        required, preferred = self.nlp.extract_job_skills(jd)
        assert len(required) > 0

    def test_parse_resume_returns_all_fields(self):
        text = """
        Yash Patil
        yashpatil7714@gmail.com
        +91 9876543210

        Skills: Python, Machine Learning, NLP, TensorFlow

        Experience:
        Data Scientist at TechCorp
        2 years building ML models

        Education:
        B.Tech in Information Technology
        2024

        Certifications: CEH
        """
        parsed = self.nlp.parse_resume(text)
        assert parsed["email"] == "yashpatil7714@gmail.com"
        assert "Python" in parsed["skills"]
        assert "Machine Learning" in parsed["skills"]
        assert "CEH" in parsed["certifications"]
