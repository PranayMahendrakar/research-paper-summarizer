"""Literature Review Builder - Build literature review sections"""
from .base import LlamaClient

class LiteratureReviewBuilder:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You write comprehensive literature review sections."

    def build_review(self, paper_summaries: str, topic: str) -> str:
        return self.client.generate(f"Write a literature review paragraph on '{topic}' using:\n\n{paper_summaries}\n\nFollow academic writing conventions.", self.system_prompt)

    def identify_themes(self, paper_summaries: str) -> str:
        return self.client.generate(f"Identify major themes across these papers:\n\n{paper_summaries}", self.system_prompt)
