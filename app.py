import streamlit as st
from agent.planner import create_research_plan
from agent.executor import execute_plan
from agent.synthesizer import synthesize_report
import os

st.set_page_config(page_title="ARA-1 Financial Research Agent", layout="wide")

st.title("ARA-1 Autonomous Financial Research Agent")
st.write("Enter a financial research query and the agent will plan, research, verify, and generate a report.")

query = st.text_area(
    "Research Query",
    placeholder="Example: Prepare a financial and risk analysis report for Tesla Inc."
)

if st.button("Run Research Agent"):
    if not query.strip():
        st.warning("Please enter a research query.")
    else:
        with st.spinner("Creating research plan..."):
            plan = create_research_plan(query)

        st.subheader("Research Plan")
        st.write(plan)

        with st.spinner("Executing research tools..."):
            results = execute_plan(plan, query)

        st.subheader("Collected Evidence")
        st.json(results)

        with st.spinner("Synthesizing final report..."):
            report = synthesize_report(query, plan, results)

        st.subheader("Final Research Report")
        st.markdown(report)

        os.makedirs("outputs/reports", exist_ok=True)
        with open("outputs/reports/final_report.md", "w", encoding="utf-8") as f:
            f.write(report)

        st.success("Report saved to outputs/reports/final_report.md")
