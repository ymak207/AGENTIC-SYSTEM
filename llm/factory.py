"""Environment-driven LLM provider factory."""

from __future__ import annotations

import os

from dotenv import load_dotenv

from llm.ollama_llm import OllamaLLM


def get_llm():
    """Return the configured provider.

    LLM_PROVIDER=ollama (default) or LLM_PROVIDER=gemini.
    """
    load_dotenv()
    provider = os.getenv("LLM_PROVIDER", "ollama").strip().lower()

    if provider == "ollama":
        return OllamaLLM(
            model=os.getenv("OLLAMA_MODEL", "mistral")
        )

    if provider == "gemini":
        from llm.gemini_llm import GeminiLLM

        return GeminiLLM(
            model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
            api_key=os.getenv("GEMINI_API_KEY"),
        )

    raise ValueError(
        f"Unsupported LLM_PROVIDER '{provider}'. "
        "Supported providers: ollama, gemini."
    )
