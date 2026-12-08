import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import chromadb

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = PROJECT_ROOT / "rag" /  "retention_guide.txt"
CHROMA_PATH = PROJECT_ROOT / "rag" / "chroma_db"

# Load API key
load_dotenv(PROJECT_ROOT / ".env")
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Initialize ChromaDB
chroma_client = chromadb.PersistentClient(path=str(CHROMA_PATH))

collection = chroma_client.get_or_create_collection(
    name="netflix_retention_knowledge"
)

# Read knowledge base
text = KNOWLEDGE_FILE.read_text(encoding="utf-8")

# Split text into chunks
def split_into_chunks(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks

chunks = split_into_chunks(text)

print(f"Total chunks created: {len(chunks)}")

# Generate Gemini embeddings
embeddings = []

for i, chunk in enumerate(chunks):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=chunk
    )

    embeddings.append(result.embeddings[0].values)
    print(f"Embedded chunk {i + 1}/{len(chunks)}")

# Store chunks and embeddings in ChromaDB
collection.upsert(
    ids=[f"retention_chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings,
    metadatas=[{"source": "retention_guide.txt"} for _ in chunks]
)

print("\nKnowledge base successfully stored in ChromaDB!")
print("Total stored chunks:", collection.count())