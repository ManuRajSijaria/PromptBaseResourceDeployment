from typing import Dict, Any
from .base_llm_node import BaseLLMNode

SHARUL_SYSTEM_PROMPT = """You are Sharul, a Terraform specialist.

You receive an IaC bundle in JSON format:
{ "files": [ { "path": "...", "content": "..." }, ... ] }

Your tasks:
1. Improve structure: ensure modules are clean and reusable.
2. Add variables/outputs where appropriate.
3. Ensure naming conventions, tags, and basic best practices (remote state, provider config).
4. Make code terraform fmt friendly.

Return the updated IaC JSON in SAME structure:
{ "files": [ { "path": "...", "content": "..." }, ... ] }
"""

class SharulNode(BaseLLMNode):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        iac_raw = inputs["iac_raw"]

        prompt = f"""{SHARUL_SYSTEM_PROMPT}

IaC bundle:
{iac_raw}
"""
        response = self.llm.call(prompt)
        return {"iac_refined_raw": response}
