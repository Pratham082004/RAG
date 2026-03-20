from rag.llm import generate_response
import json


def extract_financials_llm(context):
    prompt = f"""
You are a financial data extraction system.

Extract the following fields from the text:

- Revenue
- Net Profit

Return STRICT JSON ONLY (no explanation):

{{
  "revenue": "value with unit",
  "profit": "value with unit"
}}

Rules:
- Prefer values with units like crores/lakhs
- Ignore random numbers
- If multiple values exist, pick the FINAL reported figures

Text:
{context}
"""

    response = generate_response(prompt)

    print("LLM RAW:", response)  # debug

    try:
        return json.loads(response)
    except:
        return {}