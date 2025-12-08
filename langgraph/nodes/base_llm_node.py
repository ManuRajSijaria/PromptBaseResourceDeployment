from abc import ABC, abstractmethod
from typing import Dict, Any
from langgraph.llm_client import LLMClient

class BaseLLMNode(ABC):
    """
    Base class for LangGraph nodes that interact with LLMs.
    """

    def __init__(self, model: str = "bedrock-claude-3"):
        self.llm = LLMClient(model=model)

    @abstractmethod
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        ...
