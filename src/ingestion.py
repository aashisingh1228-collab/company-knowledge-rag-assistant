
from pathlib import Path

from src.document_loader import load_document
from src.chunker import fixed_size_chunking, recursive_chunking
from src.embeddings import EmbeddingModel
from src.vector_database import VectorDatabase


class DocumentIngestion:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_db = VectorDatabase()

    def ingest_document(self, file_path, chunking_strategy="recursive"):

        # 1. Extract document text
        document = load_document(file_path)
        text = document["text"]

        print(f"\nProcessing: {document['file_name']}")

        # 2. Select chunking strategy
        if chunking_strategy == "fixed":

            chunks = fixed_size_chunking(
                text,
                chunk_size=500,
                chunk_overlap=50
            )

        elif chunking_strategy == "recursive":

            chunks = recursive_chunking(
                text,
                chunk_size=500,
                chunk_overlap=50
            )

        else:
            raise ValueError(
                "Invalid chunking strategy. Choose 'fixed' or 'recursive'."
            )

        if not chunks:
            raise ValueError("No text chunks were generated.")

        print(f"Chunking strategy: {chunking_strategy}")
        print(f"Generated {len(chunks)} chunks.")

        # 3. Generate embeddings
        embeddings = self.embedding_model.generate_embeddings(chunks)

        # 4. Prepare metadata
        metadata = [
            {
                "file_name": document["file_name"],
                "file_type": document["file_type"],
                "chunk_index": index,
                "chunking_strategy": chunking_strategy
            }
            for index in range(len(chunks))
        ]

        # 5. Remove old chunks of this document
        self.vector_db.collection.delete(
            where={"file_name": document["file_name"]}
        )

        # 6. Store new chunks
        self.vector_db.add_documents(
            chunks,
            embeddings,
            metadata
        )

        return len(chunks)

    def ingest_directory(
        self,
        directory="documents",
        chunking_strategy="recursive"
    ):

        directory = Path(directory)

        supported_extensions = [".pdf", ".docx", ".txt"]

        if not directory.exists() or not directory.is_dir():
            raise ValueError(
                f"Document directory not found: {directory}"
            )

        files = [
            file for file in directory.iterdir()
            if file.is_file()
            and file.suffix.lower() in supported_extensions
        ]

        if not files:
            raise ValueError("No supported documents found.")

        total_chunks = 0
        successful_documents = 0
        failed_documents = []

        for file_path in sorted(files):

            try:
                count = self.ingest_document(
                    file_path,
                    chunking_strategy=chunking_strategy
                )

                total_chunks += count
                successful_documents += 1

            except Exception as error:
                failed_documents.append(
                    (file_path.name, str(error))
                )
                print(f"Failed to process {file_path.name}: {error}")

        # 7. Display ingestion summary
        print("\n========== INGESTION SUMMARY ==========")
        print(f"Chunking strategy: {chunking_strategy}")
        print(f"Documents found: {len(files)}")
        print(f"Documents processed: {successful_documents}")
        print(f"Documents failed: {len(failed_documents)}")
        print(f"Total chunks stored: {total_chunks}")

        if failed_documents:
            print("\nFailed documents:")

            for file_name, error in failed_documents:
                print(f"- {file_name}: {error}")

        print("=======================================")

        return total_chunks
