
from langchain_text_splitters import RecursiveCharacterTextSplitter

from enterprise_knowledge.models.documents import Document
from enterprise_knowledge.models.chunk import Chunk
from enterprise_knowledge.models.config import settings

from enterprise_knowledge.ingestion.relationship_mapping import (
    get_document_service_mapping
)


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.CHUNK_SIZE,
    chunk_overlap=settings.CHUNK_OVERLAP,
    separators=["\n\n", "\n", " ", ""]
)


def chunk_document(
    document: Document,
    document_service_mapping: dict[str, list[str]]
) -> list[Chunk]:

    text_chunks = text_splitter.split_text(document.content)

    # Get services associated with this document
    related_services = document_service_mapping.get(
        document.document_id,
        []
    )

    chunks = []

    for index, text_content in enumerate(text_chunks):

        chunk = Chunk(
            chunk_id=f"{document.document_id}-CHUNK-{index + 1:03d}",
            document_id=document.document_id,
            content=text_content,
            metadata={
                **document.metadata,
                "related_services": related_services,
                "chunk_index": index,
                "total_chunks": len(text_chunks)
            }
        )

        chunks.append(chunk)

    return chunks


def chunk_all_documents(documents: list[Document]) -> list[Chunk]:

    # Fetch relationships once for all documents
    document_service_mapping = get_document_service_mapping()

    all_chunk = []

    for document in documents:

        document_chunks = chunk_document(
            document,
            document_service_mapping
        )

        all_chunk.extend(document_chunks)

    return all_chunk
