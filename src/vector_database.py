
import chromadb
import uuid


class VectorDatabase:

    def __init__(self, persist_directory="vector_store"):
        """Initialize the ChromaDB database."""

        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name="company_knowledge",
            metadata={"hnsw:space": "cosine"}
        )

        print("ChromaDB initialized successfully!")

    def add_documents(self, chunks, embeddings, metadata):
        """Store document chunks and their embeddings."""

        ids = [str(uuid.uuid4()) for _ in chunks]

        self.collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings.tolist(),
            metadatas=metadata
        )

        print(f"Successfully stored {len(chunks)} chunks!")

    def search(self, query_embedding, top_k=5):
        """Find the most relevant document chunks."""

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=min(top_k, self.collection.count())
        )

        return results
