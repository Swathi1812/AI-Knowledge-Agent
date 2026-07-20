from fastapi import APIRouter, UploadFile, File

import shutil
import os


from app.services.ingestion_service import (
    extract_text,
    create_chunks
)

from app.services.embedding_service import (
    generate_embeddings
)

from app.vector_store import (
    connect_vector_db,
    get_collection,
    store_embeddings
)

import pandas as pd


router = APIRouter()


UPLOAD_FOLDER = r"C:\Users\Swathi Mithanthaya\Desktop\knowledge-agent\uploads"


CHROMA_PATH = r"C:\Users\Swathi Mithanthaya\Desktop\knowledge-agent\chroma_db"



@router.post("/upload")
async def upload_document(

    file: UploadFile = File(...)

):

    os.makedirs(
        UPLOAD_FOLDER,
        exist_ok=True
    )


    filepath = os.path.join(

        UPLOAD_FOLDER,

        file.filename

    )


    with open(filepath,"wb") as buffer:

        shutil.copyfileobj(

            file.file,

            buffer

        )


    text = extract_text(filepath)


    chunks = create_chunks(text)



    chunk_df = pd.DataFrame({

        "filename":
        [file.filename]*len(chunks),

        "chunk_id":
        list(range(len(chunks))),

        "chunk":
        chunks

    })


    embeddings = generate_embeddings(
        chunks
    )


    client = connect_vector_db(
        CHROMA_PATH
    )


    collection = get_collection(
        client
    )


    store_embeddings(

        collection,

        chunk_df,

        embeddings

    )


    return {

        "message":
        "Document indexed successfully.",

        "filename":
        file.filename,

        "chunks_created":
        len(chunks)

    }