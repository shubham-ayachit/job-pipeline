"""
ingest/manual_capture.py

Stage 1 (capture), manual path — the Phase 1 MVP source. Writes one raw
capture note to the vault's 00-Inbox/ for the parse stage to pick up. No LLM
call here — capture is pure I/O.
"""
import time
from datetime import date
from pathlib import Path

from config.load import config


def capture(raw_text: str, source_url: str | None = None) -> Path:
    """Write one raw capture note to 00-Inbox/. Returns the path written."""
    vault_path = Path(config["vault"]["path"])
    inbox = vault_path / "00-Inbox"
    inbox.mkdir(parents=True, exist_ok=True)

    today = date.today().isoformat()
    # TODO: slugify a real filename once title/company are known post-parse;
    # timestamp-based for now to avoid collisions.
    filename = f"{today}-{int(time.time())}.md"

    note = f"""---
captured: {today}
source: manual
source_url: {source_url or ""}
status: Captured
---

{raw_text}
"""
    path = inbox / filename
    path.write_text(note)
    return path


if __name__ == "__main__":
    import sys

    text = sys.stdin.read() if not sys.stdin.isatty() else input("Paste job description: ")
    url = sys.argv[1] if len(sys.argv) > 1 else None
    written = capture(text, url)
    print(f"Captured to {written}")
