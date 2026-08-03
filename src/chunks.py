from pathlib import Path

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)
from liteparse import LiteParse

parser = LiteParse()


def read_pdf(pdf_path):

    parser = LiteParse(
        output_format="markdown",
        image_mode="placeholder",
        extract_links=True,
        extract_annotations=True,
    )
    result = parser.parse(pdf_path)
    return result.text.replace("---", "")


def get_chunks(pdf_content: str):

    headers = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
        ("####", "Header 4"),
    ]
    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers, strip_headers=True
    )
    chunks = splitter.split_text(pdf_content)

    # 3. Setup the secondary Text Splitter for long paragraphs
    # Adjust chunk_size to your preferred character limit
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["/n", ". "], keep_separator="end", chunk_size=1024, chunk_overlap=20
    )

    # 4. Process and split long chunks while preserving metadata
    final_chunks = text_splitter.split_documents(chunks)

    return final_chunks


def get_docs(chunks: list):
    docs = []

    for chunk in chunks:
        doc = ""
        metadata = chunk.metadata

        if "Header 1" in metadata:
            doc += f"# {metadata['Header 1']}\n"

        if "Header 2" in metadata:
            doc += f"## {metadata['Header 2']}\n"

        if "Header 3" in metadata:
            doc += f"### {metadata['Header 3']}\n"
        if "Header 4" in metadata:
            doc += f"#### {metadata['Header 4']}\n"

        doc += chunk.page_content
        docs.append(doc)

    return docs
