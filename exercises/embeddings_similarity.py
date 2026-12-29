"""Concept 3 Practical Exercise: Embeddings and cosine similarity.

Matches the Glowminds AI Internship Week 1 Reading Notes:
- Uses `all-MiniLM-L6-v2` from `sentence-transformers`.
- Includes the 3 sentences from the Week 1 notes plus 5 original sentences.
- Prints the full cosine similarity matrix and highlights the top & bottom pairs.

Usage:
    python exercises/embeddings_similarity.py
"""

from __future__ import annotations

from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

SENTENCES = [
    # 3 original sentences from the Week 1 Reading Notes
    "How do I reset my password?",
    "I forgot my login details",
    "Best biryani in Hyderabad",
    # 5 additional original sentences
    "Where can I recover access to my account?",
    "Recommend a spicy rice dish to eat for dinner",
    "When is the machine learning mid-semester exam?",
    "What is the timetable for next week's AI test?",
    "How do I check my remaining college attendance percentage?",
]


def main() -> None:
    print(f"Loading embedding model: {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)

    print(f"Encoding {len(SENTENCES)} sentences...\n")
    embeddings = model.encode(SENTENCES)
    similarity_matrix = model.similarity(embeddings, embeddings)

    print("=== Sentences ===")
    for idx, text in enumerate(SENTENCES):
        print(f"[{idx}] {text}")

    print("\n=== Cosine Similarity Matrix ===")
    header = "     " + " ".join(f"{idx:>6}" for idx in range(len(SENTENCES)))
    print(header)
    for i in range(len(SENTENCES)):
        row_values = " ".join(
            f"{float(similarity_matrix[i][j]):6.3f}" for j in range(len(SENTENCES))
        )
        print(f"[{i}]  {row_values}")

    # Collect unique pairs (i < j) to rank highest and lowest similarity
    pairs: list[tuple[float, int, int]] = []
    for i in range(len(SENTENCES)):
        for j in range(i + 1, len(SENTENCES)):
            score = float(similarity_matrix[i][j])
            pairs.append((score, i, j))

    pairs.sort(key=lambda item: item[0], reverse=True)

    print("\n=== Top 5 Most Similar Pairs ===")
    for score, i, j in pairs[:5]:
        print(f"{score:.3f} | [{i}] {SENTENCES[i]!r}  <-->  [{j}] {SENTENCES[j]!r}")

    print("\n=== Bottom 3 Least Similar Pairs ===")
    for score, i, j in pairs[-3:]:
        print(f"{score:.3f} | [{i}] {SENTENCES[i]!r}  <-->  [{j}] {SENTENCES[j]!r}")


if __name__ == "__main__":
    main()
