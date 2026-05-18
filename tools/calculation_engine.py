def safe_divide(a, b):
    try:
        if a is None or b in [None, 0]:
            return None
        return a / b
    except Exception:
        return None

def calculate_ratios(financial_data: dict) -> dict:
    revenue = financial_data.get("revenue")
    gross_profit = financial_data.get("gross_profit")
    net_income = financial_data.get("net_income")

    return {
        "gross_margin": safe_divide(gross_profit, revenue),
        "net_margin": safe_divide(net_income, revenue),
        "debt_to_equity": financial_data.get("debt_to_equity"),
        "current_ratio": financial_data.get("current_ratio"),
        "return_on_equity": financial_data.get("return_on_equity"),
        "pe_ratio": financial_data.get("trailing_pe")
    }
