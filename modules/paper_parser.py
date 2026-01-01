"""Paper Parser - Parse and extract sections from research papers"""
from .base import LlamaClient

class PaperParser:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You are an expert at parsing and understanding academic papers."

    def parse_structure(self, paper_text: str) -> str:
        return self.client.generate(f"Identify and extract the main sections of this paper:\n\n{paper_text[:3000]}\n\nList: Title, Authors, Abstract, Introduction, Methods, Results, Discussion, Conclusion", self.system_prompt)

    def extract_metadata(self, paper_text: str) -> str:
        return self.client.generate(f"Extract metadata from this paper:\n{paper_text[:2000]}\n\nProvide: Title, Authors, Year, Journal/Conference, Keywords, DOI if present", self.system_prompt)
