"""
notify/telegram.py

Thin Telegram Bot API wrapper. No agent framework, no standing process —
called directly by orchestrator.py (send_digest) and, optionally, a
lightweight cron poll (get_replies). See the design doc's "Messaging &
notifications" section for the rationale.
"""
import requests

from config.load import config
from credentials.resolve import get_secret

TOKEN = get_secret("TELEGRAM_BOT_TOKEN")
CHAT_ID = get_secret(config["notify"]["telegram_chat_id_secret"])
BASE = f"https://api.telegram.org/bot{TOKEN}"


def send_digest(text: str) -> None:
    """Send a plain-text digest. No LLM call — text is assembled by the
    caller directly from vault frontmatter."""
    response = requests.post(f"{BASE}/sendMessage", json={"chat_id": CHAT_ID, "text": text})
    response.raise_for_status()


def get_replies(offset: int = 0) -> list:
    """
    Poll for new messages since `offset`. Caller is responsible for
    pattern-matching known commands (e.g. "approve 3") or, optionally,
    routing free text through a single schema-validated LLM call — see the
    design doc for both options.
    """
    response = requests.get(f"{BASE}/getUpdates", params={"offset": offset, "timeout": 0})
    response.raise_for_status()
    return response.json()["result"]
