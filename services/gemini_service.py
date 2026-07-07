from google import genai
from google.genai import types
from .base_service import BaseLLMService

class GeminiService(BaseLLMService):
    def __init__(self):
        self.client = genai.Client()

    def ask(self, system_prompt: str, user_message: str) -> str:
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                max_output_tokens=500,
                temperature=0.3,
                thinking_config=types.ThinkingConfig(thinking_budget=0),
            ),
        )
        return response.text