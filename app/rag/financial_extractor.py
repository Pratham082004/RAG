import re


# ✅ Clean messy PDF text
def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"(?<=\d)\s+(?=\d)", "", text)
    return text


# ✅ Validate numbers (remove garbage OCR values)
def is_valid_number(num):
    if not num or not num[0].isdigit():
        return False

    if num.count(",") > 3:
        return False

    try:
        val = float(num.replace(",", ""))
        return 1000 < val < 1e9
    except:
        return False


# ✅ Convert safely
def to_float(num):
    try:
        return float(num.replace(",", ""))
    except:
        return 0


# ✅ Extract with keyword context
def extract_by_keyword(text, keywords):
    pattern = rf"({'|'.join(keywords)})[^₹\d]{{0,100}}(₹\s?[\d,]+\.?\d+\s*(?:crores|crore|lakhs|lakh)?)"
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(2) if match else None


# ✅ Fallback logic (if keyword fails)
def smart_fallback(numbers):
    numbers = sorted(numbers, key=to_float, reverse=True)

    if len(numbers) < 3:
        return {}

    return {
        "revenue": numbers[2],   # usually revenue sits here
        "profit": numbers[-2]    # smaller but meaningful
    }


# ✅ MAIN FUNCTION
def extract_financials(text):
    text = clean_text(text)
    data = {}

    # 🔹 Extract all raw numbers
    raw_numbers = re.findall(r"(?:₹|Rs\.?|INR)?\s?([\d,]+\.?\d+)", text)
    clean_numbers = [n for n in raw_numbers if is_valid_number(n)]

    if clean_numbers:
        sorted_nums = sorted(clean_numbers, key=to_float, reverse=True)
        data["all_amounts"] = sorted_nums[:10]

    # 🔹 Extract revenue using context
    revenue = extract_by_keyword(
        text,
        ["total revenue", "revenue", "income from operations", "total income"]
    )

    if revenue:
        data["revenue"] = revenue

    # 🔹 Extract profit using context
    profit = extract_by_keyword(
        text,
        ["net profit", "profit after tax", "pat"]
    )

    if profit:
        data["profit"] = profit

    # 🔹 Fallback if missing
    if "revenue" not in data or "profit" not in data:
        fallback = smart_fallback(clean_numbers)

        if "revenue" not in data and "revenue" in fallback:
            data["revenue"] = fallback["revenue"]

        if "profit" not in data and "profit" in fallback:
            data["profit"] = fallback["profit"]

    return data