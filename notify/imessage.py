"""
notify/imessage.py

Send iMessage notifications via macOS AppleScript/osascript.
Requires: running on macOS with Messages.app signed in and
Full Disk Access (or Automation) granted to Terminal / Python.
No external Python dependencies needed.
"""
import subprocess

from config.load import config
from credentials.resolve import get_secret

# The recipient phone number or Apple ID email configured in config.yaml
RECIPIENT = get_secret(config["notify"]["imessage_recipient_secret"])


def send_digest(text: str) -> None:
    """Send a plain-text digest via iMessage using osascript.
    Raises subprocess.CalledProcessError if osascript fails.
    """
    # Escape double-quotes so AppleScript string is safe
    safe_text = text.replace('"', '\\"')
    script = (
        f'tell application "Messages"\n'
        f'  set targetService to 1st service whose service type = iMessage\n'
        f'  set targetBuddy to buddy "{RECIPIENT}" of targetService\n'
        f'  send "{safe_text}" to targetBuddy\n'
        f'end tell'
    )
    subprocess.run(
        ["osascript", "-e", script],
        check=True,
        capture_output=True,
        text=True,
    )