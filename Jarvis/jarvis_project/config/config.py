import os
from pathlib import Path
from dotenv import load_dotenv


def load_config(env_path: str | None = None) -> dict:
    base = Path(__file__).resolve().parent.parent
    env_file = env_path or base / ".env"
    if Path(env_file).exists():
        load_dotenv(env_file)
    return {
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
        "ELEVENLABS_API_KEY": os.getenv("ELEVENLABS_API_KEY"),
    }
