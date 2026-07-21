"""
orchestrator.py

The deterministic driver. Regular code decides what runs; the LLM is only
ever called as a function inside a step this code already chose to run
(see the design doc's "Design principle: deterministic orchestration").
Intended to run once daily via cron / launchd — see README.md.
"""
from datetime import date

from tracking import followup_scheduler
from notify import telegram
from notify import imessage          # ← add this line

# Imported for their side effects / to make the full stage list explicit
# even before each stage's TODOs are filled in.
from ingest import ats_boards, email as email_ingest, manual_capture  # noqa: F401
from parse import jd_parser  # noqa: F401
from match import scorer  # noqa: F401
from resume import ats_check, compile_latex, tailor  # noqa: F401
from outreach import contact_research_helper, draft_messages  # noqa: F401
from tracking import vault_sync  # noqa: F401
from config.load import config


def run_daily() -> None:
    # Stage 1 — capture (no human touch)
    # TODO: email_ingest.poll_job_alerts(), ats_boards.poll_tracked_companies()
    # manual_capture.capture() is invoked ad hoc via its own CLI, not here.

    # Stage 2 — parse (no human touch)
    # TODO: for each new capture note, jd_parser.parse(raw_text)

    # Stage 3 — score/triage (no human touch)
    # TODO: scorer.score(...); if scorer.passes_threshold(...): promote else archive

    # Stage 4 — tailor resume + draft cover letter
    # TODO: tailor.tailor(parsed_jd) -> compile_latex.apply_diff/compile_pdf -> ats_check

    # Stage 5 — assemble application package (writes to approval queue)
    # TODO: vault_sync.write_job_note(...) with status_application: PendingApproval

    # Stage 6 — discover contacts
    # TODO: contact_research_helper.find_contacts(...) with the fallback chain

    # Stage 7 — draft outreach (writes to approval queue)
    # TODO: draft_messages.draft(contact, job)

    # Stage 8 — track status + schedule follow-ups
    followup_scheduler.run()

    # Notify: digest of anything now sitting in the approval queue.
    # TODO: build digest_text from today's 03-ApprovalQueue/<date>.md instead
    # of this placeholder string.
    digest_text = f"Job pipeline run complete for {date.today().isoformat()}. Check your approval queue."
    telegram.send_digest(digest_text)
    # iMessage notification (macOS only — guarded by config flag)
    if config.get("notify", {}).get("imessage_enabled", False):
        try:
            imessage.send_digest(digest_text)
        except Exception as exc:                    # never crash the pipeline
            print(f"[notify] iMessage failed: {exc}")


if __name__ == "__main__":
    run_daily()
