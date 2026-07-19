"""
credentials/resolve.py

Single entry point for every credential the pipeline needs. Never read
os.environ directly for a secret anywhere else in the codebase — call
get_secret() and let the configured backend handle it.

Backend is driven by config/config.yaml's `secrets_backend` (env | keychain
| 1password), matching the "everything config-based" requirement for the
rest of the pipeline. A SECRETS_BACKEND environment variable, if set,
overrides the config value — useful for one-off testing without editing
config.yaml.

Named `credentials/`, not `secrets/`, on purpose: a top-level `secrets`
package would shadow Python's stdlib `secrets` module for the whole
project, which several dependencies rely on internally.
"""
import os


def get_secret(name: str) -> str:
    backend = _get_backend()
    resolvers = {
        "env": _from_dotenv,
        "keychain": _from_keychain,
        "1password": _from_1password,
    }
    if backend not in resolvers:
        raise ValueError(f"Unknown secrets_backend: {backend!r} (expected env | keychain | 1password)")
    return resolvers[backend](name)


def _get_backend() -> str:
    override = os.getenv("SECRETS_BACKEND")
    if override:
        return override
    from config.load import config

    return config.get("secrets_backend", "env")


def _from_dotenv(name: str) -> str:
    val = os.environ.get(name)  # loaded from .env via python-dotenv at process startup
    if not val:
        raise KeyError(f"Missing secret: {name} — check .env")
    return val


def _from_keychain(name: str) -> str:
    import keyring

    val = keyring.get_password("job-pipeline", name)
    if not val:
        raise KeyError(f"Missing secret: {name} — not found in Keychain (service='job-pipeline')")
    return val


def _from_1password(name: str) -> str:
    import subprocess

    result = subprocess.run(["op", "read", name], capture_output=True, text=True, check=True)
    return result.stdout.strip()
