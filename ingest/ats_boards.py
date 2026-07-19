"""
ingest/ats_boards.py

Stage 1 (capture), ATS board path — Phase 2. Pulls open roles from public
Greenhouse/Lever/Ashby job-board APIs for companies tracked in config.yaml,
and writes one raw capture note per new posting.

TODO: implement per-board pulls. These are public, read-only endpoints —
no auth needed for most boards:
  - Greenhouse: boards-api.greenhouse.io/v1/boards/<slug>/jobs
  - Lever:      api.lever.co/v0/postings/<slug>
"""


def poll_tracked_companies() -> list:
    """
    For each tracked company, pull current postings and write any not
    already captured. Returns the list of paths written.
    """
    raise NotImplementedError("TODO: per-board API pull")
