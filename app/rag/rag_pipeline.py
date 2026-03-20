from rag.retriever import get_retriever
from rag.llm import generate_response
from rag.prompt import build_prompt
from rag.insight_engine import generate_insights
from rag.financial_extractor import extract_financials
from rag.smart_extractor import extract_financials_llm


# ✅ Validation function (IMPORTANT)
def is_valid_financial(data):
    if not data:
        return False

    revenue = str(data.get("revenue", "")).lower()
    profit = str(data.get("profit", "")).lower()

    # Must have meaningful values
    if len(revenue) < 5 or len(profit) < 5:
        return False

    # Prefer unit-based values
    if "crore" in revenue or "lakh" in revenue:
        return True

    return False


def ask_question(vector_db, query):
    retriever = get_retriever(vector_db)

    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    # 🔹 STEP 1: Try regex extraction
    extracted_data = extract_financials(context)
    print("🔍 REGEX EXTRACTED:", extracted_data)

    # 🔹 STEP 2: Validate extraction
    if not is_valid_financial(extracted_data):
        print("⚠️ Falling back to LLM extraction...")
        extracted_data = extract_financials_llm(context)
        print("🤖 LLM EXTRACTED:", extracted_data)

    # 🔹 STEP 3: Generate insights AFTER correct extraction
    insights = generate_insights(extracted_data)

    # 🔹 STEP 4: Generate final answer
    prompt = build_prompt(context, query)
    answer = generate_response(prompt)

    return {
        "answer": answer,
        "insights": insights,
        "extracted_data": extracted_data
    }