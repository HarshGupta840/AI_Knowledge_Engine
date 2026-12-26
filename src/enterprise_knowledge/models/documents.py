from dataclasses import dataclass
from typing import Any
@dataclass
class Document:
    document_id: str
    content: str
    metadata: dict[str, Any]