from typing import Dict, Any
import json

try:
    from openai import OpenAI  # Ollama uyumlu OpenAI client
except Exception:
    OpenAI = None  # yoksa sorun değil

class BaseAgent:
    """
    İzole base agent. Ollama yoksa _query_ollama boş JSON döner (fallback).
    """
    def __init__(self, name: str, instructions: str):
        self.name = name
        self.instructions = instructions
        self.has_ollama = False
        self.client = None
        if OpenAI is not None:
            try:
                self.client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
                self.has_ollama = True
            except Exception:
                self.client = None
                self.has_ollama = False

    async def run(self, messages: list) -> Dict[str, Any]:
        raise NotImplementedError

    def _query_ollama(self, prompt: str) -> str:
        if not self.has_ollama or self.client is None:
            # LLM yoksa boş JSON döndürüp sadece kural tabanlı çalışacağız
            return "{}"
        try:
            resp = self.client.chat.completions.create(
                model="llama3.2",
                messages=[{"role":"system","content":self.instructions},
                          {"role":"user","content":prompt}],
                temperature=0.3,
                max_tokens=1200,
            )
            return resp.choices[0].message.content
        except Exception as e:
            return json.dumps({"error": f"{self.name}: {e}"})

    def _parse_json_safely(self, text: str) -> Dict[str, Any]:
        try:
            s, e = text.find("{"), text.rfind("}")
            if s != -1 and e != -1 and e > s:
                return json.loads(text[s:e+1])
            return {}
        except Exception:
            return {}
