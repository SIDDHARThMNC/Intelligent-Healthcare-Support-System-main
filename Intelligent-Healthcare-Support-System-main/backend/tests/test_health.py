def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_training_route(client):
    response = client.post("/api/ml/train")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "trained"
    assert "metrics" in payload


def test_prediction_route(client):
    client.post("/api/ml/train")
    response = client.post(
        "/api/ml/predict",
        json={"fever": 1.0, "cough": 1.0, "fatigue": 0.0, "chest_pain": 0.0, "age": 35},
    )
    assert response.status_code == 200
    assert "diagnosis" in response.json()
