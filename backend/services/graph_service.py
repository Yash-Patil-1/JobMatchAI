"""
Skills Knowledge Graph service.
Builds and queries a graph of related skills using NetworkX.
"""

import json
import networkx as nx
from pathlib import Path
from typing import Optional


TAXONOMY_PATH = Path(__file__).parent.parent / "data" / "skills_taxonomy.json"


class GraphService:
    """Manage the skills knowledge graph."""

    def __init__(self):
        self.graph = nx.Graph()
        self._load_taxonomy()

    def _load_taxonomy(self):
        """Load skills taxonomy and build graph."""
        if not TAXONOMY_PATH.exists():
            self._build_default_taxonomy()
            return

        with open(TAXONOMY_PATH, 'r') as f:
            taxonomy = json.load(f)

        for category, data in taxonomy.get("categories", {}).items():
            skills = data.get("skills", [])
            relationships = data.get("relationships", {})

            # Add skill nodes
            for skill in skills:
                self.graph.add_node(skill, category=category)

            # Add relationship edges
            for parent, children in relationships.items():
                self.graph.add_node(parent, category=category)
                for child in children:
                    self.graph.add_node(child, category=category)
                    self.graph.add_edge(parent, child, weight=1.0)

    def _build_default_taxonomy(self):
        """Build a default taxonomy if file doesn't exist."""
        # Minimal default graph
        relationships = {
            "Python": ["Pandas", "NumPy", "Scikit-learn", "TensorFlow", "PyTorch", "Flask", "FastAPI"],
            "JavaScript": ["React", "Node.js", "TypeScript", "Vue.js", "Angular", "Next.js"],
            "Machine Learning": ["Deep Learning", "NLP", "Computer Vision", "Scikit-learn"],
            "Deep Learning": ["CNN", "RNN", "LSTM", "Transformer", "GAN", "PyTorch", "TensorFlow"],
            "NLP": ["BERT", "SpaCy", "NLTK", "Sentiment Analysis", "NER", "Transformers"],
            "SQL": ["PostgreSQL", "MySQL", "SQLite", "MongoDB"],
            "Data Science": ["Statistics", "Machine Learning", "Data Visualization", "Pandas"],
            "DevOps": ["Docker", "Kubernetes", "CI/CD", "Jenkins", "Terraform"],
            "Cloud": ["AWS", "Azure", "GCP"],
        }

        for parent, children in relationships.items():
            self.graph.add_node(parent, category="general")
            for child in children:
                self.graph.add_node(child, category="general")
                self.graph.add_edge(parent, child, weight=1.0)

    def get_related_skills(self, skill: str, depth: int = 1) -> list[str]:
        """Get skills related to the given skill within N hops."""
        skill_lower = skill.lower()
        
        # Find the node (case-insensitive)
        target_node = None
        for node in self.graph.nodes():
            if node.lower() == skill_lower:
                target_node = node
                break

        if target_node is None:
            return []

        # BFS to find neighbors within depth
        related = set()
        current_level = {target_node}
        for _ in range(depth):
            next_level = set()
            for node in current_level:
                for neighbor in self.graph.neighbors(node):
                    if neighbor != target_node:
                        related.add(neighbor)
                        next_level.add(neighbor)
            current_level = next_level

        return sorted(related)

    def get_graph_data(self) -> dict:
        """Get full graph data for visualization."""
        nodes = []
        for node, data in self.graph.nodes(data=True):
            nodes.append({
                "id": node,
                "name": node,
                "category": data.get("category", "general"),
                "frequency": self.graph.degree(node),
            })

        edges = []
        for source, target, data in self.graph.edges(data=True):
            edges.append({
                "source": source,
                "target": target,
                "weight": data.get("weight", 1.0),
            })

        categories = list(set(
            data.get("category", "general")
            for _, data in self.graph.nodes(data=True)
        ))

        return {
            "nodes": nodes,
            "edges": edges,
            "total_skills": len(nodes),
            "categories": categories,
        }

    def get_skill_info(self, skill: str) -> Optional[dict]:
        """Get info about a specific skill node."""
        for node, data in self.graph.nodes(data=True):
            if node.lower() == skill.lower():
                return {
                    "name": node,
                    "category": data.get("category", "general"),
                    "related": self.get_related_skills(node),
                    "connections": self.graph.degree(node),
                }
        return None
