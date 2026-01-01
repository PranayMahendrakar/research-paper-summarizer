"""Future Research Identifier - Identify future research directions"""
from .base import LlamaClient

class FutureResearchIdentifier:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You identify future research opportunities from academic literature."

    def identify_future_directions(self, paper_text: str) -> str:
        return self.client.generate(f"Identify future research directions from:\n\n{paper_text}\n\nSuggest: Open questions, Extensions, New applications", self.system_prompt)

    def find_research_gaps(self, literature_summary: str) -> str:
        return self.client.generate(f"Find research gaps in this literature:\n\n{literature_summary}", self.system_prompt)
