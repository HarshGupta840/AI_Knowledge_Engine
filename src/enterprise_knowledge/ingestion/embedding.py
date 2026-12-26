from sentence_transformers import SentenceTransformer
from enterprise_knowledge.models.chunk import Chunk

class EmbeddingGenerator:
    def __init__(self):
        self.model=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        #genrate the embeddings when chunk as input is given
    def genrate_embedding(self,text:str)->list[float]:
        embedding=self.model.encode(text)
        return embedding.tolist()

    def genrate_Chunk_embedding(self,chunks:list[Chunk])->list[dict]:
        texts = [chunk.content for chunk in chunks]

        embeddings = self.model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True
    )
        embedded_chunks = []
        for chunk,embedding in zip(chunks,embeddings):
            embedded_chunks.append({
            "chunk_id": chunk.chunk_id,
            "document_id": chunk.document_id,
            "content": chunk.content,
            "metadata": chunk.metadata,
            "embedding": embedding.tolist()
        })
        return embedded_chunks
