import chromadb


COLLECTION_NAME = "enterprise_documents"


def connect_vector_db(db_path):
    """
    Connect to ChromaDB.
    """

    client = chromadb.PersistentClient(path=db_path)

    return client


def get_collection(client):
    """
    Create or retrieve collection.
    """

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    return collection


def store_embeddings(collection, chunk_df, embeddings):
    """
    Store all document embeddings in ChromaDB.
    """

    collection.add(

        ids=[
            f"{row['filename']}_{row['chunk_id']}"
            for _, row in chunk_df.iterrows()
        ],

        embeddings=embeddings.tolist(),

        documents=chunk_df["chunk"].tolist(),

        metadatas=[

            {
                "filename": row["filename"],
                "chunk_id": int(row["chunk_id"])
            }

            for _, row in chunk_df.iterrows()

        ]

    )

    print(f"{collection.count()} embeddings stored successfully.")


def semantic_search(collection, embedding_model, question, top_k=3):
    """
    Perform semantic search.
    """

    query_embedding = embedding_model.encode(question)

    results = collection.query(

        query_embeddings=[query_embedding.tolist()],

        n_results=top_k

    )

    return results


def display_results(results):
    """
    Display retrieved chunks.
    """

    for doc, meta in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):

        print("=" * 70)

        print("Document :", meta["filename"])
        print("Chunk    :", meta["chunk_id"])

        print("-" * 70)

        print(doc)

        print()