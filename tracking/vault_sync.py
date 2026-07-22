"""
tracking/vault_sync.py

Reads/writes job and contact notes in the Obsidian vault — frontmatter is
the source of truth for status. Every other module that needs to read or
update a note's status goes through here rather than touching vault files
directly, so the frontmatter schema only has to be gotten right in one
place.
"""
from pathlib import Path

from config.load import config
from credentials.resolve import get_secret

VAULT_PATH = Path(get_secret(config["vault"]["path_secret"])).expanduser().resolve()

def _vault_path() -> Path:
    return VAULT_PATH


def write_job_note(job: dict) -> Path:
    """
    Write or update 01-Jobs/<company>-<title>-<id>.md from a job dict
    matching the frontmatter schema in the design doc's Data models
    section (id, company, title, source, status_application,
    status_networking, match_score, match_gaps, resume_version, contacts,
    follow_up_due).

    TODO: slug generation, merge-vs-overwrite semantics for re-runs
    (probably: parse existing frontmatter with python-frontmatter, update
    only the fields this call is responsible for, rewrite).
    """
    raise NotImplementedError("TODO: job note read/write")


def write_contact_note(contact: dict) -> Path:
    """Write or update 02-Contacts/<name>.md. TODO: same approach as above."""
    raise NotImplementedError("TODO: contact note read/write")


def find_by_status(kind: str, status_field: str, status_value: str) -> list:
    """
    kind: 'job' | 'contact'. Scans the relevant vault folder for notes
    whose frontmatter[status_field] == status_value.

    TODO: frontmatter parsing (e.g. via python-frontmatter) over the
    01-Jobs/ or 02-Contacts/ folder.
    """
    raise NotImplementedError("TODO: vault scan")
