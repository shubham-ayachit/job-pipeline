# Job Search Automation Pipeline

Base scaffold generated from the design doc (`job-search-automation-pipeline.md`,
included alongside this folder). Deterministic orchestration: regular code
drives a fixed state machine; the LLM is only ever called as a function
inside a step the code already decided to run — see `orchestrator.py` and
`llm/engine.py`.

## Status

This is a base structure, not a finished pipeline. Most stage modules raise
`NotImplementedError` with a `TODO` docstring describing what goes there.
The parts that are fully wired up already: config loading, the pluggable
secrets resolver, the LLM call layer (schema validation + provider
adapters + fallback), manual capture, and Telegram notifications. See the
design doc's "Next steps" and "Build phases" for the intended build order.

## Setup

```bash
make install-dev          # creates .venv, installs the package + dev tools
cp .env.example .env      # fill in real values, OR switch secrets_backend
                           # in config/config.yaml to keychain or 1password
                           # and skip .env entirely
```

Then edit `config/config.yaml`:
- `vault.path` — path to your Obsidian vault
- `notify.telegram_chat_id` — get this from @userinfobot on Telegram after
  creating your bot with @BotFather
- review the other defaults (score threshold, rate limits, ghost windows)

Install the LaTeX toolchain matching `resume.compiler` (`tectonic` by
default) if you're running outside Docker, and fill in `resume/master.tex`
with your real resume content.

## Running

```bash
make run              # one orchestrator run (what cron/launchd should call)
make capture           # quick-capture a job you found by hand (stdin or paste)
make test               # run the test suite
make lint                # ruff check
```

Wire `make run` (or `python orchestrator.py` directly) into cron or
launchd for the daily run — see the design doc's "Engineering defaults"
section for the suggested schedule.

## Docker

```bash
make docker-build
make docker-run       # mounts config/ and .env from the host at runtime
```

Neither `config.yaml` nor `.env` is baked into the image — both are
mounted so secrets and per-machine settings never end up in a built image
or a registry.

## Project layout

See the design doc for the full architecture, data models, and the
reasoning behind every decision here. Quick map:

| Folder         | Stage(s) |
|----------------|----------|
| `ingest/`      | 1 — capture (email, ATS boards, manual paste-in) |
| `parse/`       | 2 — structured JD extraction |
| `match/`       | 3 — score / triage |
| `resume/`      | 4 — tailor + compile + ATS check |
| `outreach/`    | 6, 7 — contact discovery + message drafting |
| `tracking/`    | 5, 8 — vault read/write, follow-up scheduling |
| `notify/`      | Telegram digest + reply polling |
| `llm/`         | provider-agnostic LLM call interface + adapters |
| `credentials/` | pluggable secrets resolver (`.env` / Keychain / 1Password) |
| `config/`      | the one place every tunable value lives |

## Git

This folder is its own git repo (separate from your Obsidian vault) with
an initial commit already made. No remote is configured — this sandbox
has no network access, so push it yourself once you've downloaded it:

```bash
git remote add origin <your-repo-url>
git push -u origin main
```
