"""
config/load.py

Loads config/config.yaml once at import time and exposes it as `config`.
Every module that needs a tunable value imports this instead of reading
YAML itself or hardcoding the value:

    from config.load import config
    threshold = config["match"]["score_threshold"]
"""
from pathlib import Path

import yaml

_CONFIG_PATH = Path(__file__).parent / "config.yaml"

with open(_CONFIG_PATH) as _f:
    config: dict = yaml.safe_load(_f)
