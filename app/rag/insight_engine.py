def parse_number(value):
    import re

    if not value:
        return None

    num = float(re.sub(r"[^\d.]", "", value))

    if "crore" in value.lower():
        return num
    elif "lakh" in value.lower():
        return num / 100
    else:
        return None  # unknown unit


def generate_insights(data):
    insights = []

    revenue = parse_number(data.get("revenue", ""))
    profit = parse_number(data.get("profit", ""))

    if revenue and profit:
        margin = (profit / revenue) * 100

        insights.append(f"Net profit margin ≈ {margin:.2f}%")

        if margin < 5:
            insights.append("Low profitability")
        elif margin > 15:
            insights.append("Strong profitability")

    else:
        insights.append("⚠️ Could not compute margin due to unit mismatch")

    return insights