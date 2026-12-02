"""Google Gemini adapter for the NEXUS AI LLM interface.

Uses the official google-genai SDK. The SDK is imported lazily so Ollama-only
installations and unit tests do not need to initialize a Google client.
"""

from __future__ import annotations

import os
from typing import Any


class GeminiLLM:
    """Small synchronous text-generation adapter compatible with OllamaLLM."""

    def __init__(
        self,
        model: str | None = None,
        api_key: str | None = None,
        client: Any | None = None,
    ) -> None:
        self.model = model or os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
        resolved_key = api_key or os.getenv("GEMINI_API_KEY")

        if client is None:
            if not resolved_key:
                raise ValueError(
                    "GEMINI_API_KEY is missing. Add it to your .env file "
                    "or environment before selecting the Gemini provider."
                )
            try:
                from google import genai
            except ImportError as exc:
                raise RuntimeError(
                    "Gemini SDK is not installed. Run: "
                    "python -m pip install -r requirements.txt"
                ) from exc
            client = genai.Client(api_key=resolved_key)

        self.client = client

    def generate(self, prompt: str) -> str:
        """Generate a text response. Provider errors are intentionally surfaced."""
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("prompt must be a non-empty string")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        text = getattr(response, "text", None)
        if not isinstance(text, str) or not text.strip():
            raise RuntimeError("Gemini returned an empty text response")
        return text.strip()
