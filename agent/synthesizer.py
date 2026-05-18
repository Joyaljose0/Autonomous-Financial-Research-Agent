import os
from openai import OpenAI
from dotenv import load_dotenv
from agent.prompts import SYSTEM_PROMPT
from tenacity import retry, wait_exponential, stop_after_attempt

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

@retry(wait=wait_exponential(multiplier=1, min=2, max=10), stop=stop_after_attempt(5))
def synthesize_report(query: str, plan: str, results: dict) -> str:
    prompt = f"""
User Query:
{query}

Research Plan:
{plan}

Collected Evidence:
{results}

Generate a professional financial research report.

Important:
- **MULTI-SOURCE SYNTHESIS:** If there is conflicting data (e.g., SEC vs yfinance vs news), resolve it by prioritizing primary sources (like SEC filings) over secondary sources. Explicitly note the discrepancy and state which source was trusted.
- Do not fabricate missing data.
- Mention unavailable data clearly.
- Use evidence from collected results.
- Include source reliability notes.
- Do not give direct buy/sell recommendation.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
