#!/bin/bash
export AZURE_OPENAI_ENDPOINT="${AZURE_OPENAI_ENDPOINT}"
export AZURE_OPENAI_KEY="${AZURE_OPENAI_KEY}"
export AZURE_OPENAI_DEPLOYMENT="${AZURE_OPENAI_DEPLOYMENT:-gpt-35-turbo}"

uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
