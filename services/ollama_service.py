import ollama
from .base_service import BaseLLMService

class OllamaService(BaseLLMService):
    def ask(self, system_prompt: str, user_message: str) -> str:
        response = ollama.chat(
            model='llama3.2:1b',
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_message}
            ],
            options={'num_predict': 200},
            keep_alive='30m'
        )
        return response['message']['content']