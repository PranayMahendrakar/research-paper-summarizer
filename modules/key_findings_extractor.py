"""Key Findings Extractor - Extract main findings from papers"""
from .base import LlamaClient

class KeyFindingsExtractor:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You identify and summarize key research findings."

    def extract_findings(self, paper_text: str) -> str:
        return self.client.generate(f"Extract the key findings from this paper:\n\n{paper_text}\n\nList: Main findings, Statistical significance, Novel contributions", self.system_prompt)

    def identify_contributions(self, paper_text: str) -> str:
        return self.client.generate(f"What are the main contributions of this paper?\n\n{paper_text}", self.system_prompt)
