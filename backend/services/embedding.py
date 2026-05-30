"""
Sentence-BERT embedding service.
Runs 100% locally — no API calls.
Model downloads once (~90MB), then works offline forever.
"""

import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """Generate semantic embeddings using Sentence-BERT (local)."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Load the embedding model.
        First run downloads the model (~90MB). Subsequent runs use cache.
        """
        self.model = SentenceTransformer(model_name)
        self.dimension = self.model.get_embedding_dimension()

    def encode(self, text: str) -> np.ndarray:
        """Generate embedding for a single text."""
        return self.model.encode(text, normalize_embeddings=True)

    def encode_batch(self, texts: list[str]) -> np.ndarray:
        """Generate embeddings for multiple texts."""
        return self.model.encode(texts, normalize_embeddings=True, batch_size=32)

    def similarity(self, embedding_a: np.ndarray, embedding_b: np.ndarray) -> float:
        """Compute cosine similarity between two embeddings."""
        return float(np.dot(embedding_a, embedding_b))

    def similarity_batch(self, query_embedding: np.ndarray, corpus_embeddings: np.ndarray) -> np.ndarray:
        """Compute similarity between query and multiple corpus embeddings."""
        return np.dot(corpus_embeddings, query_embedding)
