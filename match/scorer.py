"""
match/scorer.py

Stage 3 (score/triage) — an LLM fit rationale plus a match score. Below
config['match']['score_threshold'] the caller archives with the reason
logged; above, the caller promotes the job to 01-Jobs/.
"""
from config.load import config
from llm.engine import run_llm_call


def score(parsed_jd: dict, profile: dict) -> dict:
    """
    Returns a dict matching schemas/scorer.schema.json: match_score (0-100),
    match_gaps, rationale.

    `profile` — TODO: define the shape of the user's own profile/skills data
    this compares against (likely a YAML file alongside config.yaml).
    """
    result = run_llm_call("scorer", {"parsed_jd": parsed_jd, "profile": profile})
    return result["content"]


def passes_threshold(score_result: dict) -> bool:
    return score_result["match_score"] >= config["match"]["score_threshold"]
