# Azure AI Foundry configuration placeholders for deployment

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CONFIG = {
    "resource_group": "healthcare-ai-rg",
    "location": "eastus",
    "web_app_name": "healthcare-support-app",
    "app_service_plan": "healthcare-plan",
    "key_vault": "healthcare-keyvault",
    "openai_deployment": "gpt-35-turbo",
}


def describe():
    return {
        "purpose": "Defines Azure resource names and Foundry deployment settings for the intelligent healthcare support system.",
        "config": CONFIG,
    }
