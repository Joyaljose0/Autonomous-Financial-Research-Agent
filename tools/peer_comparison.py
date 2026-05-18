PEERS = {
    "TSLA": ["RIVN", "LCID", "GM", "F"],
    "AAPL": ["MSFT", "GOOGL", "Samsung"],
    "MSFT": ["GOOGL", "AMZN", "ORCL"],
    "NVDA": ["AMD", "INTC", "AVGO"]
}

def compare_peers(ticker: str) -> dict:
    return {
        "ticker": ticker,
        "peers": PEERS.get(ticker, ["MSFT", "GOOGL", "AMZN"]),
        "note": "Peer metrics can be expanded using yfinance."
    }
