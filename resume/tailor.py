"""
resume/tailor.py

Stage 4a — proposes bullet-level edits/keyword insertions against the
master LaTeX resume as a diff, via llm.engine.run_llm_call("resume_tailor",
...). Does not touch the .tex file directly — see compile_latex.py for that.
"""
from pathlib import Path

from config.load import config
from credentials.resolve import get_secret
from llm.engine import run_llm_call

MASTER_TEX_PATH = Path(get_secret(config["resume"]["master_tex_path_secret"])).expanduser().resolve()

def tailor(parsed_jd: dict) -> dict:
    """
    Returns a dict matching schemas/resume_tailor.schema.json: bullet_edits
    (list of {section, original, revised}), keyword_insertions.
    """
    # master_path = Path(MASTER_TEX_PATH)
    master_tex = MASTER_TEX_PATH.read_text()
    result = run_llm_call("resume_tailor", {"master_tex": master_tex, "parsed_jd": parsed_jd})
    return result["content"]
