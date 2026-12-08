from app import app


def test_hola_mundo():
  client = app.test_client()
  response = client.get("/")
  assert response.status_code == 200
  assert "Hola Mundo desde DevOps CI/CD" in response.get_data(as_text=True)


def test_health_endpoint():
  client = app.test_client()
  response = client.get("/health")
  assert response.status_code == 200
  assert response.get_json() == {"status": "ok"}