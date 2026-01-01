#!/usr/bin/env python3
"""Research Paper Summarization Tool - Author: Pranay M"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.markdown import Markdown
from modules import *

console = Console()

def main():
    console.print(Panel("📄 RESEARCH PAPER SUMMARIZATION TOOL 📄\nAI-Powered Literature Review Assistant", style="bold green"))
    
    mods = [("Parse Paper", PaperParser()), ("Summarize Abstract", AbstractSummarizer()),
            ("Extract Findings", KeyFindingsExtractor()), ("Analyze Methods", MethodologyAnalyzer()),
            ("Analyze Citations", CitationAnalyzer()), ("Compare Papers", ComparisonGenerator()),
            ("Build Lit Review", LiteratureReviewBuilder()), ("Generate Critique", CritiqueGenerator()),
            ("Future Research", FutureResearchIdentifier()), ("Export", ExportManager())]
    
    while True:
        table = Table(title="Summarization Tools")
        for i,(n,_) in enumerate(mods,1): table.add_row(str(i), n)
        table.add_row("0", "Exit")
        console.print(table)
        
        c = Prompt.ask("Select", choices=[str(i) for i in range(len(mods)+1)])
        if c == "0": break
        
        idx = int(c) - 1
        text = Prompt.ask("Paste paper text/abstract")
        
        m = mods[idx][1]
        if hasattr(m, 'parse_structure'): result = m.parse_structure(text)
        elif hasattr(m, 'summarize_abstract'): result = m.summarize_abstract(text)
        elif hasattr(m, 'extract_findings'): result = m.extract_findings(text)
        elif hasattr(m, 'analyze_methodology'): result = m.analyze_methodology(text)
        elif hasattr(m, 'analyze_citations'): result = m.analyze_citations(text)
        elif hasattr(m, 'synthesize_findings'): result = m.synthesize_findings(text)
        elif hasattr(m, 'build_review'): result = m.build_review(text, Prompt.ask("Topic"))
        elif hasattr(m, 'generate_critique'): result = m.generate_critique(text)
        elif hasattr(m, 'identify_future_directions'): result = m.identify_future_directions(text)
        else: result = m.export_markdown(text, "Paper")
        
        console.print(Panel(Markdown(str(result)), title=mods[idx][0], border_style="green"))

if __name__ == "__main__": main()
