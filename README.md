# 🐾 PetChatbot

An AI-powered pet care assistant built with **FastAPI**, **Retrieval-Augmented Generation (RAG)**, and a multi-provider LLM architecture.

PetChatbot provides domain-focused answers about pet care by retrieving relevant information from a specialized knowledge base and using Large Language Models to generate grounded responses.

---

# 📌 Project Overview

PetChatbot is a specialized AI assistant designed to answer pet-related questions using a Retrieval-Augmented Generation approach.

Instead of depending only on the general knowledge of an LLM, the system retrieves relevant information from a curated pet knowledge base and provides this context to the model before generating the final response.

The project supports multiple LLM providers through a modular architecture, allowing flexible switching between different AI backends.

---

# ✨ Features

* 🤖 AI-powered pet care assistant
* 🔎 Retrieval-Augmented Generation (RAG) pipeline
* 📚 Knowledge base integration using pet-related documents
* 🔄 Multi-provider LLM support:

  * Google Gemini
  * Ollama local models
* ⚡ FastAPI backend
* 🧩 Service-based modular architecture
* 🔌 Provider-independent LLM integration
* 🔐 Secure environment configuration using `.env`
* 🌍 Support for Arabic and English pet information

---

# 🏗️ System Architecture

The system follows a modular architecture where each component has a specific responsibility:

```
User Question
      |
      v
FastAPI Backend
      |
      v
RAG Service
      |
      +----------------+
      | Knowledge Base |
      +----------------+
              |
              v
      Retrieved Context
              |
              v
      LLM Service Layer
              |
       +------+------+
       |             |
       v             v
   Gemini        Ollama
       |
       v
Generated Response
```

---

# 📂 Project Structure

```
PetChatbot/
│
├── main.py                     # FastAPI application entry point
├── config.py                   # Application configuration
├── llm.py                      # LLM provider management
├── prompts.py                  # Prompt templates
├── schemas.py                  # Request and response schemas
│
├── services/
│   ├── base_service.py         # Base service interface
│   ├── gemini_service.py       # Gemini provider implementation
│   ├── ollama_service.py       # Ollama provider implementation
│   └── rag_service.py          # Retrieval logic
│
├── data/
│   ├── Ashera_Cat_AR.md        # Arabic knowledge document
│   └── Ashera_Cat_EN.md        # English knowledge document
│
├── requirements.txt
└── .gitignore
```

---

# 🛠️ Technologies Used

| Technology         | Purpose                                        |
| ------------------ | ---------------------------------------------- |
| Python             | Backend development                            |
| FastAPI            | API framework                                  |
| RAG                | Knowledge retrieval and grounded generation    |
| Google Gemini API  | Cloud LLM provider                             |
| Ollama             | Local LLM provider                             |
| Gemini Embeddings  | Semantic representation of knowledge documents |
| Pydantic           | Data validation                                |
| Markdown Documents | Knowledge base storage                         |

---

# 🧠 Design Decisions

## Adapter Pattern for LLM Providers

The system separates the core application logic from the implementation details of each LLM provider.

A common service structure allows different providers such as Gemini and Ollama to be used without changing the main application workflow.

Adding a new provider requires implementing a new service instead of modifying the existing logic.

---

## Lightweight RAG Approach

The retrieval system uses Gemini text embeddings and cosine similarity to identify the most relevant information from the knowledge base.

Given the current project scope and knowledge base size, a lightweight retrieval approach was selected instead of introducing additional infrastructure such as a vector database, reducing unnecessary complexity while maintaining accurate and grounded responses.

---

## Safety-Oriented Prompt Design

The prompts are designed to keep the assistant focused on pet-care information and reduce unsafe responses.

The assistant is guided to avoid providing harmful medical recommendations, incorrect medication instructions, or replacing professional veterinary advice.

---

# 📚 RAG in Action

## 1. User Query

> Is the Ashera cat a real recognized breed?

---

## 2. Retrieved Knowledge

The RAG service retrieves the most relevant information from the pet knowledge base:

```
data/Ashera_Cat_EN.md
```

---

## 3. Actual Generated Response

> "No, according to verified knowledge base, the 'Ashera' is not a recognized breed by any official international cat association (not TICA, CFA, FIFe, GCCF). There is no unified standard for its authenticity or breeding program."

This response is grounded in the retrieved knowledge rather than being generated only from the model's general knowledge.

📄 Source: Verified knowledge base (`Ashera_Cat_EN.md`)

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/Batool-Jaber/PetChatbot.git
```

```bash
cd PetChatbot
```

---

## 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

Windows:

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Environment Configuration

Create a file named:

```
.env
```

Add the required environment variables:

```env
GEMINI_API_KEY=your_api_key_here
LLM_PROVIDER=gemini
```

Sensitive information such as API keys is stored using environment variables and excluded from version control through `.gitignore`.

---

## 5. Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

# 🔄 Supported LLM Providers

## Google Gemini

A cloud-based LLM provider used for generating AI responses.

## Ollama

A local LLM runtime that allows running models locally without external API dependency.

The provider can be switched through configuration without modifying the core application logic.

---

# 🚀 Future Improvements

* Add vector database integration for larger knowledge bases
* Improve retrieval ranking and relevance evaluation
* Add conversation memory
* Build React/Next.js frontend
* Add automated evaluation metrics for response quality
* Add monitoring and logging
* Add more pet knowledge sources

---

# 👩‍💻 Author

**Batool Jaber**

Computer Science Student
Backend Developer | AI & LLM Enthusiast
