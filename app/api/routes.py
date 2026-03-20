from flask import Blueprint, request, jsonify
from rag.vector_store import load_vector_store
from rag.embeddings import get_embeddings
from rag.rag_pipeline import ask_question

api = Blueprint("api", __name__)

embeddings = get_embeddings()
vector_db = load_vector_store("faiss_index", embeddings)

@api.route("/ask", methods=["POST"])
def ask():
    data = request.json
    query = data.get("query")

    answer = ask_question(vector_db, query)

    return jsonify({"response": answer})