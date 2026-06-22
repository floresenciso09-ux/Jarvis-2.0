from cryptography.fernet import Fernet
from pathlib import Path


def generate_key() -> bytes:
    """Generate a new Fernet key."""
    return Fernet.generate_key()


def save_key(path: str, key: bytes) -> None:
    Path(path).write_bytes(key)


def load_key(path: str) -> bytes:
    return Path(path).read_bytes()


def encrypt_file(input_path: str, output_path: str, key: bytes) -> None:
    f = Fernet(key)
    data = Path(input_path).read_bytes()
    token = f.encrypt(data)
    Path(output_path).write_bytes(token)


def decrypt_file(input_path: str, output_path: str, key: bytes) -> None:
    f = Fernet(key)
    token = Path(input_path).read_bytes()
    data = f.decrypt(token)
    Path(output_path).write_bytes(data)
