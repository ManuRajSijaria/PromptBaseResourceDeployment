"""LLM client placeholder."""

class LLMClient:
    """Basic shim around the configured language model."""

    def __init__(self, model_name: str | None = None):
        self.model_name = model_name or 'gpt-4o'

    def invoke(self, prompt: str) -> str:
        """Stub invocation method for future implementation."""
        raise NotImplementedError('Integrate with actual LLM provider')
