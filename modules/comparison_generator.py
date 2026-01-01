"""Comparison Generator - Compare multiple papers"""
from .base import LlamaClient

class ComparisonGenerator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You compare and contrast academic research papers."

    def compare_papers(self, paper1_summary: str, paper2_summary: str) -> str:
        return self.client.generate(f"Compare these papers:\n\nPaper 1: {paper1_summary}\n\nPaper 2: {paper2_summary}\n\nCompare: Methods, Findings, Contributions, Limitations", self.system_prompt)

    def synthesize_findings(self, paper_summaries: str) -> str:
        return self.client.generate(f"Synthesize findings from these papers:\n\n{paper_summaries}\n\nIdentify: Common themes, Contradictions, Research gaps", self.system_prompt)
