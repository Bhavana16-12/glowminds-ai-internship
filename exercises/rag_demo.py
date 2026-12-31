
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key or api_key == "your_gemini_api_key_here":
    raise ValueError("API key not found or still set to placeholder!")

model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"

client = genai.Client(api_key=api_key)

# Step 1: Sample knowledge documents
documents = [
    "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
    "Machine Learning is a subset of AI that allows computers to learn patterns from data.",
    "Deep Learning uses neural networks to process complex information such as images and text.",
    "Natural Language Processing helps computers understand and generate human language.",
    "Computer Vision enables computers to analyze and understand images and videos."
]

# Step 2: Generate embeddings
print("Generating document embeddings...")

document_vectors = []

for document in documents:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=document
    )
    document_vectors.append(result.embeddings[0].values)

print("Document embeddings generated successfully!")

# Step 3: User question
question = input("\nAsk a question about AI: ")

# Step 4: Generate question embedding
question_result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)

question_vector = question_result.embeddings[0].values

# Step 5: Calculate cosine similarity
import math

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))

    if norm_a == 0 or norm_b == 0:
        return 0

    return dot / (norm_a * norm_b)

scores = []

for document, vector in zip(documents, document_vectors):
    score = cosine_similarity(question_vector, vector)
    scores.append((score, document))

# Step 6: Retrieve most relevant documents
scores.sort(reverse=True)

top_documents = scores[:2]

print("\nRetrieved Documents:")
for score, document in top_documents:
    print(f"\nSimilarity: {score:.4f}")
    print(document)

# Step 7: Generate answer using retrieved context
context = "\n".join(document for score, document in top_documents)

prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}

If the answer is not available in the context,
say that the provided documents do not contain the answer.
"""

print("\nGenerating RAG Answer...")

response = client.models.generate_content(
    model=model,
    contents=prompt
)

print("\nRAG ANSWER:")
print(response.text)

print("\nRAG pipeline completed successfully!")
