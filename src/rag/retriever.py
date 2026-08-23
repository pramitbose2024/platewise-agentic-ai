from pathlib import Path
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


INDEX_DIR = Path(__file__).parent.parent.parent / "faiss_index"
MODEL_NAME = "all-MiniLM-L6-v2"


class ReviewRetriever:

    """Loads the pre-built FAISS index and metadata once, then answers
    similarity-search queries against review text. Does not touch the
    seed JSON directly — it only reads what embed_reviews.py already built."""

    def __init__(self):

        index_path = INDEX_DIR / "reviews.index"
        metadata_path = INDEX_DIR / "reviews_metadata.pkl"

        if not index_path.exists() or not metadata_path.exists():
            raise FileNotFoundError(
                "FAISS index not found. Run 'python -m src.rag.embed_reviews' first "
                "to build the index before using the retriever."
            )

        self.index = faiss.read_index(str(index_path))

        with open(metadata_path, "rb") as f:
            self.metadata = pickle.load(f)

        self.model = SentenceTransformer(MODEL_NAME)


    def search(self, query: str, top_k: int = 5) -> list[dict]:

        """Given a query, returns the top_k most similar
        review chunks, each with restaurant_id, restaurant_name, review text,
        rating, and a similarity_score."""

        query_embedding = self.model.encode([query], convert_to_numpy=True).astype("float32")

        distances, indices = self.index.search(query_embedding, top_k)

        results = []

        for distance, idx in zip(distances[0], indices[0]):

            if idx == -1:
                continue     # FAISS returns -1 if there are fewer than top_k vectors total

            review = self.metadata[idx]

            results.append({
                "restaurant_id": review["restaurant_id"],
                "restaurant_name": review["restaurant_name"],
                "review_text": review["text"],
                "rating": review["rating"],
                "similarity_score": float(1 / (1 + distance))    # smaller distance -> score closer to 1
            })

            return results


    def search_by_restaurant(self, query: str, restaurant_id: str, top_k: int = 3) -> list[dict]:

        """Same as search(), but filters results down to a single restaurant.
        This is what 'ReviewAnalysisAgent' will actually call — it already
        knows candidate restaurant IDs from 'DiscoveryAgent', and wants relevant
        review evidence for each specific one, not a mixed global search."""

        # We search with a larger top_k first, then filter, since FAISS itself
        # has no concept of "only this restaurant" — filtering happens after.

        broad_results = self.search(query, top_k=top_k*10)

        filtered = [r for r in broad_results if r["restaurant_id"] == restaurant_id]

        return filtered[:top_k]
             