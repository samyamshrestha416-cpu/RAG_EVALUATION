import os
import psycopg
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def embed_questions(question):
    result = client.models.embed_content(
        model = "gemini-embedding-001",
        contents=question,
        config = types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768,
        ),
    )
    return result.embeddings[0].values

def search(question,  k):
    numbers = embed_questions(question)
    with psycopg.connect(DATABASE_URL)as conn:
        rows = conn.execute(
            "SELECT source, page_num, content FROM chunks "
            "ORDER BY embedding <=> %s::vector LIMIT %s",
            (numbers, k),
        ).fetchall()

    return rows