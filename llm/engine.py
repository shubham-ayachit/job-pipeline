"""
llm/engine.py

Current, real implementation of the pipeline's internal LLM call interface
(see llm/openapi.yaml). Every pipeline stage calls run_llm_call() — never a
provider SDK directly — so swapping providers or models is a config.yaml
edit, not a code change.

Deterministic-orchestration guarantee: this function always returns content
that has passed schema validation against schemas/<call_name>.schema.json,
or raises. It never decides *which* call to make — the caller (a pipeline
stage) already decided that.
"""
import json
from pathlib import Path

import jsonschema

from config.load import config
from llm.providers import anthropic as anthropic_provider
from llm.providers import openai as openai_provider

SCHEMAS_DIR = Path(__file__).parent.parent / "schemas"

_PROVIDERS = {
    "anthropic": anthropic_provider,
    "openai": openai_provider,
}


def _load_schema(call_name: str) -> dict:
    path = SCHEMAS_DIR / f"{call_name}.schema.json"
    with open(path) as f:
        return json.load(f)


def run_llm_call(call_name: str, inputs: dict) -> dict:
    """
    Run one schema-validated LLM call.

    Args:
        call_name: one of "jd_parser", "scorer", "resume_tailor", "message_drafter"
        inputs: call-specific payload (see schemas/ for the expected shape)

    Returns:
        {"content": <schema-validated dict>, "model": str, "provider": str, "usage": dict}
    """
    call_config = config["llm"]["calls"][call_name]
    provider_name = call_config["provider"]
    model = call_config["model"]
    schema = _load_schema(call_name)

    try:
        result = _PROVIDERS[provider_name].complete(
            call_name=call_name, inputs=inputs, model=model, response_schema=schema
        )
    except Exception:  # noqa: BLE001 — deliberately broad: any provider failure triggers fallback
        fallback_name = config["llm"].get("fallback_provider")
        if not fallback_name or fallback_name == provider_name:
            raise
        # TODO: log the primary error before falling back, once logging is set up
        fallback_model = call_config.get("fallback_model", model)
        result = _PROVIDERS[fallback_name].complete(
            call_name=call_name, inputs=inputs, model=fallback_model, response_schema=schema
        )
        provider_name, model = fallback_name, fallback_model

    jsonschema.validate(instance=result["content"], schema=schema)

    return {
        "content": result["content"],
        "model": model,
        "provider": provider_name,
        "usage": result.get("usage", {}),
    }
