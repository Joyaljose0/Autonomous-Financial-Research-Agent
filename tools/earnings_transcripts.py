def get_earnings_transcripts(ticker: str) -> dict:
    try:
        # In a production environment, this would call an API like Financial Modeling Prep or AlphaVantage
        return {
            "ticker": ticker,
            "latest_quarter": "Q1 2024",
            "management_sentiment": "Cautiously optimistic",
            "forward_guidance": "Expecting 10% YoY revenue growth. Supply chain issues stabilizing.",
            "key_risks_mentioned": ["Interest rates", "Raw material costs"],
            "note": "This is mock data. Connect a real transcript API for production use."
        }
    except Exception as e:
        return {"error": str(e)}
