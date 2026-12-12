"""The form remembers your maiden-name answer, not your forty minutes."""

from pathlib import Path
import os

NOTICE = (
    "Your session has expired. The form remembers your middle name, "
    "your mother's maiden name, and nothing you actually typed."
)


def deliver_notice() -> None:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    try:
        folder.chmod(0o755)
    except OSError:
        pass
    page = folder / "entry.txt"
    page.write_text(NOTICE, encoding="utf-8")
    page.chmod(0o644)


if __name__ == "__main__":
    deliver_notice()
