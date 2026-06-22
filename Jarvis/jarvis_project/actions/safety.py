import re

FORBIDDEN_PATTERNS = [r"rm\s+-rf", r"shutdown", r"reboot", r"format", r":>"]


def is_command_safe(cmd: str) -> bool:
    """Basic safety filter for shell commands. Extend for your needs."""
    lower = cmd.lower()
    for p in FORBIDDEN_PATTERNS:
        if re.search(p, lower):
            return False
    return True
