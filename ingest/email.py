"""
ingest/email.py

Stage 1 (capture), email path — Phase 2. Polls Gmail via the Gmail API for
messages matching configured job-alert senders/labels and writes one raw
capture note per message, same shape as manual_capture.capture().

TODO: implement the Gmail OAuth flow + API polling. Credentials come from
credentials.resolve.get_secret("GMAIL_CLIENT_ID" / "GMAIL_CLIENT_SECRET" /
"GMAIL_REFRESH_TOKEN") — never hardcoded.
"""


def poll_job_alerts() -> list:
    """
    Fetch new job-alert emails since the last run and write each as a raw
    capture note. Returns the list of paths written.
    """
    raise NotImplementedError("TODO: Gmail API poll, filtered by configured labels/senders")
