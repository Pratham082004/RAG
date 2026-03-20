def get_retriever(vector_db, k=3):
    return vector_db.as_retriever(search_kwargs={"k": k})