# ARA-1 Autonomous Financial Research Agent

<div align="center">
  <h3>AI-driven financial analyst platform for verified investment research</h3>
</div>

## 📌 What is ARA-1?
The **ARA-1 (Autonomous Research Agent 1)** is an advanced, AI-powered financial analyst platform. It is engineered to independently research public companies, analyze complex quantitative and qualitative financial data, and produce comprehensive, professional-grade investment reports. 

Unlike standard conversational AI models that are prone to hallucinating facts or presenting outdated financial numbers, ARA-1 integrates a specialized fact-checking engine, real-time data integrations, and a multi-layer memory system to ensure that all generated insights are factual, up-to-date, and verified.

## ⚙️ How It Works

The system operates autonomously using a robust three-phase pipeline:

### 1. Planning Phase
When a user enters a research query (e.g., "Prepare a financial and risk analysis report for Tesla Inc."), ARA-1's planning module interprets the request and formulates a step-by-step research blueprint. It identifies exactly which tools need to be called and in what order to gather the necessary evidence.

### 2. Execution Phase
The agent sequentially executes the plan, interacting with a suite of **11 specialized analytical tools**:
- **Financial Data:** Fetches core stock and financial metrics via yfinance.
- **Company Profile:** Retrieves corporate overview and sector context.
- **SEC Filings:** Analyzes 10-K and 10-Q documentation.
- **Earnings Transcripts:** Extracts insights from quarterly earnings calls.
- **Insider Trading:** Tracks corporate insider buy/sell activities.
- **Analyst Ratings:** Aggregates Wall Street consensus ratings.
- **Peer Comparison:** Evaluates performance against sector competitors.
- **News Sentiment:** Scores market sentiment from recent articles.
- **Calculation Engine:** Executes complex financial math safely.
- **Web Search:** General internet scraping for current events.
- **Fact Checker:** Cross-references data points to prevent LLM hallucinations and resolve conflicting information.

### 3. Synthesis Phase
Once all evidence is collected and verified, the agent consolidates the findings. It evaluates factuality and synthesizes a structured, highly readable Markdown report, which is immediately displayed to the user and saved locally.

### 🧠 Multi-Layer Memory System
To ensure continuity and prevent redundant API calls, the agent utilizes:
- **Episodic Memory:** Stores historical context of completed actions and past errors to improve future executions.
- **Vector Memory (ChromaDB):** Manages semantic storage of large text corpora for efficient retrieval of historical research.

### 🛡️ Validation Suite
To ensure reliability, the project features a rigorous validation suite. The evaluation module challenges the agent across 8 distinct scenarios, grading performance on over 20 quality metrics including data accuracy, logic flow, depth of analysis, and factuality.

## 🚀 Setup & Execution Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Joyaljose0/Autonomous-Financial-Research-Agent.git
   cd Autonomous-Financial-Research-Agent
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_BASE_URL=https://api.openai.com/v1
   MODEL_NAME=gpt-4o-mini
   ```

5. **Run the Application:**
   Start the Streamlit user interface:
   ```bash
   streamlit run app.py
   ```
   *Enter a query in the UI, and the final report will be generated and saved in `outputs/reports/final_report.md`.*

## 📄 Documentation
A high-definition professional PDF report covering the complete architecture and specifications is available in the repository: `ARA-1_Professional_Report.pdf`.
