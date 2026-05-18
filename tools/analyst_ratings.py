import yfinance as yf

def get_analyst_ratings(ticker: str) -> dict:
    try:
        stock = yf.Ticker(ticker)
        recommendations = stock.recommendations
        
        # yfinance recommendations format can be variable, providing a safe fallback
        summary = stock.info.get("recommendationKey", "none").replace("_", " ").title()
        target_mean = stock.info.get("targetMeanPrice")
        
        return {
            "ticker": ticker,
            "consensus_rating": summary,
            "target_mean_price": target_mean,
            "note": "Data fetched via yfinance info."
        }
    except Exception as e:
        return {"error": str(e)}
