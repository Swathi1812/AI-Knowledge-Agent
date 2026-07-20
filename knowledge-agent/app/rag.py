from sentence_transformers import SentenceTransformer
from langchain_ollama import OllamaLLM

from app.vector_store import (
    connect_vector_db,
    get_collection,
    semantic_search
)

from app.reranker import rerank_results

from app.memory import get_preferences


# -----------------------------
# Configuration
# -----------------------------

CHROMA_DB_PATH = r"C:\Users\Swathi Mithanthaya\Desktop\knowledge-agent\chroma_db"

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

LLM_MODEL = "gemma3"


# -----------------------------
# Load Models
# -----------------------------

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)


llm = OllamaLLM(
    model=LLM_MODEL
)



# -----------------------------
# Connect Vector DB
# -----------------------------

client = connect_vector_db(
    CHROMA_DB_PATH
)


collection = get_collection(
    client
)



# -----------------------------
# Retrieve Context
# -----------------------------

def retrieve_context(question, top_k=3):


    results = semantic_search(

        collection,

        embedding_model,

        question,

        10

    )


    documents = results["documents"][0]

    metadatas = results["metadatas"][0]



    reranked_documents = rerank_results(

        question,

        documents,

        top_k

    )


    context = ""

    citations = []



    for doc in reranked_documents:


        context += doc + "\n\n"


        for meta, original in zip(
            metadatas,
            documents
        ):

            if doc == original:

                citations.append(

                    f'{meta["filename"]} '
                    f'(Chunk {meta["chunk_id"]})'

                )

                break



    return context, citations




# -----------------------------
# Prompt
# -----------------------------

def build_prompt(question, context, preferences):


    return f"""

You are an Enterprise Knowledge Agent.

User preferences:

{preferences}


Answer ONLY using the provided context.

If the answer is not available in the context,
reply exactly:

"I couldn't find this information in the uploaded documents."


Context:

{context}


Question:

{question}


Answer:

"""




# -----------------------------
# Main RAG Function
# -----------------------------

def ask_agent(user_id, question, top_k=3):


    # Load user memory

    preferences = get_preferences(
        user_id
    )


    # Retrieve documents

    context, citations = retrieve_context(

        question,

        top_k

    )



    prompt = build_prompt(

        question,

        context,

        preferences

    )



    answer = llm.invoke(

        prompt

    )


    return answer, citations