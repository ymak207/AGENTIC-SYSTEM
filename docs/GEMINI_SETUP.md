# Gemini provider setup

NEXUS AI can use either local Ollama or Google Gemini through the same
`generate(prompt)` interface.

## Configure

Copy `.env.example` to `.env` if you do not already have a `.env` file.
Keep any existing environment variables and set:

```dotenv
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_google_ai_studio_key
GEMINI_MODEL=gemini-3.8-flash
```

For local inference, use:

```dotenv
LLM_PROVIDER=ollama
OLLAMA_MODEL=mistral
```

Obtain a key from https://aistudio.google.com/api-keys. Never commit `.env`
or share the API key.

## Install

```bash
python -m pip install -r requirements.txt
```

## Test

```bash
python -m pytest -q tests/test_gemini_provider.py
```

The unit tests use a mocked SDK client and do not call Google's API.
To verify live inference, set `LLM_PROVIDER=gemini`, configure the key, start
Streamlit, and submit a normal chat prompt. This live request may incur API
usage under the account's applicable pricing and quota.

The current adapter uses the Google Gen AI SDK `models.generate_content`
method. Provider selection is applied to Planner, Executor, and Reviewer.
Automatic provider failover is not implemented in this patch.
