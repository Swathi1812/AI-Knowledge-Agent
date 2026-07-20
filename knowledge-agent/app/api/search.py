from fastapi import APIRouter
from pydantic import BaseModel

from sentence_transformers import SentenceTransformer

from app.vector_store import (
    connect_vector_db,
    get_collection,
    semantic_search
)


# ---------------------------------
# Configuration
# ---------------------------------

CHROMA_DB_PATH = r"C:\Users\Swathi Mithanthaya\Desktop\knowledge-agent\chroma_db"

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"


# ---------------------------------
# Load Models
# ---------------------------------

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)

client = connect_vector_db(
    CHROMA_DB_PATH
)

collection = get_collection(
    client
)


router = APIRouter()


class SearchRequest(BaseModel):

    question: str

    top_k: int = 3


@router.post("/search")
def search(request: SearchRequest):

    results = semantic_search(

        collection,

        embedding_model,

        request.question,

        request.top_k

    )

    output = []

    for doc, meta in zip(

        results["documents"][0],

        results["metadatas"][0]

    ):

        output.append({

            "filename": meta["filename"],

            "chunk_id": meta["chunk_id"],

            "content": doc

        })

    return {

        "query": request.question,

        "results": output

    }