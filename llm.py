import config
from prompts import SYSTEM_PROMPT
from services.gemini_service import GeminiService
from services.ollama_service import OllamaService
from services.rag_service import RAGService

# نبنيها مرة وحدة بس عند تشغيل السيرفر (مش مع كل سؤال)
rag_service = RAGService()

def get_service():
    print("DEBUG - provider value is:", repr(config.LLM_PROVIDER))
    if config.LLM_PROVIDER == "gemini":
        print("DEBUG - using GEMINI")
        return GeminiService()
    elif config.LLM_PROVIDER == "ollama":
        print("DEBUG - using OLLAMA")
        return OllamaService()
    raise ValueError(f"Unknown provider: {config.LLM_PROVIDER}")

def ask_llm(user_message: str) -> str:
    service = get_service()

    # 1. نبحث أول إذا في معلومة موثقة متعلقة بالسؤال
    matched_context = rag_service.search(user_message)

    if matched_context:
        # 2. لو لقينا، نضيف السياق للبرومبت + نطلب من الموديل يذكر المصدر
        enhanced_prompt = SYSTEM_PROMPT + f"""

# Verified Knowledge Base Context
The following information is from a verified, documented knowledge base.
Use it to answer the user's question if relevant:

{matched_context}

If you use this information in your answer, end your response with this exact note:
"📄 Source: Verified knowledge base"
"""
        return service.ask(enhanced_prompt, user_message)
    else:
        # 3. لو ما لقينا، نستخدم البرومبت العادي بدون تعديل
        return service.ask(SYSTEM_PROMPT, user_message)