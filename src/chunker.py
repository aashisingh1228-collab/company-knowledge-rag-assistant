
from langchain_text_splitters import RecursiveCharacterTextSplitter


def fixed_size_chunking(text, chunk_size=500, chunk_overlap=50):
    """Split text into fixed-size character chunks."""

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Chunk overlap must be smaller than chunk size.")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        if end >= len(text):
            break

        start += chunk_size - chunk_overlap

    return chunks


def recursive_chunking(text, chunk_size=500, chunk_overlap=50):
    """Split text while preserving natural text boundaries."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len
    )

    return splitter.split_text(text)
