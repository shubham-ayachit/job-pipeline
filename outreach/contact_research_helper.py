"""
outreach/contact_research_helper.py

Stage 6 (discover contacts) — primary path via camofox-browser's
@linkedin_search macro, with the manual-checklist and public-sources
fallbacks from the design doc. Rate-limited and gated to PendingApproval
jobs only; caller is responsible for only invoking find_contacts() for
jobs that have cleared triage and tailoring.
"""
import random
import time

from config.load import config
from credentials.resolve import get_secret

CAMOFOX_BASE = config.get("camofox", {}).get("base_url", "http://localhost:9377")


def find_contacts(company: str, role_hint: str) -> list:
    """
    Primary path: search LinkedIn via camofox-browser. Any auth failure,
    CAPTCHA, or repeated snapshot timeout is a hard stop for this run — not
    a retry — since a failure here is itself the detection signal. Caller
    should fall back to research_checklist() on any exception.

    TODO: implement the POST /tabs (macro: "@linkedin_search") + GET
    /tabs/{id}/snapshot + DELETE /tabs/{id} sequence from the design doc,
    respecting daily_lookup_cap and calling _respect_rate_limit() between
    lookups.
    """
    raise NotImplementedError("TODO: camofox-browser integration")


def research_checklist(company: str, role_hint: str) -> dict:
    """Fallback 1 — pre-built search queries / a pre-filled LinkedIn
    people-search URL for manual lookup, dropped into the approval queue."""
    query = f"{company} {role_hint} recruiter"
    return {
        "queries": [query],
        "linkedin_url": f"https://www.linkedin.com/search/results/people/?keywords={query.replace(' ', '%20')}",
    }


def public_sources(company: str) -> list:
    """
    Fallback 2 / always-on enrichment — company team page, GitHub org,
    conference speaker lists, X bio search. Runs for every promoted job; no
    rate-limit gating needed since these carry no ToS risk in the same
    sense as LinkedIn.

    TODO: implement per-source lookups (also candidates for camofox-browser,
    just without the daily cap).
    """
    raise NotImplementedError("TODO: public-source lookups")


def _respect_rate_limit() -> None:
    lo, hi = config["contact_discovery"]["delay_seconds"]
    time.sleep(random.uniform(lo, hi))


def _camofox_headers() -> dict:
    return {"Authorization": f"Bearer {get_secret('CAMOFOX_API_KEY')}"}
