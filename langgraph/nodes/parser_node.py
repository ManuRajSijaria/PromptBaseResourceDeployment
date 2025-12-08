from typing import Dict, Any
from .base_llm_node import BaseLLMNode

PARSER_SYSTEM_PROMPT = """You are an AWS cloud solution architect.
Given a user prompt, extract:

1. intent: short description of what they want.
2. requirements: list of functional requirements.
3. constraints: region, cost_tier, env (dev/test/prod), SLO/SLA, languages.
4. high_level_resources: list of AWS services that might be involved.
5. risk_level: low/medium/high.

Return STRICTLY in JSON with keys:
[intent, requirements, constraints, high_level_resources, risk_level].
"""

class ParserNode(BaseLLMNode):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        raw_prompt: str = inputs["raw_prompt"]

        prompt = f"""{PARSER_SYSTEM_PROMPT}

User prompt:
\"\"\"{raw_prompt}\"\"\""""

        response = self.llm.call(prompt)
        # In real implementation, parse JSON safely with try/except.
        # Here, just return raw to keep skeleton simple.
        return {"parsed_prompt_raw": response, "raw_prompt": raw_prompt}
