import json
from typing import Dict, Any
import os
import boto3

from .base_llm_node import BaseLLMNode

S3_BUCKET_ENV = "ARTIFACT_BUCKET"
S3_PREFIX_ENV = "ARTIFACT_PREFIX"

SHREKANTH_SYSTEM_PROMPT = """You are Shrekanth, final verifier for AWS IaC.

Input:
- Refined IaC JSON { "files": [ { "path": "...", "content": "..." }, ... ] }
- Parsed prompt

Tasks:
1. Perform a final logical review.
2. Summarize what will be deployed (services, regions, env, risks).
3. Optionally suggest a smoke test.

Return JSON:
{
  "summary": "...",
  "risk_level": "low|medium|high",
  "notes": "...",
  "iac_files": [ { "path": "...", "content": "..." }, ... ]
}
"""

class ShrekanthNode(BaseLLMNode):
    def __init__(self, model: str = "bedrock-claude-3"):
        super().__init__(model=model)
        self.s3 = boto3.client("s3")

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        iac_refined_raw = inputs["iac_refined_raw"]
        parsed_prompt_raw = inputs.get("parsed_prompt_raw", "")

        prompt = f"""{SHREKANTH_SYSTEM_PROMPT}

Refined IaC:
{iac_refined_raw}

Parsed Prompt:
{parsed_prompt_raw}
"""
        response = self.llm.call(prompt)

        # In a real implementation, parse JSON and upload each file to S3
        # Here we treat response as JSON-like string.
        try:
            result = json.loads(response)
        except Exception:
            # fallback: just wrap raw
            result = {"summary": response, "iac_files": []}

        bucket = os.environ.get(S3_BUCKET_ENV)
        prefix = os.environ.get(S3_PREFIX_ENV, "agentic-artifacts")

        if bucket and "iac_files" in result:
            for f in result["iac_files"]:
                key = f"{prefix}/{f['path']}"
                self.s3.put_object(
                    Bucket=bucket,
                    Key=key,
                    Body=f["content"].encode("utf-8")
                )

        deployment_summary = {
            "summary": result.get("summary", ""),
            "risk_level": result.get("risk_level", "unknown"),
            "notes": result.get("notes", ""),
            "artifact_bucket": bucket,
            "artifact_prefix": prefix
        }
        return {"deployment_summary": deployment_summary}
