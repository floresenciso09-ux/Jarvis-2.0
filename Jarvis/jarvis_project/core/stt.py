import os
from typing import Optional

try:
    import openai
except Exception:
    openai = None


def transcribe(audio_path: str, model: str = "whisper-1") -> str:
    """Transcribe an audio file to text.

    Uses OpenAI Whisper via `openai` package when `OPENAI_API_KEY` is set.
    Otherwise raises NotImplementedError so the developer can plug in `faster-whisper`.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if openai is None or not api_key:
        raise NotImplementedError("Transcription requires OpenAI key or a local whisper implementation")

    openai.api_key = api_key
    with open(audio_path, "rb") as f:
        resp = openai.Audio.transcribe(model, f)
    # `resp` usually contains a `text` field
    if isinstance(resp, dict) and "text" in resp:
        return resp["text"].strip()
    return str(resp)

