"""
llm/providers/anthropic.py

Adapter: translates the pipeline's internal LLM call interface to
Anthropic's Messages API. Called only by llm/engine.py — never directly by
pipeline stages. Response is constrained to response_schema via forced
tool use, so the model can only reply in the expected shape.
"""
from credentials.resolve import get_secret

# TODO: replace with real prompt templates per call_name, e.g. loaded from
# a prompts/ directory. Keeping prompts out of code makes them easy to
# iterate on without touching this adapter.
_SYSTEM_PROMPTS = {
    "jd_parser": "TODO: prompt instructing the model to extract job posting fields.",
    "scorer": "TODO: prompt instructing the model to score fit against the profile.",
    "resume_tailor": "TODO: prompt instructing the model to propose bullet-level edits.",
    "message_drafter": "TODO: prompt instructing the model to draft outreach messages.",
}


def complete(call_name: str, inputs: dict, model: str, response_schema: dict) -> dict:
    """
    Run one call against Claude, constrained to response_schema via tool use.

    Returns: {"content": dict, "usage": {"input_tokens": int, "output_tokens": int}}
    """
    import anthropic

    client = anthropic.Anthropic(api_key=get_secret("ANTHROPIC_API_KEY"))

    response = client.messages.create(
        model=model,
        max_tokens=2048,
        system=_SYSTEM_PROMPTS[call_name],
        messages=[{"role": "user", "content": str(inputs)}],
        tools=[
            {
                "name": "return_result",
                "description": "Return the structured result for this call.",
                "input_schema": response_schema,
            }
        ],
        tool_choice={"type": "tool", "name": "return_result"},
    )

    tool_use_block = next(b for b in response.content if b.type == "tool_use")

    return {
        "content": tool_use_block.input,
        "usage": {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
        },
    }
