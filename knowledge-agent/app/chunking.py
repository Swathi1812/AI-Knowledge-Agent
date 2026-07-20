import os
import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_text_splitter():
    """
    Create Recursive Character Text Splitter.
    """

    return RecursiveCharacterTextSplitter(

        chunk_size=500,

        chunk_overlap=100,

        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]

    )


def generate_chunks(metadata_csv, text_folder):
    """
    Generate chunks from extracted text files.
    """

    metadata = pd.read_csv(metadata_csv)

    splitter = create_text_splitter()

    all_chunks = []

    for _, row in metadata.iterrows():

        filepath = os.path.join(
            text_folder,
            row["text_file"]
        )

        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

        chunks = splitter.split_text(text)

        print(f"{row['filename']} → {len(chunks)} chunks")

        for index, chunk in enumerate(chunks):

            all_chunks.append({

                "filename": row["filename"],

                "chunk_id": index,

                "chunk_size": len(chunk),

                "chunk": chunk

            })

    chunk_df = pd.DataFrame(all_chunks)

    print()

    print(f"Total Documents : {metadata.shape[0]}")
    print(f"Total Chunks    : {len(chunk_df)}")

    print()

    print(chunk_df.groupby("filename").size())

    return chunk_df


def save_chunks(chunk_df, output_csv):
    """
    Save chunks to CSV.
    """

    chunk_df.to_csv(
        output_csv,
        index=False
    )

    print(f"Chunks saved to {output_csv}")


def preview_chunk(chunk_df, index=0):
    """
    Preview a chunk.
    """

    print("=" * 70)

    print(chunk_df.iloc[index]["chunk"])

    print("=" * 70)


def plot_chunk_distribution(chunk_df):
    """
    Plot chunk size distribution.
    """

    import matplotlib.pyplot as plt

    plt.figure(figsize=(8,4))

    plt.hist(chunk_df["chunk_size"], bins=20)

    plt.title("Chunk Size Distribution")

    plt.xlabel("Characters")

    plt.ylabel("Frequency")

    plt.show()