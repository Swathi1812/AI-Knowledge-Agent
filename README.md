# AI-Knowledge-Agent

An end-to-end **Retrieval-Augmented Generation (RAG) based Enterprise Knowledge Agent** that enables users to upload documents, perform semantic search, generate grounded answers using an LLM, and maintain user-specific preferences through memory. The system integrates document processing, embedding generation, vector search, cross-encoder reranking, LLM-based response generation, and user memory management.

# Features
## 1. Document Ingestion
Supports:

- PDF
- TXT
- Markdown files

The ingestion pipeline:

- Extracts text from documents
- Cleans and normalizes content
- Stores extracted text
- Generates document metadata

Technologies:

- PyMuPDF
- Pandas
---
# 2. Intelligent Document Chunking

Large documents are divided into smaller context-preserving chunks using:

- Recursive Character Text Splitter
- Chunk Size: 500 characters
- Chunk Overlap: 100 characters

Benefits:

- Improves retrieval accuracy
- Maintains semantic context
- Enables efficient vector search

# 3. Embedding Generation

Document chunks are converted into vector representations using:
BAAI/bge-small-en-v1.5


Embedding model:

- Sentence Transformers
- 384-dimensional embeddings

These embeddings capture semantic meaning rather than only keyword similarity.

---

# 4. Vector Database

The system uses:
ChromaDB


for persistent vector storage.

Stored information:

- Document embeddings
- Text chunks
- Metadata

Metadata includes:

- Document filename
- Chunk ID

---

# 5. Semantic Retrieval

The system performs similarity search using vector embeddings.

Pipeline:

```
User Query
|
v
Query Embedding
|
v
ChromaDB Similarity Search
|
v
Top-N Candidate Chunks

```
Instead of exact keyword matching, the system retrieves documents based on semantic similarity.

---

# 6. Cross-Encoder Reranking

To improve retrieval precision, retrieved chunks are reranked using a CrossEncoder model.

Model:


cross-encoder/ms-marco-MiniLM-L-6-v2


Reranking pipeline:

```
Initial Retrieval
|
v
Top-N Similar Chunks
|
v
CrossEncoder Scoring
|
v
Top-k Relevant Chunks
|
v
LLM Context
```

The reranker compares:


(question, document chunk)


and assigns relevance scores before selecting the final context passed to the LLM.

---

# 7. Retrieval-Augmented Generation (RAG)

The complete RAG workflow:
```
             Documents
                 |
                 v
        Text Extraction
                 |
                 v
            Chunking
                 |
                 v
      Embedding Generation
                 |
                 v
            ChromaDB
                 |
                 |
            User Question 
                 |
                 v
        Semantic similarity search
                 |
                 v
            CrossEncoder Reranking
                 |
                 v
           Relevant Context
                 |
                 v
              Gemma3
                 |
                 v
          Answer +Source citation
```
The LLM generates answers only using retrieved document context.

If information is unavailable:


"I couldn't find this information in the uploaded documents."


This reduces hallucination and ensures grounded responses.

---

# 8. LLM Integration

The system uses:


Ollama


Model:


gemma3


The LLM receives:

- User question
- Retrieved context
- User preferences

and generates a final response.

---

# 9. User Memory System

The system supports personalized responses using:


SQLite


Stored information:

- User ID
- Preference key
- Preference value

Example:

```json
{
    "user_id": "user1",
    "preferences": {
        "reading_level": "beginner",
        "cloud_provider": "AWS"
    }
}
```

Memory is injected into the RAG prompt to personalize responses.
---
# 10. Project Structure
knowledge-agent/
```
│
├── app/
│   │
│   ├── main.py
│   ├── rag.py
│   ├── memory.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── reranker.py
│   ├── ingestion.py
│   └── chunking.py
│
├── api/
│   │
│   ├── ask.py
│   ├── memory_api.py
│   └── upload.py
│
├── evaluation/
│   │
│   ├── evaluation_questions.json
│   ├── evaluate.py
│   └── evaluation_results.json
│
├── uploads/
│
├── extracted_text/
│
├── chroma_db/
│
├── requirements.txt
│
└── README.md
```
---
# 11. Evaluation

The system includes automated RAG evaluation.

Evaluation tests:

Kubernetes knowledge
AWS knowledge
Resume-based questions
Out-of-context questions

Example:

Question:

```Who is the CEO of Microsoft?```

Expected behavior:

```I couldn't find this information in the uploaded documents.```

This evaluates the system's ability to avoid hallucination.
---
# 12. Technologies Used
```
Component	                  Technology
Backend	                    FastAPI
LLM	                        Ollama Gemma3
Embedding-Model	            BAAI/bge-small-en-v1.5
Reranker	                  cross-encoder/ms-marco-MiniLM-L-6-v2
Vector Database	            ChromaDB
Database	                  SQLite
Document Processing	        PyMuPDF
Chunking	                  LangChain RecursiveCharacterTextSplitter
Programming Language	      Python
```
---
# 13. Running the API
Shell
```
uvicorn app.main:app --reload
```
Browser (Swagger): 
```
http://127.0.0.1:8000/docs
```
# 14. Future Improvements
Add RAGAS based evaluation metrics
Add conversational history
Add streaming LLM responses
Add authentication and authorization
Containerize using Docker
Deploy on cloud infrastructure

# 15. Author

Swathi Mithanthaya

MTech Computer Science
Cloud Systems & Machine Learning Enthusiast
