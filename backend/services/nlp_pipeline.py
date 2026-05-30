"""
NLP Pipeline for resume parsing and skill extraction.
Uses SpaCy (local) — no API calls.
"""

import re
import spacy
from typing import Optional
from services.skill_normalizer import normalize_skills


# Common tech skills for pattern matching
TECH_SKILLS = [
    "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "Go", "Rust", "Ruby",
    "R", "Scala", "Kotlin", "Swift", "PHP", "Perl", "MATLAB", "Julia",
    "React", "Angular", "Vue.js", "Next.js", "Node.js", "Express", "Django", "Flask",
    "FastAPI", "Spring Boot", "Laravel", ".NET", "Rails",
    "TensorFlow", "PyTorch", "Keras", "Scikit-learn", "Pandas", "NumPy", "SciPy",
    "OpenCV", "NLTK", "SpaCy", "Hugging Face", "Transformers",
    "Machine Learning", "Deep Learning", "NLP", "Computer Vision", "Reinforcement Learning",
    "Neural Networks", "CNN", "RNN", "LSTM", "GAN", "Transformer",
    "SQL", "PostgreSQL", "MySQL", "MongoDB", "Redis", "Elasticsearch", "SQLite",
    "Cassandra", "DynamoDB", "Neo4j", "Firebase",
    "AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "Ansible",
    "Jenkins", "GitHub Actions", "CI/CD", "Linux", "Nginx", "Apache",
    "Git", "GitHub", "GitLab", "Bitbucket", "Jira", "Confluence",
    "Tableau", "Power BI", "Matplotlib", "Seaborn", "Plotly", "D3.js",
    "Spark", "Hadoop", "Kafka", "Airflow", "ETL", "Data Pipelines",
    "REST API", "GraphQL", "gRPC", "WebSocket", "Microservices",
    "Agile", "Scrum", "Kanban", "DevOps", "MLOps",
    "HTML", "CSS", "Tailwind", "Bootstrap", "SASS",
    "Figma", "Adobe XD", "Sketch", "UI/UX",
    "Selenium", "Cypress", "Jest", "Pytest", "JUnit", "Mocha",
    "Pandas", "NumPy", "Data Analysis", "Data Visualization",
    "Statistics", "Probability", "Linear Algebra", "Calculus",
    "Natural Language Processing", "Sentiment Analysis", "Named Entity Recognition",
    "Object Detection", "Image Classification", "Generative AI", "LLM",
    "Blockchain", "Smart Contracts", "Solidity", "Web3",
    "Cybersecurity", "Penetration Testing", "Ethical Hacking", "OWASP",
    "Network Security", "Cryptography", "Vulnerability Assessment",
]

# Certification patterns
CERTIFICATIONS = [
    "CEH", "CISSP", "CompTIA", "AWS Certified", "Azure Certified",
    "Google Cloud Certified", "PMP", "Scrum Master", "CCNA", "CCNP",
    "OSCP", "CKA", "CKAD", "Terraform Associate", "Data Engineer",
]


class NLPPipeline:
    """SpaCy-based NLP pipeline for resume parsing."""

    def __init__(self):
        """Load SpaCy model."""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("⚠️  SpaCy model not found. Downloading en_core_web_sm...")
            spacy.cli.download("en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")

        # Build skill patterns for fast matching
        self._skill_patterns = {s.lower(): s for s in TECH_SKILLS}
        self._cert_patterns = {c.lower(): c for c in CERTIFICATIONS}

    def extract_skills(self, text: str) -> list[str]:
        """Extract technical skills from text using pattern matching + normalization."""
        text_lower = text.lower()
        found_skills = set()

        for pattern, canonical in self._skill_patterns.items():
            # Word boundary matching
            if re.search(r'\b' + re.escape(pattern) + r'\b', text_lower):
                found_skills.add(canonical)

        # Normalize all found skills (map abbreviations to canonical names)
        return normalize_skills(list(found_skills))

    def extract_certifications(self, text: str) -> list[str]:
        """Extract certifications from text."""
        text_lower = text.lower()
        found_certs = set()

        for pattern, canonical in self._cert_patterns.items():
            if pattern in text_lower:
                found_certs.add(canonical)

        return sorted(found_certs)

    def extract_email(self, text: str) -> Optional[str]:
        """Extract email address from text."""
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(email_pattern, text)
        return match.group(0) if match else None

    def extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number from text."""
        phone_pattern = r'[\+]?[(]?[0-9]{1,4}[)]?[-\s\./0-9]{7,15}'
        match = re.search(phone_pattern, text)
        return match.group(0).strip() if match else None

    def extract_name(self, text: str) -> Optional[str]:
        """Extract person name using SpaCy NER."""
        # Take first ~500 chars (name is usually at the top)
        doc = self.nlp(text[:500])
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                return ent.text
        # Fallback: first line that looks like a name
        lines = text.strip().split('\n')
        if lines:
            first_line = lines[0].strip()
            if len(first_line.split()) <= 4 and not any(c.isdigit() for c in first_line):
                return first_line
        return None

    def extract_experience(self, text: str) -> list[dict]:
        """Extract work experience sections."""
        experiences = []
        # Look for common experience section headers
        exp_section = self._extract_section(text, [
            "experience", "work experience", "professional experience",
            "employment history", "work history"
        ])
        if not exp_section:
            return experiences

        # Split by common patterns (dates, bullet points)
        entries = re.split(r'\n(?=[A-Z][a-z]+ \d{4}|\d{4}\s*[-–]|\•|\-\s+[A-Z])', exp_section)
        for entry in entries[:5]:  # Max 5 entries
            entry = entry.strip()
            if len(entry) > 20:
                experiences.append({
                    "title": entry.split('\n')[0][:100],
                    "company": None,
                    "duration": None,
                    "description": entry[:300]
                })

        return experiences

    def extract_education(self, text: str) -> list[dict]:
        """Extract education sections."""
        education = []
        edu_section = self._extract_section(text, [
            "education", "academic", "qualifications", "degree"
        ])
        if not edu_section:
            return education

        # Look for degree patterns
        degree_patterns = [
            r"(B\.?Tech|B\.?E|B\.?Sc|M\.?Tech|M\.?Sc|M\.?S|MBA|Ph\.?D|Bachelor|Master)",
        ]
        for pattern in degree_patterns:
            matches = re.finditer(pattern, edu_section, re.IGNORECASE)
            for m in matches:
                # Get surrounding context
                start = max(0, m.start() - 10)
                end = min(len(edu_section), m.end() + 150)
                context = edu_section[start:end].strip()
                education.append({
                    "degree": m.group(0),
                    "institution": None,
                    "year": self._extract_year(context),
                    "field": None
                })

        return education[:3]  # Max 3 entries

    def parse_resume(self, text: str) -> dict:
        """Full resume parsing pipeline."""
        return {
            "name": self.extract_name(text),
            "email": self.extract_email(text),
            "phone": self.extract_phone(text),
            "skills": self.extract_skills(text),
            "experience": self.extract_experience(text),
            "education": self.extract_education(text),
            "certifications": self.extract_certifications(text),
            "summary": text[:500] if text else None,
        }

    def extract_job_skills(self, description: str) -> tuple[list[str], list[str]]:
        """Extract required and preferred skills from a job description."""
        required = []
        preferred = []

        all_skills = self.extract_skills(description)

        # Heuristic: skills mentioned near "required"/"must" are required
        desc_lower = description.lower()
        for skill in all_skills:
            skill_lower = skill.lower()
            # Check if near "required", "must have", "essential"
            req_patterns = ["required", "must have", "essential", "mandatory", "minimum"]
            pref_patterns = ["preferred", "nice to have", "bonus", "plus", "desired"]

            is_required = any(p in desc_lower for p in req_patterns)
            is_preferred = any(p in desc_lower for p in pref_patterns)

            if is_required:
                required.append(skill)
            elif is_preferred:
                preferred.append(skill)
            else:
                required.append(skill)  # Default to required

        return required, preferred

    def _extract_section(self, text: str, headers: list[str]) -> Optional[str]:
        """Extract a section from text based on header keywords."""
        lines = text.split('\n')
        start_idx = None

        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            if any(h in line_lower for h in headers):
                start_idx = i + 1
                break

        if start_idx is None:
            return None

        # Find end of section (next header or end of text)
        section_headers = ["experience", "education", "skills", "projects",
                          "certifications", "awards", "references", "interests"]
        end_idx = len(lines)
        for i in range(start_idx + 1, len(lines)):
            line_lower = lines[i].lower().strip()
            if any(h == line_lower or line_lower.startswith(h + ':') for h in section_headers):
                end_idx = i
                break

        return '\n'.join(lines[start_idx:end_idx])

    def _extract_year(self, text: str) -> Optional[int]:
        """Extract a year from text."""
        match = re.search(r'20[0-2]\d', text)
        return int(match.group(0)) if match else None
