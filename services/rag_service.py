import os
import numpy as np
from google import genai
from google.genai import types

DATA_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
SIMILARITY_THRESHOLD = 0.7

class RAGService:
    def __init__(self):
        self.client = genai.Client()
        self.chunks = []       # كل قطعة نص (قسم من الملفات)
        self.embeddings = []   # embedding مقابل لكل قطعة
        self._load_and_embed_documents()

    def _split_into_chunks(self, text: str) -> list[str]:
        """يقسم النص لأقسام بناءً على العناوين ## """
        sections = text.split("\n## ")
        chunks = []
        for i, section in enumerate(sections):
            section = section.strip()
            if section:
                # نعيد إضافة ## لكل قسم ما عدا الأول (العنوان الرئيسي #)
                if i > 0:
                    section = "## " + section
                chunks.append(section)
        return chunks

    def _load_and_embed_documents(self):
        """يقرأ كل ملفات .md من مجلد data/ ويحسب embeddings لها مرة وحدة"""
        if not os.path.exists(DATA_FOLDER):
            print(f"WARNING: data folder not found at {DATA_FOLDER}")
            return

        all_chunks = []
        for filename in os.listdir(DATA_FOLDER):
            if filename.endswith(".md"):
                filepath = os.path.join(DATA_FOLDER, filename)
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                file_chunks = self._split_into_chunks(content)
                all_chunks.extend(file_chunks)

        if not all_chunks:
            print("WARNING: no chunks found in data folder")
            return

        print(f"RAG: loaded {len(all_chunks)} chunks, computing embeddings...")

        result = self.client.models.embed_content(
            model="gemini-embedding-001",
            contents=all_chunks,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT")
        )

        self.chunks = all_chunks
        self.embeddings = [np.array(e.values) for e in result.embeddings]
        print(f"RAG: embeddings ready for {len(self.chunks)} chunks")

    def _cosine_similarity(self, vec1, vec2):
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

    def search(self, user_query: str):
        """يبحث عن أقرب قطعة نصية للسؤال، ويرجعها لو التشابه كافي"""
        if not self.embeddings:
            return None

        query_embedding_result = self.client.models.embed_content(
            model="gemini-embedding-001",
            contents=user_query,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY")
        )
        query_vector = np.array(query_embedding_result.embeddings[0].values)

        best_score = -1
        best_chunk = None
        for chunk, chunk_vector in zip(self.chunks, self.embeddings):
            score = self._cosine_similarity(query_vector, chunk_vector)
            if score > best_score:
                best_score = score
                best_chunk = chunk

        print(f"RAG: best match score = {best_score:.3f}")

        if best_score >= SIMILARITY_THRESHOLD:
            return best_chunk
        return None