from langchain_text_splitters import RecursiveCharacterTextSplitter

from enterprise_knowledge.models.documents import Document
from enterprise_knowledge.models.chunk import Chunk
from enterprise_knowledge.models.config import settings


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.CHUNK_SIZE,
    chunk_overlap=settings.CHUNK_OVERLAP,
    separators=["\n\n", "\n", " ", ""]
)


def chunk_document(document: Document) -> list[Chunk]:

    text_chunks = text_splitter.split_text(document.content)

    chunks = []

    for index, text_content in enumerate(text_chunks):

        chunk = Chunk(
            chunk_id=f"{document.document_id}-CHUNK-{index + 1:03d}",
            document_id=document.document_id,
            content=text_content,
            metadata={
                **document.metadata,
                "chunk_index": index,
                "total_chunks": len(text_chunks)
            }
        )

        chunks.append(chunk)

    return chunks

def chunk_all_documents(documents:list[Document])->list[Chunk]:
    all_chunk=[]
    for document in documents:
        document_Chunk=chunk_document(document)
        all_chunk.extend(document_Chunk)
    return all_chunk
