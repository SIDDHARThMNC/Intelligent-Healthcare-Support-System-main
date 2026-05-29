# Intelligent Healthcare Support System

This repository contains a complete proof-of-concept multi-agent AI platform for symptom triage and medical support. It combines:

- FastAPI backend with REST APIs
- Machine learning model training and prediction
- Retrieval-Augmented Generation (RAG) over healthcare knowledge documents
- Multi-agent orchestration and Azure OpenAI integration
- Azure deployment metadata and environment configuration

## Key Features

- `/api/ml/train` trains the diagnosis model from health sample data
- `/api/ml/predict` predicts likely diagnosis from symptom inputs
- `/api/documents/search` searches local healthcare documents
- `/api/agents/consult` runs a triage agent with medical advice
- `/api/ingest/patient` stores patient encounter records in SQLite

## Setup

1. Create a Python environment with Python 3.10+.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
4. Train the model first:
   ```bash
   curl -X POST http://localhost:8000/api/ml/train
   ```

## Azure Configuration

Set the following environment variables for Azure OpenAI support:

- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_KEY`
- `AZURE_OPENAI_DEPLOYMENT`

See `azure/keyvault_config.py` and `azure/foundry_deployment.yaml` for deployment guidance.
