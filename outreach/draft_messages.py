"""
outreach/draft_messages.py

Stage 7 (draft outreach) — once a contact is identified, drafts a
connection note, outreach message, and follow-up template via
llm.engine.run_llm_call("message_drafter", ...). Drops into the approval
queue; nothing in this module ever sends anything.
"""
from llm.engine import run_llm_call


def draft(contact: dict, job: dict) -> dict:
    """
    Returns a dict matching schemas/message_drafter.schema.json:
    connection_note, outreach_message, follow_up_message.
    """
    result = run_llm_call("message_drafter", {"contact": contact, "job": job})
    return result["content"]
