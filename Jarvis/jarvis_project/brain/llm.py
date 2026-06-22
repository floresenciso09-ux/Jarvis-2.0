import os
from typing import Optional, List, Dict, Any

try:
    import openai
except Exception:
    openai = None


class LLMConnector:
    """LLM connector with a simple OpenAI ChatCompletion example.

    Usage:
        from brain.llm import LLMConnector
        conn = LLMConnector()
        text = conn.generate("Say hello")
    """

    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o-mini"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        if openai and self.api_key:
            openai.api_key = self.api_key

    def generate(self, prompt: str, system: Optional[str] = None, temperature: float = 0.2) -> str:
        """Generate text from a prompt using OpenAI ChatCompletion.

        Falls back to NotImplementedError if `openai` package or API key is not available.
        """
        if openai is None or not self.api_key:
            raise NotImplementedError("OpenAI integration requires the `openai` package and OPENAI_API_KEY")

        messages: List[Dict[str, Any]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        # Support both old and new `openai` Python SDK shapes
        try:
            # new-style: openai.chat.completions.create
            if hasattr(openai, "chat") and hasattr(openai.chat, "completions"):
                resp = openai.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=512,
                )
                # Try dict-like extraction
                try:
                    return resp["choices"][0]["message"]["content"].strip()
                except Exception:
                    return str(resp)

            # fallback to older ChatCompletion interface
            resp = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=512,
            )
            if isinstance(resp, dict) and "choices" in resp and len(resp["choices"]) > 0:
                return resp["choices"][0]["message"]["content"].strip()
            return str(resp)
        except Exception as e:
            # Surface a clear error so callers can fallback to mocks
            raise RuntimeError(f"LLM request failed: {e}")

