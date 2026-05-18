import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
import datetime

class FooterCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self.pages = []
    
    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()
    
    def save(self):
        page_count = len(self.pages)
        for page in self.pages:
            self.__dict__.update(page)
            self.draw_footer(page_count)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)
    
    def draw_footer(self, page_count):
        page = "Page %s of %s" % (self._pageNumber, page_count)
        self.saveState()
        self.setStrokeColor(colors.lightgrey)
        self.setLineWidth(1)
        self.line(inch, inch - 0.2 * inch, letter[0] - inch, inch - 0.2 * inch)
        
        self.setFont('Helvetica', 9)
        self.setFillColor(colors.dimgrey)
        self.drawString(inch, inch - 0.4 * inch, "ARA-1 Autonomous Financial Research Agent")
        self.drawRightString(letter[0] - inch, inch - 0.4 * inch, page)
        self.restoreState()

def create_report(filename):
    doc = SimpleDocTemplate(filename, pagesize=letter,
                            rightMargin=inch, leftMargin=inch,
                            topMargin=inch, bottomMargin=inch)
    Story = []
    
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='CoverTitle', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=28, alignment=1, spaceAfter=20, textColor=colors.HexColor('#0d3b66')))
    styles.add(ParagraphStyle(name='CoverSubtitle', parent=styles['Normal'], fontName='Helvetica', fontSize=16, alignment=1, spaceAfter=200, textColor=colors.HexColor('#4a4e69')))
    styles.add(ParagraphStyle(name='CoverDate', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=12, alignment=1, spaceAfter=10))
    styles.add(ParagraphStyle(name='SectionHeader', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=18, spaceBefore=15, spaceAfter=10, textColor=colors.HexColor('#2a9d8f')))
    styles.add(ParagraphStyle(name='BodyTextCustom', parent=styles['BodyText'], fontName='Helvetica', fontSize=11, leading=16, spaceAfter=10, alignment=4))
    styles.add(ParagraphStyle(name='BulletCustom', parent=styles['Bullet'], fontName='Helvetica', fontSize=11, leading=16, leftIndent=20, spaceAfter=5))
    
    # ------------------ COVER PAGE ------------------
    Story.append(Spacer(1, 2 * inch))
    Story.append(Paragraph("ARA-1 Financial Agent", styles['CoverTitle']))
    Story.append(Paragraph("System Architecture & Project Specification Report", styles['CoverSubtitle']))
    Story.append(Paragraph(f"Generated on {datetime.datetime.now().strftime('%B %d, %Y')}", styles['CoverDate']))
    Story.append(Paragraph("Author: Development Team", styles['CoverDate']))
    Story.append(PageBreak())
    
    # ------------------ EXECUTIVE SUMMARY ------------------
    Story.append(Paragraph("1. Executive Summary", styles['SectionHeader']))
    exec_summary = (
        "The ARA-1 (Autonomous Research Agent 1) is a state-of-the-art AI-driven financial analyst platform. "
        "It is engineered to autonomously research public companies, analyze complex financial data, and produce "
        "comprehensive, verified investment research reports. By utilizing a multi-layer memory system, a "
        "fact-checking engine, and a suite of 11 advanced analytical tools, ARA-1 provides professional-grade "
        "insights without the hallucinations typical of standard LLMs."
    )
    Story.append(Paragraph(exec_summary, styles['BodyTextCustom']))
    
    # ------------------ SYSTEM ARCHITECTURE ------------------
    Story.append(Paragraph("2. System Architecture", styles['SectionHeader']))
    arch_intro = "The ARA-1 architecture operates in a robust three-phase pipeline:"
    Story.append(Paragraph(arch_intro, styles['BodyTextCustom']))
    
    Story.append(Paragraph("<bullet>&bull;</bullet><b>Planning Phase:</b> The agent interprets the user query and synthesizes a step-by-step research blueprint.", styles['BulletCustom']))
    Story.append(Paragraph("<bullet>&bull;</bullet><b>Execution Phase:</b> Actively queries APIs, scrapes data, and invokes the 11 analytical tools. It detects and resolves conflicting data automatically.", styles['BulletCustom']))
    Story.append(Paragraph("<bullet>&bull;</bullet><b>Synthesis Phase:</b> Consolidates evidence, evaluates factuality, and generates a structured, high-quality final report.", styles['BulletCustom']))
    
    Story.append(Spacer(1, 0.2 * inch))
    arch_memory = "<b>Multi-Layer Memory System:</b> To ensure continuity and adaptability, ARA-1 implements a dual memory approach:"
    Story.append(Paragraph(arch_memory, styles['BodyTextCustom']))
    Story.append(Paragraph("<bullet>&bull;</bullet><b>Episodic Memory:</b> Stores historical context of completed actions to prevent redundant API calls and learn from past errors.", styles['BulletCustom']))
    Story.append(Paragraph("<bullet>&bull;</bullet><b>Vector Memory (ChromaDB):</b> Manages semantic storage of large text corpora, enabling efficient retrieval of historical research and context.", styles['BulletCustom']))

    # ------------------ ANALYTICAL TOOLS ------------------
    Story.append(Paragraph("3. Analytical Tool Ecosystem", styles['SectionHeader']))
    Story.append(Paragraph("The system integrates 11 highly specialized tools to gather, compute, and evaluate data:", styles['BodyTextCustom']))
    
    tools_data = [
        ["Tool Module", "Primary Function"],
        ["Financial Data", "Fetches core stock and financial metrics (yfinance)."],
        ["Company Profile", "Retrieves corporate overview and sector context."],
        ["SEC Filings", "Analyzes 10-K and 10-Q documentation."],
        ["Earnings Transcripts", "Extracts insights from quarterly earnings calls."],
        ["Insider Trading", "Tracks corporate insider buy/sell activities."],
        ["Analyst Ratings", "Aggregates Wall Street consensus ratings."],
        ["Peer Comparison", "Evaluates performance against sector competitors."],
        ["News Sentiment", "Scores market sentiment from recent articles."],
        ["Calculation Engine", "Executes complex financial math safely."],
        ["Fact Checker", "Cross-references data points to prevent LLM hallucinations."],
        ["Web Search", "General internet scraping for current events."]
    ]
    
    t = Table(tools_data, colWidths=[2 * inch, 4 * inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0d3b66')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f1f1f1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#d9d9d9')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
    ]))
    Story.append(t)
    Story.append(Spacer(1, 0.3 * inch))

    # ------------------ VALIDATION AND EVALUATION ------------------
    Story.append(Paragraph("4. Validation and Evaluation Suite", styles['SectionHeader']))
    eval_text = (
        "To ensure reliability and accuracy, the project features a rigorous validation suite. "
        "The evaluation module challenges the agent across 8 distinct scenarios, grading performance "
        "on over 20 quality metrics including data accuracy, logic flow, depth of analysis, and factuality. "
        "These automated evaluations ensure the agent operates entirely autonomously while maintaining "
        "human-level reporting standards."
    )
    Story.append(Paragraph(eval_text, styles['BodyTextCustom']))
    
    # ------------------ DEPLOYMENT & USAGE ------------------
    Story.append(Paragraph("5. Deployment & User Interface", styles['SectionHeader']))
    deployment_text = (
        "ARA-1 is equipped with a modern Streamlit web interface. Users interact with the agent simply by "
        "entering a natural language research query. The UI provides real-time visibility into the agent's "
        "thought processes, including plan generation, tool execution logs, and live evidence collection, "
        "before rendering the final markdown report."
    )
    Story.append(Paragraph(deployment_text, styles['BodyTextCustom']))

    doc.build(Story, canvasmaker=FooterCanvas)

if __name__ == "__main__":
    create_report("ARA-1_Professional_Report.pdf")
    print("Professional PDF generated successfully!")
