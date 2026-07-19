"""
parse/jd_parser.py

Stage 2 (parse) — extracts a structured record from a raw capture note via
llm.engine.run_llm_call("jd_parser", ...). Output validated against
schemas/jd_parser.schema.json.
"""
from llm.engine import run_llm_call


def parse(raw_text: str) -> dict:
    """
    Returns a dict matching schemas/jd_parser.schema.json: title, company,
    location, seniority, comp_range, must_haves, nice_to_haves, keywords.
    """
    result = run_llm_call("jd_parser", {"raw_text": raw_text})
    return result["content"]
