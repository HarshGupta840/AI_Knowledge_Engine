#registers document metadata in PostgreSQL
import re

from sqlalchemy import text

from enterprise_knowledge.database.connection import engine


def generate_document_id():
    query = text("""
        SELECT document_id
        FROM documents
        WHERE document_id LIKE 'DOC-%'
    """)

    with engine.connect() as connection:
        existing_ids = connection.execute(query).scalars().all()

    numbers = [
        int(match.group(1))
        for document_id in existing_ids
        if (match := re.fullmatch(r"DOC-(\d+)", document_id))
    ]

    next_number = max(numbers, default=0) + 1

    return f"DOC-{next_number:03d}"



def document_exists(storage_uri: str) -> bool:

    query = text("""
        SELECT EXISTS (
            SELECT 1
            FROM documents
            WHERE storage_uri = :storage_uri
        )
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"storage_uri": storage_uri}
        ).scalar_one()

    return result

def register_document(metadata: dict):
    # step 1: Check if the document already exists
    if document_exists(metadata["storage_uri"]):
        print(f"Already registered: {metadata['storage_uri']}")
        return None
    # step 2: Generate a new document ID
    document_id = generate_document_id()

    # step 3: Insert the new document into the database
    insert_query = text("""
        INSERT INTO documents (document_id, title, document_type, storage_uri, access_level)
        VALUES (:document_id, :title, :document_type, :storage_uri, :access_level)
    """)

    with engine.begin() as connection:
        connection.execute(
            insert_query,
            {
                "document_id": document_id,
                "title": metadata["title"],
                "document_type": metadata["document_type"],
                "storage_uri": metadata["storage_uri"],
                "access_level": metadata["access_level"]
            }
        )
    print(f"Registered new document: {metadata['storage_uri']} with ID: {document_id}")
    return document_id







from pathlib import PurePosixPath

from enterprise_knowledge.ingestion.relationship_mapping import (
    DOCUMENT_SERVICE_MAPPING
)


#insert into the table document-services relationship

def register_document_services():

    query = text("""
        INSERT INTO document_related_services (
            document_id,
            service_id
        )
        SELECT
            d.document_id,
            s.service_id
        FROM documents d
        CROSS JOIN services s
        WHERE d.storage_uri = :storage_uri
          AND s.service_id = :service_id
        ON CONFLICT (document_id, service_id) DO NOTHING
    """)

    with engine.begin() as connection:

        for relative_path, service_ids in DOCUMENT_SERVICE_MAPPING.items():

            storage_uri = (
                PurePosixPath("data/raw/markdown") / relative_path
            ).as_posix()

            for service_id in service_ids:

                connection.execute(
                    query,
                    {
                        "storage_uri": storage_uri,
                        "service_id": service_id
                    }
                )

    print("Document-service relationships registered successfully.")
