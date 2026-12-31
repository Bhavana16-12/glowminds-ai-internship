# Text Embeddings and Semantic Similarity

## 1. Text Embeddings

**Objective:** Convert text into numerical vectors using an embedding model.

**Concept:** Embeddings represent the semantic meaning of text as numerical vectors. Texts with related meanings tend to have vectors that are closer in the embedding space.

## 2. Semantic Similarity

**Objective:** Compare the meaning of two sentences.

**Technique:** Cosine similarity.

Cosine similarity measures the angle between two vectors. A higher score generally indicates that the vectors point in a more similar direction.

## Practical Exercise

Run the repository exercise from the project root:

```powershell
python exercises/embeddings_similarity.py
```

The script demonstrates embedding generation and similarity comparison. The first run may download a sentence-transformer model, depending on the implementation and environment.

## What to Observe

- Each input sentence is converted into a numerical vector.
- Sentences with related meanings should generally have higher similarity than unrelated sentences.
- Similarity scores are model- and dataset-dependent; they are not universal truth scores.

## Conclusion

Text embeddings convert text into numerical representations. Semantic similarity helps compare how closely two pieces of text are related in meaning.
