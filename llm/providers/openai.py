"""
llm/providers/openai.py

Adapter: translates the pipeline's internal LLM call interface to OpenAI's
API. Used as the configured fallback_provider in config.yaml, or directly
if a call_name is ever routed to OpenAI there.
"""
import json

from credentials.resolve import get_secret

_SYSTEM_PROMPTS = {
    "jd_parser": "TODO: prompt instructing the model to extract job posting fields.",
    "scorer": "TODO: prompt instructing the model to score fit against the profile.",
    "resume_tailor": "TODO: prompt instructing the model to propose bullet-level edits.",
    "message_drafter": "TODO: prompt instructing the model to draft outreach messages.",
}


def complete(call_name: str, inputs: dict, model: str, response_schema: dict) -> dict:
    """
    Run one call against an OpenAI model, constrained to response_schema via
    structured outputs.

    Returns: {"content": dict, "usage": {"input_tokens": int, "output_tokens": int}}
    """
    import openai

    client = openai.OpenAI(api_key=get_secret("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPTS[call_name]},
            {"role": "user", "content": str(inputs)},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": call_name, "schema": response_schema, "strict": True},
        },
    )

    content = json.loads(response.choices[0].message.content)

    return {
        "content": content,
        "usage": {
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
        },
    }
