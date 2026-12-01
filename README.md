# Company Knowledge RAG Assistant

An AI-powered Company Knowledge Assistant built using Retrieval-Augmented Generation (RAG). It allows employees to ask questions about company policies and documents and receive context-based answers with source references.

## Project Overview

The Company Knowledge RAG Assistant uses document retrieval and Generative AI to answer questions from company documents.

Instead of generating answers from general knowledge, the application retrieves relevant information from uploaded documents and uses Google's Gemini model to generate responses.

## Features

- Supports PDF, DOCX and TXT documents.
- Extracts text from uploaded documents.
- Supports Fixed-Size and Recursive Text Chunking.
- Generates embeddings using Sentence Transformers.
- Stores document embeddings in ChromaDB.
- Performs semantic search to retrieve relevant information.
- Generates answers using Google Gemini.
- Displays source filenames and chunk references.
- Supports multiple document uploads.
- Provides an interactive Streamlit chatbot.
- Handles questions when information is unavailable in the documents.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Google Gemini | AI answer generation |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| LangChain Text Splitters | Recursive text chunking |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| python-dotenv | Environment variable management |

## Project Structure

```text
company-knowledge-rag/
│
├── documents/
│   ├── company_policy.txt
│   ├── hr_policy.txt
│   ├── it_policy.pdf
│   ├── attendance_policy.docx
│   ├── finance_policy.pdf
│   └── employee_handbook.docx
│
├── src/
│   ├── document_loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_database.py
│   ├── ingestion.py
│   ├── retrieval.py
│   └── generator.py
│
├── vector_store/
│
├── main.py
├── config.py
├── requirements.txt
├── .env
└── .gitignore
```

## How It Works

The application follows a Retrieval-Augmented Generation pipeline.

1. **Document Loading:** Extracts text from PDF, DOCX and TXT files.
2. **Text Chunking:** Splits extracted text into smaller chunks using fixed-size or recursive chunking.
3. **Embedding Generation:** Converts text chunks into numerical vectors using Sentence Transformers.
4. **Vector Storage:** Stores embeddings and document metadata in ChromaDB.
5. **Semantic Retrieval:** Converts the user's question into an embedding and retrieves relevant document chunks.
6. **Answer Generation:** Sends the retrieved context and user question to Google Gemini.
7. **Source References:** Displays the source documents and corresponding chunk numbers with the generated answer.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd company-knowledge-rag
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Google Gemini API key.

**Important:** Never upload your actual API key to GitHub.

### 6. Run the application

```bash
streamlit run main.py
```

The application will open in your browser.

## How to Use

1. Start the Streamlit application.
2. Upload company documents through the sidebar.
3. Click the **Ingest Documents** button.
4. Wait for document processing to finish.
5. Enter a question in the chatbot.
6. View the generated answer and its source references.
7. Expand **View retrieved documents** to inspect the retrieved text.

## Example Questions

- How many paid leaves do employees receive per year?
- How often should employees change their passwords?
- What is the meal allowance for official travel?
- How many days of advance notice are required for leave?
- What is the company's resignation notice period?

## Current Project Status

The application has been implemented and tested with sample company documents.

Implemented components include document loading, chunking, embedding generation, vector storage, semantic retrieval, Gemini-based answer generation, document uploads and the Streamlit chatbot.

Basic functional tests have been performed for factual questions, missing information, multi-document questions and numerical calculations.

Further evaluation and improvements may be added in future versions.

## Author

**Aashi Singh**

Generative AI Project – Company Knowledge RAG Assistant