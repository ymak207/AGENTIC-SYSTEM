import pytest

from llm.ollama_llm import OllamaLLM
from llm.factory import get_llm


def test_factory_defaults_to_ollama(monkeypatch):
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    provider = get_llm()
    assert isinstance(provider, OllamaLLM)


def test_factory_rejects_unknown_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "unknown")
    with pytest.raises(ValueError, match="Unsupported LLM_PROVIDER"):
        get_llm()


def test_factory_selects_gemini(monkeypatch):
    import llm.gemini_llm as gemini_module

    class FakeGemini:
        def __init__(self, model, api_key):
            self.model = model
            self.api_key = api_key

    monkeypatch.setattr(gemini_module, "GeminiLLM", FakeGemini, raising=False)
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-test")
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    provider = get_llm()

    assert isinstance(provider, FakeGemini)
    assert provider.model == "gemini-test"
    assert provider.api_key == "test-key"
