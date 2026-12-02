from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from llm.gemini_llm import GeminiLLM


def test_gemini_generate_calls_google_sdk_and_returns_text():
    client = Mock()
    client.models.generate_content.return_value = SimpleNamespace(
        text="  Hello from Gemini  "
    )

    llm = GeminiLLM(model="gemini-test", client=client)
    result = llm.generate("Say hello")

    assert result == "Hello from Gemini"
    client.models.generate_content.assert_called_once_with(
        model="gemini-test",
        contents="Say hello",
    )


def test_gemini_rejects_empty_prompt():
    llm = GeminiLLM(client=Mock())
    with pytest.raises(ValueError, match="non-empty"):
        llm.generate("   ")


def test_gemini_rejects_empty_response():
    client = Mock()
    client.models.generate_content.return_value = SimpleNamespace(text=" ")

    llm = GeminiLLM(client=client)
    with pytest.raises(RuntimeError, match="empty"):
        llm.generate("Hello")


def test_gemini_requires_api_key_when_client_not_injected(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GEMINI_API_KEY"):
        GeminiLLM()
