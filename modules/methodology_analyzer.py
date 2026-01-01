"""Methodology Analyzer - Analyze research methodology"""
from .base import LlamaClient

class MethodologyAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "You are a research methodology expert."

    def analyze_methodology(self, methods_section: str) -> str:
        return self.client.generate(f"Analyze the methodology:\n\n{methods_section}\n\nDescribe: Study design, Sample size, Data collection, Analysis methods, Limitations", self.system_prompt)

    def assess_rigor(self, methods_section: str) -> str:
        return self.client.generate(f"Assess the methodological rigor of:\n\n{methods_section}\n\nEvaluate: Validity, Reliability, Reproducibility", self.system_prompt)
