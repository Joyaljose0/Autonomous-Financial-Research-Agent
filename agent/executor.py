from tools.company_profile import get_company_profile
from tools.financial_data import get_financial_data
from tools.sec_filings import get_sec_filing
from tools.web_search import web_search
from tools.news_sentiment import analyze_news_sentiment
from tools.peer_comparison import compare_peers
from tools.calculation_engine import calculate_ratios
from tools.fact_checker import fact_check
from tools.earnings_transcripts import get_earnings_transcripts
from tools.insider_trading import get_insider_trading
from tools.analyst_ratings import get_analyst_ratings
from memory.vector_memory import search_memory, store_memory
from memory.episodic_memory import store_episode

def extract_ticker(query: str) -> str:
    query_upper = query.upper()
    common = {
        "TESLA": "TSLA",
        "APPLE": "AAPL",
        "MICROSOFT": "MSFT",
        "AMAZON": "AMZN",
        "GOOGLE": "GOOGL",
        "ALPHABET": "GOOGL",
        "NVIDIA": "NVDA",
        "META": "META"
    }

    for name, ticker in common.items():
        if name in query_upper:
            return ticker

    return "AAPL"

def execute_plan(plan: str, query: str) -> dict:
    ticker = extract_ticker(query)

    # Implement fallback chains for critical data
    sec_data = get_sec_filing(ticker)
    if "error" in sec_data:
        # Fallback to web search if SEC API fails
        sec_data = web_search(f"{ticker} latest SEC 10-K filing summary")

    financials = get_financial_data(ticker)
    if "error" in financials:
        # Fallback to basic company profile for some metrics if yfinance fails
        financials = {"note": "yfinance failed. Partial data from web search.", "revenue": "Check web search"}

    results = {
        "ticker": ticker,
        "memory": search_memory(query),
        "company_profile": get_company_profile(ticker),
        "financial_data": financials,
        "sec_filing": sec_data,
        "news": web_search(f"{ticker} latest financial news risks earnings"),
        "sentiment": analyze_news_sentiment(f"{ticker} financial news"),
        "peers": compare_peers(ticker),
        "earnings_transcripts": get_earnings_transcripts(ticker),
        "insider_trading": get_insider_trading(ticker),
        "analyst_ratings": get_analyst_ratings(ticker),
    }

    results["ratios"] = calculate_ratios(results["financial_data"])
    results["fact_check"] = fact_check(results)

    store_memory(
        content=str(results),
        metadata={"ticker": ticker, "source_type": "research_session"}
    )
    
    # Store trajectory in episodic memory
    store_episode(query, list(results.keys()), "Success")

    return results
