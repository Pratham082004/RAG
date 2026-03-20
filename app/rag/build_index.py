import os
from rag.loader import load_pdf
from rag.chunker import chunk_documents
from rag.embeddings import get_embeddings
from rag.vector_store import create_vector_store, save_vector_store

def build_index():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, "data", "reports", "sample.pdf")

    print("Looking for file at:", file_path)
    print("Exists:", os.path.exists(file_path))

    if not os.path.exists(file_path):
        raise FileNotFoundError("❌ PDF not found. Check path.")

    print("📄 Loading PDF...")
    docs = load_pdf(file_path)

    print("✂️ Chunking...")
    chunks = chunk_documents(docs)

    print(f"📊 Total Chunks: {len(chunks)}")

    print("🧠 Creating Embeddings...")
    embeddings = get_embeddings()

    print("🗄️ Creating Vector DB...")
    vector_db = create_vector_store(chunks, embeddings)

    print("💾 Saving Vector DB...")
    save_vector_store(vector_db)

    print("✅ Index Built Successfully!")

if __name__ == "__main__":
    build_index()