from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

UPLOAD_FOLDER = BASE_DIR / "uploads"
TEXT_FOLDER = BASE_DIR / "extracted_text"
METADATA_CSV = BASE_DIR / "document_metadata.csv"
CHUNK_CSV = BASE_DIR / "document_chunks.csv"
EMBEDDING_FILE = BASE_DIR / "document_embeddings.npy"
MODEL_INFO = BASE_DIR / "model_info.json"
CHROMA_DB = BASE_DIR / "chroma_db"
MEMORY_DB = BASE_DIR / "user_memory.db"