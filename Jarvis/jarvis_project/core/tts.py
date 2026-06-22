import os
from typing import Optional
import requests


def speak(text: str, voice: Optional[str] = None, output_file: Optional[str] = None) -> str:
    """Synthesize `text` into an audio file using ElevenLabs API if `ELEVENLABS_API_KEY` is set.

    Returns the path to the saved audio file. If no API key found, raises NotImplementedError.
    """
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise NotImplementedError("TTS requires ELEVENLABS_API_KEY or an alternative TTS implementation")

    # Use a voice id if provided, otherwise the caller must supply a voice id in `voice`.
    if not voice:
        raise ValueError("Please provide a `voice` id for ElevenLabs TTS")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}"
    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json",
    }
    payload = {
        "text": text,
        "voice_settings": {"stability": 0.6, "similarity_boost": 0.75},
    }
    resp = requests.post(url, json=payload, headers=headers)
    if resp.status_code not in (200, 201):
        raise RuntimeError(f"ElevenLabs TTS failed: {resp.status_code} {resp.text}")

    out = output_file or "tts_output.mp3"
    with open(out, "wb") as f:
        f.write(resp.content)
    return out

