
from langchain_text_splitters import RecursiveCharacterTextSplitter

from enterprise_knowledge.models.documents import Document
from enterprise_knowledge.models.chunk import Chunk
from enterprise_knowledge.models.config import settings

from enterprise_knowledge.ingestion.relationship_mapping import (
    get_document_service_mapping
)


def create_text_splitter(
    chunk_size: int,
    chunk_overlap: int
) -> RecursiveCharacterTextSplitter:
    """
    Create a text splitter using the requested chunk configuration.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0:
        raise ValueError("chunk_overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size."
        )

    return RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )


def chunk_document(
    document: Document,
    chunk_size: int | None = None,
    chunk_overlap: int | None = None
) -> list[Chunk]:
    """
    Split one document into chunks.

    If chunk configuration is not provided, use production defaults.
    """

    effective_chunk_size = (
        settings.CHUNK_SIZE if chunk_size is None else chunk_size
    )

    effective_chunk_overlap = (
        settings.CHUNK_OVERLAP
        if chunk_overlap is None
        else chunk_overlap
    )

    text_splitter = create_text_splitter(
        chunk_size=effective_chunk_size,
        chunk_overlap=effective_chunk_overlap
    )

    text_chunks = text_splitter.split_text(document.content)


    chunks = []

    for index, text_content in enumerate(text_chunks):

        chunk = Chunk(
            chunk_id=f"{document.document_id}-CHUNK-{index + 1:03d}",
            document_id=document.document_id,
            content=text_content,
            metadata={
                **document.metadata,
                "chunk_size": effective_chunk_size,
                "chunk_overlap": effective_chunk_overlap
            }
        )

        chunks.append(chunk)

    return chunks


def chunk_all_documents(
    documents: list[Document],
    chunk_size: int | None = None,
    chunk_overlap: int | None = None
) -> list[Chunk]:
    """
    Chunk all documents using one consistent configuration.
    """

    document_service_mapping = get_document_service_mapping()

    all_chunks = []

    for document in documents:

        document_chunks = chunk_document(
            document=document,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        all_chunks.extend(document_chunks)

    return all_chunks
