"""
llm/agentic_engine.py

PLACEHOLDER — not implemented.

Reserved extension point: this module should eventually implement the same
run_llm_call(call_name, inputs) -> dict interface as llm/engine.py, but
backed by an agent framework instead of a single deterministic call.
Switching orchestrator.py from the deterministic engine to this one is
meant to be a one-line config change (add `llm.engine: agentic` to
config.yaml) once this is built, not a rewrite of any calling code.

Only reach for this if a genuinely open-ended step justifies it — e.g. an
agent deciding, within one stage, which of several research strategies to
try for a hard-to-find contact. The rest of the pipeline should stay on the
deterministic engine even after this exists.

Candidates as of mid-2026 (see the design doc's "Future scope" section):
  - LangGraph        — graph/state-machine model, closest fit to this
                        pipeline's existing state machine; strong
                        human-in-the-loop support for the approval gates.
  - Claude Agent SDK  — Anthropic's tool-use-first agent loop with
                        subagents; natural fit if the LLM layer stays
                        Claude-centric.
  - CrewAI            — fastest path if the eventual need is a few
                        cooperating roles rather than one open-ended loop.

All three (and most others) have converged on MCP as the tool-integration
layer, so camofox-browser and the rest of this pipeline's tools would plug
in with no rework once one of these is chosen.
"""


def run_llm_call(call_name: str, inputs: dict) -> dict:
    raise NotImplementedError(
        "Agentic engine not yet built. Leave llm.engine unset (or set to "
        "'deterministic') in config.yaml to use llm/engine.py instead. See "
        "this file's module docstring for framework candidates."
    )
