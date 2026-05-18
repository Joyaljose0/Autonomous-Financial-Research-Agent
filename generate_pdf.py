import os
from fpdf import FPDF

class PDFReport(FPDF):
    def header(self):
        # Arial bold 15
        self.set_font('helvetica', 'B', 15)
        # Title
        self.cell(0, 10, 'ARA-1 Autonomous Financial Research Agent', 0, 1, 'C')
        self.set_font('helvetica', 'I', 10)
        self.cell(0, 10, 'Project Overview and Architecture Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        # Arial italic 8
        self.set_font('helvetica', 'I', 8)
        # Page number
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_report():
    pdf = PDFReport()
    pdf.add_page()
    
    # Title
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '1. Introduction', 0, 1)
    pdf.set_font('helvetica', '', 12)
    intro_text = (
        "The ARA-1 (Autonomous Research Agent 1) is an advanced AI-driven financial analyst agent "
        "designed to autonomously research public companies and generate comprehensive, verified investment reports. "
        "It leverages a sophisticated planning and execution architecture, utilizing large language models (LLMs) "
        "to navigate complex financial data landscapes."
    )
    pdf.multi_cell(0, 8, intro_text)
    pdf.ln(5)

    # Architecture
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '2. System Architecture', 0, 1)
    pdf.set_font('helvetica', '', 12)
    arch_text = (
        "The system consists of three primary phases:\n"
        "- Planning: The agent receives a query and formulates a step-by-step research plan.\n"
        "- Execution: Using 11 integrated analytical tools, it gathers quantitative and qualitative data, "
        "resolves conflicting information, and verifies facts.\n"
        "- Synthesis: The agent compiles the collected evidence into a structured, professional-grade markdown report.\n\n"
        "Additionally, the agent utilizes a multi-layer memory system, including episodic memory, to recall past actions "
        "and learn from previous challenges."
    )
    pdf.multi_cell(0, 8, arch_text)
    pdf.ln(5)
    
    # Key Features
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '3. Key Features', 0, 1)
    pdf.set_font('helvetica', '', 12)
    features_text = (
        "1. Multi-Tool Integration: Retrieves SEC filings, earnings transcripts, stock data, and news sentiment.\n"
        "2. Autonomous Validation: Includes an 8-challenge validation suite measuring over 20 performance metrics.\n"
        "3. Fact-Checking Engine: Cross-references data points to prevent hallucinations.\n"
        "4. Streamlit UI: A user-friendly web interface for inputting queries and viewing reports in real-time."
    )
    pdf.multi_cell(0, 8, features_text)
    pdf.ln(5)
    
    # Setup and Execution
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '4. Setup and Execution', 0, 1)
    pdf.set_font('helvetica', '', 12)
    setup_text = (
        "The project is structured as a standard Python application. "
        "Dependencies are managed via pip, and environment variables are configured in a .env file. "
        "Users can run the web interface locally using 'streamlit run app.py'."
    )
    pdf.multi_cell(0, 8, setup_text)
    
    # Save the PDF
    output_path = "ARA-1_Project_Report.pdf"
    pdf.output(output_path)
    print(f"Report saved to {output_path}")

if __name__ == '__main__':
    create_report()
