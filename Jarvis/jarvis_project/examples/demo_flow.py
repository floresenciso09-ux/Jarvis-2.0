"""Demo flow: STT -> LLM -> TTS

This demo uses mocks if API keys are not present, so it can run locally.
"""
import os
from config.config import load_config


try:
    from brain.llm import LLMConnector
    openai_available = True
except Exception:
    openai_available = False


def mock_transcribe(audio_path: str) -> str:
    return "Dime el clima para hoy en Madrid."


class MockLLM:
    def generate(self, prompt: str, system: str | None = None, temperature: float = 0.2) -> str:
        return "Según el pronóstico, hoy en Madrid hará 23°C y soleado."


def mock_tts(text: str) -> str:
    out = "demo_tts.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    return out


def run_demo():
    cfg = load_config()
    print("Configuración cargada: ", {k: bool(v) for k,v in cfg.items()})

    # STT step (mock)
    transcript = mock_transcribe("audio_sample.wav")
    print("Transcripción:", transcript)

    # LLM step
    if cfg.get("OPENAI_API_KEY"):
        try:
            llm = LLMConnector()
            response = llm.generate(transcript)
        except Exception as e:
            print("Error usando LLM real, usando mock:", e)
            llm = MockLLM()
            response = llm.generate(transcript)
    else:
        llm = MockLLM()
        response = llm.generate(transcript)

    print("LLM -> ", response)

    # TTS step
    if cfg.get("ELEVENLABS_API_KEY"):
        try:
            from core.tts import speak
            # user must provide a voice id via env or modify this demo
            voice = os.getenv("ELEVENLABS_VOICE_ID") or ""  # placeholder
            out_file = speak(response, voice=voice, output_file="demo_tts.mp3")
        except Exception as e:
            print("Error ElevenLabs TTS, using mock:", e)
            out_file = mock_tts(response)
    else:
        out_file = mock_tts(response)

    print("TTS output:", out_file)


if __name__ == "__main__":
    run_demo()
