# Deployment Diagram

The Intelligent Healthcare Support System deploys as a Python FastAPI web service on Azure App Service. The app connects to Azure OpenAI for generative agent responses and uses Azure Key Vault to protect keys.

Architecture:
- User / Client: Web or mobile interface calls REST APIs.
- Azure App Service: Hosts `backend/main.py` and backend APIs.
- Azure OpenAI: Provides LLM inference for the multi-agent system.
- Azure Key Vault: Stores sensitive credentials, including OpenAI endpoint and key.
- SQLite / Database: Local demo database stored as `backend.db` for patient records.

The system includes:
- Symptom triage and agent orchestration
- ML model training and prediction
- Document retrieval via local vector search
- Health and diagnostics endpoints
