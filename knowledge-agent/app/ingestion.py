import os
import fitz
import pandas as pd
from pathlib import Path


def create_folders(upload_folder, text_folder, metadata_folder):
    """
    Create required folders.
    """

    os.makedirs(upload_folder, exist_ok=True)
    os.makedirs(text_folder, exist_ok=True)
    os.makedirs(metadata_folder, exist_ok=True)


def read_pdf(filepath):
    """
    Read PDF file.
    """

    pdf = fitz.open(filepath)

    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text


def read_txt(filepath):
    """
    Read TXT file.
    """

    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def read_md(filepath):
    """
    Read Markdown file.
    """

    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def extract_text(filepath):
    """
    Detect file type and extract text.
    """

    extension = Path(filepath).suffix.lower()

    if extension == ".pdf":
        return read_pdf(filepath)

    elif extension == ".txt":
        return read_txt(filepath)

    elif extension == ".md":
        return read_md(filepath)

    else:
        return None


def load_documents(upload_folder):
    """
    Read all supported documents.
    """

    documents = []

    for filename in os.listdir(upload_folder):

        filepath = os.path.join(upload_folder, filename)

        text = extract_text(filepath)

        if text is None:
            continue

        text = " ".join(text.split())

        documents.append({

            "filename": filename,

            "filepath": filepath,

            "characters": len(text),

            "text": text

        })

    print(f"{len(documents)} document(s) loaded.")

    return documents


def save_extracted_text(documents, text_folder):
    """
    Save extracted text.
    """

    for doc in documents:

        filename = Path(doc["filename"]).stem + ".txt"

        output_path = os.path.join(
            text_folder,
            filename
        )

        with open(output_path, "w", encoding="utf-8") as f:

            f.write(doc["text"])

    print("Extracted text saved.")


def save_metadata(documents, metadata_csv_path):
    """
    Save document metadata.
    """

    metadata = []

    for doc in documents:

        metadata.append({

            "filename": doc["filename"],

            "text_file": Path(doc["filename"]).stem + ".txt",

            "characters": doc["characters"]

        })

    metadata_df = pd.DataFrame(metadata)

    metadata_df.to_csv(
        metadata_csv_path,
        index=False
    )

    print("Metadata saved.")

    return metadata_df


def preview_documents(documents, characters=400):
    """
    Print first few characters of each document.
    """

    for doc in documents:

        print("=" * 60)

        print(doc["filename"])

        print()

        print(doc["text"][:characters])

        print()