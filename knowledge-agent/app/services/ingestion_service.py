import os
import fitz
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_text(filepath):

    extension = Path(filepath).suffix.lower()

    if extension == ".pdf":

        pdf = fitz.open(filepath)

        text = ""

        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text


    elif extension in [".txt", ".md"]:

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as f:

            return f.read()


    else:

        return None



def create_chunks(text):

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=500,

        chunk_overlap=100

    )


    return splitter.split_text(text)