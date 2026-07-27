from pathlib import Path

# First import the chunker you want from Chonkie
from chonkie import RecursiveChunker
from liteparse import LiteParse

# Initialize the chunker
chunker = RecursiveChunker(chunk_size=1024)

parser = LiteParse()


def read_pdf(pdf_path: Path):
    result = parser.parse(pdf_path)
    return result.text


def get_chunks(pdf_content: str):

    # Chunk some text
    chunks = chunker(pdf_content)

    return chunks
