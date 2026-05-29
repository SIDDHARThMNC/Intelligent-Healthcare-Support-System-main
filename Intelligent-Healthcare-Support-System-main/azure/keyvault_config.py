import os

KEY_CONFIG = {
    "AZURE_OPENAI_ENDPOINT": "https://<your-resource-name>.openai.azure.com/",
    "AZURE_OPENAI_KEY": "<your-key>",
    "AZURE_OPENAI_DEPLOYMENT": "gpt-35-turbo",
}


def load_from_env():
    return {
        key: os.getenv(key, fallback)
        for key, fallback in KEY_CONFIG.items()
    }
