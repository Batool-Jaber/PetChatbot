from abc import ABC, abstractmethod

class BaseLLMService(ABC):
    @abstractmethod
    def ask(self, system_prompt: str, user_message: str) -> str:
        pass