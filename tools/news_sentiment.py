from textblob import TextBlob

def analyze_news_sentiment(query: str) -> dict:
    sample_text = f"Recent financial news and risk discussion for {query}"
    sentiment = TextBlob(sample_text).sentiment.polarity

    if sentiment > 0.1:
        label = "Positive"
    elif sentiment < -0.1:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "query": query,
        "sentiment_score": sentiment,
        "overall_sentiment": label
    }
