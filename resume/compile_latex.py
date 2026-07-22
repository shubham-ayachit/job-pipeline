"""
resume/compile_latex.py

Applies a resume_tailor diff to a copy of the master .tex and compiles to
PDF via tectonic or latexmk (config['resume']['compiler']). Hands off to
ats_check.py to verify keyword coverage before the file reaches the
approval queue.
"""
import subprocess
from pathlib import Path

from config.load import config

COMPILER = config["resume"]["compiler"]

def apply_diff(master_tex: str, bullet_edits: list) -> str:
    """
    Apply bullet_edits to master_tex, returning the new .tex source. Fails
    loudly if an `original` string isn't found verbatim rather than
    silently skipping an edit — a resume that silently didn't get tailored
    is worse than a run that stops and says so.
    """
    tex = master_tex
    for edit in bullet_edits:
        if edit["original"] not in tex:
            raise ValueError(f"Bullet not found verbatim, refusing partial apply: {edit['original']!r}")
        tex = tex.replace(edit["original"], edit["revised"])
    return tex


def compile_pdf(tex_source: str, output_path: Path) -> Path:
    """Write tex_source to output_path.tex and compile with the configured engine."""
    compiler = COMPILER
    tex_path = output_path.with_suffix(".tex")
    tex_path.write_text(tex_source)

    if compiler == "tectonic":
        subprocess.run(["tectonic", str(tex_path)], check=True)
    elif compiler == "latexmk":
        subprocess.run(["latexmk", "-pdf", str(tex_path)], check=True)
    else:
        raise ValueError(f"Unknown compiler: {compiler}")

    return tex_path.with_suffix(".pdf")
