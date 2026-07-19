import pytest

from credentials.resolve import get_secret


def test_missing_secret_raises(monkeypatch):
    monkeypatch.setenv("SECRETS_BACKEND", "env")
    monkeypatch.delenv("SOME_MISSING_SECRET_FOR_TEST", raising=False)
    with pytest.raises(KeyError):
        get_secret("SOME_MISSING_SECRET_FOR_TEST")


def test_present_secret_resolves(monkeypatch):
    monkeypatch.setenv("SECRETS_BACKEND", "env")
    monkeypatch.setenv("SOME_TEST_SECRET", "value123")
    assert get_secret("SOME_TEST_SECRET") == "value123"


def test_unknown_backend_raises(monkeypatch):
    monkeypatch.setenv("SECRETS_BACKEND", "not_a_real_backend")
    with pytest.raises(ValueError):
        get_secret("ANYTHING")
