from langchain_community.vectorstores import FAISS

def create_vector_store(chunks, embeddings):
    vector_db = FAISS.from_documents(chunks, embeddings)
    return vector_db

def save_vector_store(vector_db, path="faiss_index"):
    vector_db.save_local(path)

def load_vector_store(path, embeddings):
    return FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )