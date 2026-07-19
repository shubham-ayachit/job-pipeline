"""
tracking/followup_scheduler.py

Stage 8 (track status + schedule follow-ups) — daily pass over the vault:
auto-sets Ghosted per config['followups'] thresholds, and adds a drafted
follow-up "nudge" to the approval queue for anything past its window but
not yet ghosted.
"""


def run() -> None:
    """
    TODO:
      1. tracking.vault_sync.find_by_status('job', 'status_application', 'Applied')
         -> check follow_up_due against config['followups']['application_ghost_days']
      2. same for the networking track using outreach_ghost_days
      3. anything past due but not yet ghosted -> outreach.draft_messages.draft(...)
         a follow-up and write it into today's 03-ApprovalQueue/<date>.md
      4. anything past the ghost threshold -> vault_sync writes status: Ghosted
    """
    raise NotImplementedError("TODO: follow-up scan + nudge generation")
