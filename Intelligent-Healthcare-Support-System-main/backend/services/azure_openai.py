import os
import openai
from backend.config import AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_KEY, AZURE_OPENAI_DEPLOYMENT


def ask_openai(prompt: str, max_tokens: int = 200) -> str:
    if AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_KEY:
        openai.api_base = AZURE_OPENAI_ENDPOINT
        openai.api_type = "azure"
        openai.api_version = "2024-06-01-preview"
        openai.api_key = AZURE_OPENAI_KEY
        try:
            response = openai.ChatCompletion.create(
                engine=AZURE_OPENAI_DEPLOYMENT,
                messages=[
                    {"role": "system", "content": "You are a helpful healthcare assistant."},
                    {"role": "user", "content": prompt},
                ],
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content.strip()
        except Exception as exc:
            return f"Azure OpenAI error: {exc}"

    # Fallback when Azure credentials are not configured.
    return (
        "[Azure OpenAI not configured] "
        "Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_KEY to enable generative answers."
    )
