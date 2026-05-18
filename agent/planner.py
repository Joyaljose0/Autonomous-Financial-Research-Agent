import os
from openai import OpenAI
from dotenv import load_dotenv
from tenacity import retry, wait_exponential, stop_after_attempt
from memory.episodic_memory import get_recent_episodes

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

@retry(wait=wait_exponential(multiplier=1, min=2, max=10), stop=stop_after_attempt(5))
def create_research_plan(query: str) -> str:
    recent_episodes = get_recent_episodes(limit=3)
    episodes_context = f"Recent past strategies (learn from these):\n{recent_episodes}\n" if recent_episodes else ""

    prompt = f"""
{episodes_context}

Create a step-by-step research plan for this financial research query:

Query: {query}

The plan must include:
1. Memory search
2. Company profile retrieval
3. SEC filing search
4. Financial data retrieval
5. News search
6. Sentiment analysis
7. Peer comparison
8. Ratio calculations
9. Fact verification
10. Earnings transcripts
11. Insider trading analysis
12. Analyst ratings
13. Report generation
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a financial research planning agent."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
