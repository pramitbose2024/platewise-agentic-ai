import json
import pickle
from pathlib import Path
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


DATA_DIR = Path(__file__).parent.parent.parent / "data"
INDEX_DIR = Path(__file__).parent.parent.parent / "faiss_index"

MODEL_NAME = "all-MiniLM-L6-v2"


def load_all_reviews() -> list[dict]:

    """Reads seed_restaurants.json and flattens every review into a single list,
    each tagged with its restaurant_id and restaurant_name so we can trace
    a retrieved chunk back to its source restaurant later."""

    with open(DATA_DIR / "seed_restaurants.json", "r", encoding="utf-8") as f:
        restaurants = json.load(f)["restaurants"]

    all_reviews = []

    for restaurant in restaurants:

        for review in restaurant["reviews"]:

            all_reviews.append({
                "review_id": review["id"],
                "restaurant_id": restaurant["id"],
                "restaurant_name": restaurant["name"],
                "text": review["text"],
                "rating": review["rating"]
            })

    return all_reviews


def build_and_save_index():

    """Embeds every review with the sentence-transformer model 'all-MiniLM-L6-v2', builds a FAISS index over those embeddings, and persists both the index and the
    metadata (so we can map a FAISS result position back to review text and
    restaurant info) to disk under the folder 'faiss_index'."""

    print("Loading reviews from seed data...")
    reviews = load_all_reviews()
    print(f"Loaded {len(reviews)} reviews across all restaurants.")

    print(f"Loading embedding model: {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)

    texts = [r["text"] for r in reviews]
    print("Embedding all review texts...")
    embeddings = model.encode(texts, show_progress_bar=True, convert_to_numpy=True)

    # FAISS needs float32 arrays specifically
    embeddings = np.array(embeddings).astype("float32")     # Convert embeddings to NumPy float32 format

    dimension = embeddings.shape[1]     # Dimension for 'all-MiniLM-L6-v2' = 384
    index = faiss.IndexFlatL2(dimension)    # Create a FAISS index using L2 distance
    index.add(embeddings)       # Add all embedding vectors to the FAISS index

    INDEX_DIR.mkdir(exist_ok=True)      # Creates the INDEX_DIR folder if it doesn't already exist

    faiss.write_index(index, str(INDEX_DIR / "reviews.index"))

    # FAISS only stores vectors and returns positions (0, 1, 2...), not the
    # review data. We save the metadata list separately so position i in the
    # index maps to metadata[i], letting us recover review text + restaurant_id.
    with open(INDEX_DIR / "reviews_metadata.pkl", "wb") as f:
        pickle.dump(reviews, f)

    print(f"Index built and saved: {len(reviews)} vectors.")
    print(f"Dimension: {dimension}.")
    print(f"Saved to {INDEX_DIR}/reviews.index and reviews_metadata.pkl")


if __name__ == "__main__":
    build_and_save_index()