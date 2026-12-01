
from src.embeddings import EmbeddingModel
from src.vector_database import VectorDatabase


class Retriever:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_db = VectorDatabase()

    def retrieve(self, query, top_k=5):

        # Convert the question into an embedding
        query_embedding = self.embedding_model.generate_query_embedding(
            query
        )

        # Search for relevant document chunks
        results = self.vector_db.search(
            query_embedding,
            top_k=top_k
        )

        retrieved_documents = []

        if results["documents"]:
            documents = results["documents"][0]
            metadatas = results["metadatas"][0]
            distances = results["distances"][0]

            for document, metadata, distance in zip(
                documents, metadatas, distances
            ):
                retrieved_documents.append({
                    "content": document,
                    "metadata": metadata,
                    "distance": distance
                })

        return retrieved_documents
