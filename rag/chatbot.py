import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import chromadb

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHROMA_PATH = PROJECT_ROOT / "rag" / "chroma_db"

# Load Gemini API key
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Initialize ChromaDB
chroma_client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

collection = chroma_client.get_collection(
    name="netflix_retention_knowledge"
)


# Step 1: Retrieve relevant documents
def retrieve_context(question):

    question_embedding = client.models.embed_content(
        model="gemini-embedding-001",
        contents=question
    )

    results = collection.query(
        query_embeddings=[
            question_embedding.embeddings[0].values
        ],
        n_results=min(3, collection.count())
    )

    documents = results["documents"][0]

    context = "\n\n".join(documents)

    return context


# Step 2: Generate answer using Gemini
def ask_chatbot(question):

    context = retrieve_context(question)

    if not context:
        return "No relevant information found in the knowledge base."

    prompt = f"""
    You are a customer retention assistant.

    Answer the user's question using ONLY the
    information provided in the retrieved context.

    If the answer is unavailable in the context,
    clearly say that the knowledge base does not
    contain enough information.

    Retrieved Context:
    {context}

    User Question:
    {question}

    Provide a clear and helpful answer.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text