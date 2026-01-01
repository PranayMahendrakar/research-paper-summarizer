"""Citation Analyzer - Analyze paper citations and references"""
from .base import LlamaClient

class CitationAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You analyze academic citations and literature relationships."

    def analyze_citations(self, references: str) -> str:
        return self.client.generate(f"Analyze these references:\n\n{references}\n\nIdentify: Key cited works, Research lineage, Gaps in citations", self.system_prompt)

    def identify_seminal_works(self, paper_text: str) -> str:
        return self.client.generate(f"Identify seminal works referenced in:\n\n{paper_text}", self.system_prompt)
