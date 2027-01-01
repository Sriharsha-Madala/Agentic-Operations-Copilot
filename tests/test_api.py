from fastapi.testclient import TestClient
from app.main import app
from app.agents.router import Route

client = TestClient(app)


def test_health():
    assert client.get('/health').json() == {'status': 'ok'}


def test_chat(monkeypatch):
    monkeypatch.setattr('app.main.classify', lambda query: Route(intent='DOCUMENT'))
    response = client.post('/chat', json={'query': 'How do I restart a service?'})
    assert response.status_code == 200
    assert response.json()['intent'] == 'DOCUMENT'
