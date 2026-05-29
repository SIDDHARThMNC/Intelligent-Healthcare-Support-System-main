def test_agent_consult_fallback(client):
    response = client.post(
        "/api/agents/consult",
        json={"patient_symptoms": "fever, cough, fatigue, mild chest discomfort"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert "triage" in payload
    assert "medical_advice" in payload
    assert "sources" in payload
