import subprocess
from .safety import is_command_safe


def run_command(cmd: str, dry_run: bool = True) -> int:
    """Execute a shell command after safety checks. Default is dry-run."""
    if not is_command_safe(cmd):
        raise ValueError("Command flagged as unsafe")
    if dry_run:
        print(f"[dry-run] ejecutar: {cmd}")
        return 0
    proc = subprocess.run(cmd, shell=True)
    return proc.returncode
