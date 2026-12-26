#finds files and extracts basic metadata

from pathlib import Path

filepath=Path(__file__).resolve().parent.parent.parent.parent
document_directory=filepath / "data" / "raw"/"markdown"

def extract_title(file_path: Path) -> str:
    """Extract the first H1 heading from a Markdown file."""

    with file_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line.startswith("# "):
                return line[2:].strip()

    # Fallback: use filename if no H1 heading exists
    return file_path.stem.replace("_", " ").title()

# print(extract_title(document_directory / "example.md"))

def discover_documents():
    """Discover all Markdown documents in the specified directory."""
    documents = []
    print(f"Discovering documents in directory: {document_directory}")
    for file_path in document_directory.rglob("*.md"):
        relative_path = file_path.relative_to(filepath)
        metadata = {
            "title": extract_title(file_path),
            "document_type": "MARKDOWN",
            "storage_uri": relative_path.as_posix(),
            "access_level": "INTERNAL",
        }

        documents.append(metadata)
        print(documents)
    return documents