
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer


class E5Retriever:
    def __init__(self, artifact_dir, model_name=None):
        self.artifact_dir = Path(artifact_dir)

        self.metadata = pd.read_csv(
            self.artifact_dir / "faq_metadata.csv"
        )

        self.embeddings = np.load(
            self.artifact_dir / "faq_embeddings.npy"
        )

        with open(
            self.artifact_dir / "retrieval_config.json",
            encoding="utf-8"
        ) as f:
            self.config = json.load(f)

        self.model_name = (
            model_name or self.config["model_name"]
        )

        if len(self.metadata) != len(self.embeddings):
            raise ValueError(
                "Metadata and embedding counts do not match."
            )

        self.model = SentenceTransformer(self.model_name)

    def retrieve(self, query, top_k=5):
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query must be a non-empty string.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        query_embedding = self.model.encode(
            ["query: " + query.strip()],
            convert_to_numpy=True,
            normalize_embeddings=True
        )[0]

        scores = self.embeddings @ query_embedding

        indices = np.argsort(scores)[::-1][:top_k]

        results = []

        for index in indices:
            row = self.metadata.iloc[int(index)]
            approved = (
                str(row["review_status"]).strip().upper()
                == "APPROVED"
            )

            results.append({
                "faq_id": row["faq_id"],
                "category": row["category"],
                "question_am": row["question_am"],
                "answer_am": row["answer_am"] if approved else None,
                "source_id": row["source_id"],
                "risk_level": row["risk_level"],
                "review_status": row["review_status"],
                "similarity_score": float(scores[index]),
                "answer_available": bool(approved)
            })

        return results
