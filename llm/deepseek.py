from openai import  AsyncOpenAI
from llm.base import LLMProvider
import os
from dotenv import load_dotenv
load_dotenv()



class DeepSeek(LLMProvider):
    def __init__(self):
        deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        if not deepseek_api_key:
            raise ValueError("DEEPSEEK_API_KEY environment variable is not set. Please set it in your environment or .env file.")
        self.client = AsyncOpenAI(
            api_key=deepseek_api_key,
            base_url="https://api.deepseek.com/beta",
        )

    async def generate_response(self, query: str, max_tokens: int = 256) -> str:
        try:
            prompt = "You're a helpful assistant. Instruction: Always return in Markdown format."
            response = await self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                            {"role": "system", "content": prompt}, 
                            {"role": "user", "content": query}],
                max_tokens=max_tokens,
            )
            return self.format_result(query, response.choices[0].message.content)
        except Exception as e:
            print(f"Error generating response: {e}")
            raise e


    def format_result(self, query: str, result: str) -> str:
        return super().format_result(query, result)

    def get_service_name(self) -> str:
        return "DeepSeek"