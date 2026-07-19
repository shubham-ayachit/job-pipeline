"""
resume/ats_check.py

Re-parses the compiled resume PDF back to text and checks keyword coverage
against the job's keyword list — the ATS check referenced in the design
doc's Pipeline stages section.
"""
from pathlib import Path


def check_keyword_coverage(pdf_path: Path, keywords: list) -> dict:
    """
    Returns {"covered": [...], "missing": [...], "coverage_pct": float}.

    TODO: extract text (e.g. via pypdf or pdfminer.six) and do
    case-insensitive substring/keyword matching against `keywords`.
    """
    raise NotImplementedError("TODO: PDF text extraction + keyword matching")
