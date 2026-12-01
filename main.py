
import streamlit as st
from pathlib import Path

from src.retrieval import Retriever
from src.generator import AnswerGenerator
from src.ingestion import DocumentIngestion


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Company Knowledge Assistant",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# 2. APPLICATION HEADING
# ==========================================

st.title("📚 Company Knowledge RAG Assistant")

st.write(
    "Ask questions about company policies, HR rules, "
    "IT security, finance and employee guidelines."
)

st.divider()


# ==========================================
# 3. INITIALIZE RAG COMPONENTS
# ==========================================

@st.cache_resource
def initialize_rag():

    retriever = Retriever()
    generator = AnswerGenerator()
    ingestion = DocumentIngestion()

    return retriever, generator, ingestion


try:
    retriever, generator, ingestion = initialize_rag()

    st.success("Knowledge base connected successfully!")

except Exception as error:
    st.error(f"Unable to initialize the RAG system: {error}")
    st.stop()


# ==========================================
# 4. SIDEBAR SETTINGS
# ==========================================

st.sidebar.header("Settings")

top_k = st.sidebar.selectbox(
    "Number of documents to retrieve",
    options=[3, 5, 8],
    index=0
)

st.sidebar.info(
    "The assistant searches your company documents "
    "and generates answers using Gemini."
)


# ==========================================
# 5. DOCUMENT UPLOAD SECTION
# ==========================================

st.sidebar.divider()

st.sidebar.header("📂 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Upload company documents",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if st.sidebar.button(
    "Ingest Documents",
    disabled=not uploaded_files
):

    documents_directory = Path("documents")
    documents_directory.mkdir(exist_ok=True)

    successful_files = 0
    failed_files = []

    with st.sidebar.status(
        "Processing documents...",
        expanded=True
    ) as status:

        for uploaded_file in uploaded_files:

            try:
                file_path = documents_directory / uploaded_file.name

                # Save uploaded document
                file_path.write_bytes(uploaded_file.getvalue())

                st.write(f"Processing: {uploaded_file.name}")

                # Ingest document using recursive chunking
                chunk_count = ingestion.ingest_document(
                    file_path,
                    chunking_strategy="recursive"
                )

                successful_files += 1

                st.write(
                    f"Successfully processed {uploaded_file.name}: "
                    f"{chunk_count} chunks"
                )

            except Exception as error:

                failed_files.append(
                    (uploaded_file.name, str(error))
                )

        if failed_files:
            status.update(
                label="Document upload completed with errors",
                state="error"
            )
        else:
            status.update(
                label="All documents processed successfully!",
                state="complete"
            )

    if successful_files:
        st.sidebar.success(
            f"{successful_files} document(s) ingested successfully!"
        )

    if failed_files:
        for file_name, error in failed_files:
            st.sidebar.error(f"{file_name}: {error}")

    if successful_files:
        st.rerun()


# ==========================================
# 6. CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================
# 7. USER INPUT
# ==========================================

question = st.chat_input(
    "Ask a question about company policies..."
)


# ==========================================
# 8. GENERATE ASSISTANT RESPONSE
# ==========================================

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching company documents..."):

            try:
                retrieved_documents = retriever.retrieve(
                    question,
                    top_k=top_k
                )

                answer = generator.generate_answer(
                    question,
                    retrieved_documents
                )

                st.markdown(answer)

                # Display retrieved source documents
                if retrieved_documents:

                    with st.expander("View retrieved documents"):

                        for index, document in enumerate(
                            retrieved_documents,
                            start=1
                        ):

                            st.markdown(
                                f"**Source {index}: "
                                f"{document['metadata']['file_name']}**"
                            )

                            st.write(document["content"])

                            st.divider()

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                error_message = (
                    f"Sorry, something went wrong: {error}"
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


# ==========================================
# 9. CLEAR CHAT
# ==========================================

if st.sidebar.button("Clear Chat"):

    st.session_state.messages = []
    st.rerun()
