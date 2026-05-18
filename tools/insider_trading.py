def get_insider_trading(ticker: str) -> dict:
    try:
        # In a production environment, this would fetch from SEC Form 4 or a financial API
        return {
            "ticker": ticker,
            "recent_activity": "Net Selling",
            "last_3_months_buys": 2,
            "last_3_months_sells": 15,
            "notable_transactions": "CEO sold 50,000 shares on May 15, 2024.",
            "note": "This is mock data. Connect a real insider trading API for production use."
        }
    except Exception as e:
        return {"error": str(e)}
