def fact_check(results: dict) -> dict:
    issues = []

    financial_data = results.get("financial_data", {})

    for key, value in financial_data.items():
        if value is None:
            issues.append(f"Missing value for {key}")

    return {
        "verification_status": "completed",
        "missing_data_issues": issues,
        "confidence_score": 0.75 if issues else 0.9,
        "note": "Production version should cross-check SEC filings, financial API, and news sources."
    }
