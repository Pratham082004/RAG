def build_prompt(context, query):
    return f"""
You are a financial analyst.

Answer the question clearly and concisely.

Rules:
- Max 5-6 lines
- No long tables
- No over-explanation
- Give direct answer first
- Then 2-3 bullet insights

Context:
{context}

Question:
{query}
"""