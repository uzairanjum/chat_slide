

from llm.base import LLMProvider

class Doubao(LLMProvider):
    def __init__(self):
        pass

    def generate_response(self, query: str, max_tokens: int = 256) -> str:
        return self.format_result(query, "Currently Service unavailable")
    

    def format_result(self, query: str, result: str) -> str:
        return super().format_result(query, result)

    def get_service_name(self) -> str:
        return "Doubao"
