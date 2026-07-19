from config.load import config


def test_config_loads():
    assert "match" in config
    assert "score_threshold" in config["match"]


def test_llm_calls_configured():
    for call_name in ("jd_parser", "scorer", "resume_tailor", "message_drafter"):
        assert call_name in config["llm"]["calls"]
        assert "provider" in config["llm"]["calls"][call_name]
        assert "model" in config["llm"]["calls"][call_name]
