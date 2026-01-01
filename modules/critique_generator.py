"""Critique Generator - Generate critical analysis"""
from .base import LlamaClient

class CritiqueGenerator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You provide constructive academic critique."

    def generate_critique(self, paper_text: str) -> str:
        return self.client.generate(f"Provide a critical analysis of:\n\n{paper_text}\n\nAddress: Strengths, Weaknesses, Gaps, Suggestions", self.system_prompt)

    def identify_limitations(self, paper_text: str) -> str:
        return self.client.generate(f"Identify limitations in this paper:\n\n{paper_text}", self.system_prompt)
