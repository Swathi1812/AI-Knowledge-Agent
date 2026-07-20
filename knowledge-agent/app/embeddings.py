import os
import json
import numpy as np
import pandas as pd

from sentence_transformers import SentenceTransformer


MODEL_NAME = "BAAI/bge-small-en-v1.5"


def load_embedding_model():
    """
    Load the sentence embedding model.
    """

    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Embedding model loaded.")

    return model


def generate_embeddings(chunk_csv_path):
    """
    Read document chunks and generate embeddings.
    """

    chunk_df = pd.read_csv(chunk_csv_path)

    if chunk_df.empty:
        raise ValueError("No document chunks found.")

    model = load_embedding_model()

    embeddings = model.encode(
        chunk_df["chunk"].tolist(),
        show_progress_bar=True
    )

    print(f"{len(embeddings)} embeddings generated.")

    return chunk_df, embeddings, model


def save_embeddings(embeddings, output_path):
    """
    Save embeddings as a NumPy (.npy) file.
    """

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    np.save(
        output_path,
        embeddings
    )

    print(f"Embeddings saved to {output_path}")


def save_model_info(embeddings, output_path):
    """
    Save embedding model information.
    """

    info = {

        "model": MODEL_NAME,

        "dimension": embeddings.shape[1],

        "total_embeddings": len(embeddings)

    }

    with open(output_path, "w") as f:

        json.dump(
            info,
            f,
            indent=4
        )

    print(f"Model information saved to {output_path}")