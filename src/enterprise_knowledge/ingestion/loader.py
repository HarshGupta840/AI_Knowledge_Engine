from sqlalchemy import text
from enterprise_knowledge.database.connection import engine
from pathlib import Path
def fetch_register_documents():
    """we will fetch the registered document from the databse"""
    query = text("""
        SELECT
            document_id,
            title,
            document_type,
            storage_uri,
            access_level,
            version
        FROM documents
        ORDER BY document_id
    """)
    with engine.connect() as connection:
        result=connection.execute(query)
        document=result.mappings().all()
    return document


PROJECT_ROOT=Path(__file__).resolve().parents[3]
def read_document(storage_uri:str)->str:
    file_path=PROJECT_ROOT / storage_uri
    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found:{file_path}"
        )
    with file_path.open("r") as file:
        content=file.read()
    return content


from enterprise_knowledge.models.documents import Document
def load_document(document_record)->Document:
    content=read_document(document_record['storage_uri'])
    metadata = {
        "title": document_record["title"],
        "document_type": document_record["document_type"],
        "storage_uri": document_record["storage_uri"],
        "access_level": document_record["access_level"],
        "version": document_record["version"],
    }
    document = Document(
        document_id=document_record["document_id"],
        content=content,
        metadata=metadata
    )
    return document



def load_all_documents() -> list[Document]:

    document_records = fetch_register_documents()

    loaded_documents = []

    for record in document_records:

        document = load_document(record)

        loaded_documents.append(document)

    return loaded_documents