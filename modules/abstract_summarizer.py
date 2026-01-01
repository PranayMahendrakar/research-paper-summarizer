"""Abstract Summarizer - Generate concise abstracts"""
from .base import LlamaClient

class AbstractSummarizer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You create concise academic summaries following scholarly conventions."

    def summarize_abstract(self, abstract: str, length: int = 100) -> str:
        return self.client.generate(f"Summarize this abstract in approximately {length} words:\n\n{abstract}", self.system_prompt)

    def generate_lay_summary(self, abstract: str) -> str:
        return self.client.generate(f"Create a lay summary (for non-experts) of this abstract:\n\n{abstract}", self.system_prompt)
