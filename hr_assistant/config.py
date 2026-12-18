"""All settings for the app live here, in one place."""

import os
from  dotenv import load_dotenv

load_dotenv()

### Envirment variables
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")


## Define Path - Data / Vector Store
DATA_FILE_PATH = os.path.join("data", "HR_Policy.txt")

# Vector Stores


# In memory
# Persistent memory - vectors # 100gb - ingestion
# cloud memory

VECTOR_STORE_PATH = os.path.join("data", "faiss_index")


## MODELS
## LLM AND EMBEDDING MODEL

LLM_MODEL_NAME = "openai/gpt-oss-20b"

EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"


## CHUNK / TEXT SPLITTING CONFIG

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

## Retrieval Results

TOP_K_RESULTS = 3


## SYSTEM INSTRUCTIONS
SYSTEM_PROMPT = (
    "You are a friendly HR assistant. Always use the search_hr_policy tool to look up "
    "facts before answering. If the answer isn't in the search results, say you don't know "
    "instead of guessing."
)


def check_api_keys() -> None:
    """Stop early with a clear message if a required API Key is missing."""
    if not GROQ_API_KEY:
        raise ValueError("Missing  GROQ_API_KEY. Please add it to your .env file")
    if not JINA_API_KEY:
        raise ValueError("Missing JINA_API_KEY. Please add it to your .env file")