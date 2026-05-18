# ARA-1 Autonomous Financial Research Agent

Build an AI financial analyst agent that can independently research a public company and produce a verified investment research report.

## Setup Instructions

1. Clone or download the repository.
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables in `.env`:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_BASE_URL=https://api.openai.com/v1
   MODEL_NAME=gpt-4o-mini
   ```

## Run Instructions

1. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. Enter a query in the UI, such as "Prepare a financial and risk analysis report for Tesla Inc."
3. The report will be generated and saved in `outputs/reports/final_report.md`.
