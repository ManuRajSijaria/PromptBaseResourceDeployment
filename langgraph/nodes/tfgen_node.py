from typing import Dict, Any
from .base_llm_node import BaseLLMNode

TFGEN_SYSTEM_PROMPT = """You are a Terraform generator for AWS.

Input:
- parsed_prompt_raw: JSON-like description of intent, constraints, and high-level resources.
- org_context: JSON with org naming conventions, tags, regions, policies.

Task:
Generate Terraform code split into:
1. Root main.tf referencing modules (vpc, s3_artifacts, lambda_deployer, event_ingestion_pipeline if applicable).
2. Variables and outputs.
3. Module-level main.tf files.

Return a JSON object:
{
  "files": [
    {"path": "infra/terraform/main.tf", "content": "..."},
    {"path": "infra/terraform/variables.tf", "content": "..."},
    ...
  ]
}
"""

class TFGenNode(BaseLLMNode):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        parsed_prompt_raw = inputs["parsed_prompt_raw"]
        org_context = inputs.get("org_context_raw", "{}")

        prompt = f"""{TFGEN_SYSTEM_PROMPT}

Parsed Prompt:
{parsed_prompt_raw}

Org Context:
{org_context}
"""

        response = self.llm.call(prompt)
        # Real implementation: parse JSON, validate, run `terraform fmt` etc.
        return {"iac_raw": response}
