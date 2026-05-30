"""
Skill normalization — maps variations and abbreviations to canonical skill names.
E.g., "ML" → "Machine Learning", "JS" → "JavaScript", "k8s" → "Kubernetes"
"""


# Mapping of common abbreviations/variations to canonical names
SKILL_ALIASES = {
    # Programming Languages
    "js": "JavaScript",
    "ts": "TypeScript",
    "py": "Python",
    "cpp": "C++",
    "c++": "C++",
    "c#": "C#",
    "csharp": "C#",
    "golang": "Go",
    "rb": "Ruby",
    
    # ML/AI
    "ml": "Machine Learning",
    "dl": "Deep Learning",
    "ai": "Artificial Intelligence",
    "nlp": "NLP",
    "natural language processing": "NLP",
    "cv": "Computer Vision",
    "computer vision": "Computer Vision",
    "rl": "Reinforcement Learning",
    "nn": "Neural Networks",
    "neural network": "Neural Networks",
    "neural networks": "Neural Networks",
    "cnn": "CNN",
    "convolutional neural network": "CNN",
    "rnn": "RNN",
    "recurrent neural network": "RNN",
    "lstm": "LSTM",
    "long short-term memory": "LSTM",
    "gan": "GAN",
    "generative adversarial network": "GAN",
    "llm": "LLM",
    "large language model": "LLM",
    "genai": "Generative AI",
    "gen ai": "Generative AI",
    
    # Frameworks
    "tf": "TensorFlow",
    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",
    "torch": "PyTorch",
    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "scikit-learn": "Scikit-learn",
    "sk-learn": "Scikit-learn",
    "xgb": "XGBoost",
    "xgboost": "XGBoost",
    "lgbm": "LightGBM",
    "lightgbm": "LightGBM",
    
    # Web
    "react.js": "React",
    "reactjs": "React",
    "react js": "React",
    "vue": "Vue.js",
    "vuejs": "Vue.js",
    "vue.js": "Vue.js",
    "angular.js": "Angular",
    "angularjs": "Angular",
    "node": "Node.js",
    "nodejs": "Node.js",
    "node.js": "Node.js",
    "nextjs": "Next.js",
    "next.js": "Next.js",
    "express.js": "Express",
    "expressjs": "Express",
    "fastapi": "FastAPI",
    "fast api": "FastAPI",
    
    # DevOps/Cloud
    "k8s": "Kubernetes",
    "kube": "Kubernetes",
    "kubernetes": "Kubernetes",
    "docker": "Docker",
    "aws": "AWS",
    "amazon web services": "AWS",
    "gcp": "GCP",
    "google cloud": "GCP",
    "google cloud platform": "GCP",
    "azure": "Azure",
    "microsoft azure": "Azure",
    "ci/cd": "CI/CD",
    "cicd": "CI/CD",
    "ci cd": "CI/CD",
    "devops": "DevOps",
    "dev ops": "DevOps",
    "mlops": "MLOps",
    "ml ops": "MLOps",
    
    # Databases
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
    "mysql": "MySQL",
    "mongo": "MongoDB",
    "mongodb": "MongoDB",
    "sqlite": "SQLite",
    "redis": "Redis",
    "elasticsearch": "Elasticsearch",
    "elastic search": "Elasticsearch",
    "es": "Elasticsearch",
    "neo4j": "Neo4j",
    "dynamodb": "DynamoDB",
    "dynamo db": "DynamoDB",
    
    # Data
    "pandas": "Pandas",
    "numpy": "NumPy",
    "scipy": "SciPy",
    "matplotlib": "Matplotlib",
    "seaborn": "Seaborn",
    "plotly": "Plotly",
    "tableau": "Tableau",
    "power bi": "Power BI",
    "powerbi": "Power BI",
    "pbi": "Power BI",
    "excel": "Excel",
    "etl": "ETL",
    "elt": "ELT",
    
    # Big Data
    "spark": "Spark",
    "pyspark": "PySpark",
    "hadoop": "Hadoop",
    "kafka": "Kafka",
    "airflow": "Airflow",
    "apache spark": "Spark",
    "apache kafka": "Kafka",
    "apache airflow": "Airflow",
    "hive": "Hive",
    "flink": "Flink",
    
    # Tools
    "git": "Git",
    "github": "GitHub",
    "gitlab": "GitLab",
    "bitbucket": "Bitbucket",
    "jira": "Jira",
    "confluence": "Confluence",
    "linux": "Linux",
    "unix": "Linux",
    "bash": "Bash",
    "shell": "Bash",
    "shell scripting": "Bash",
    
    # Testing
    "pytest": "Pytest",
    "junit": "JUnit",
    "jest": "Jest",
    "selenium": "Selenium",
    "cypress": "Cypress",
    "unittest": "unittest",
    
    # Methodologies
    "agile": "Agile",
    "scrum": "Scrum",
    "kanban": "Kanban",
    "tdd": "TDD",
    "test driven development": "TDD",
    
    # Security
    "ceh": "CEH",
    "certified ethical hacker": "CEH",
    "owasp": "OWASP",
    "pentest": "Penetration Testing",
    "penetration testing": "Penetration Testing",
    "pen testing": "Penetration Testing",
    
    # Other
    "rest": "REST API",
    "rest api": "REST API",
    "restful": "REST API",
    "graphql": "GraphQL",
    "grpc": "gRPC",
    "websocket": "WebSocket",
    "websockets": "WebSocket",
    "microservices": "Microservices",
    "micro services": "Microservices",
    "api": "REST API",
    "oop": "OOP",
    "object oriented": "OOP",
    "data structures": "Data Structures",
    "dsa": "Data Structures",
    "algorithms": "Algorithms",
}


def normalize_skill(skill: str) -> str:
    """Normalize a skill name to its canonical form."""
    skill_lower = skill.lower().strip()
    return SKILL_ALIASES.get(skill_lower, skill)


def normalize_skills(skills: list[str]) -> list[str]:
    """Normalize a list of skills, removing duplicates."""
    normalized = set()
    for skill in skills:
        canonical = normalize_skill(skill)
        normalized.add(canonical)
    return sorted(normalized)
