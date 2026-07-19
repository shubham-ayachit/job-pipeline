"""
resume/tailor.py

Stage 4a — proposes bullet-level edits/keyword insertions against the
master LaTeX resume as a diff, via llm.engine.run_llm_call("resume_tailor",
...). Does not touch the .tex file directly — see compile_latex.py for that.
"""
from pathlib import Path

from config.load import config
from llm.engine import run_llm_call


def tailor(parsed_jd: dict) -> dict:
    """
    Returns a dict matching schemas/resume_tailor.schema.json: bullet_edits
    (list of {section, original, revised}), keyword_insertions.
    """
    master_path = Path(config["resume"]["master_tex_path"])
    master_tex = master_path.read_text()
    result = run_llm_call("resume_tailor", {"master_tex": master_tex, "parsed_jd": parsed_jd})
    return result["content"]
