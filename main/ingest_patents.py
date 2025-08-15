import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

# Path to your patent PDF files
PATENT_PDF_DIR = "data/patents"
VECTOR_DB_DIR = "data/patent_db"

def ingest_data():
    documents = []
    for filename in os.listdir(PATENT_PDF_DIR):
        if filename.endswith(".pdf"):
            file_path = os.path.join(PATENT_PDF_DIR, filename)
            print(f"Processing {filename}...")
            loader = PyPDFLoader(file_path)
            # Use a try-except block to handle potential parsing errors
            try:
                documents.extend(loader.load())
            except Exception as e:
                print(f"Failed to load {filename}: {e}")
                continue # Skip to the next file if an error occurs

    # Check if any documents were successfully loaded
    if not documents:
        print("Error: No documents were loaded. The PDFs might be empty or unreadable.")
        return # Exit the function

    # Split documents into smaller, manageable chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)
    
    # Check if any chunks were created
    if not chunks:
        print("Error: No text chunks were created. The loaded documents might be empty.")
        return # Exit the function

    # Create embeddings and store them in a vector database
    embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # This is the line that was originally causing the error
    # It will now only be reached if 'chunks' is not empty
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=VECTOR_DB_DIR
    )
    print(f"Ingested {len(chunks)} chunks into ChromaDB.")

if __name__ == "__main__":
    ingest_data()