from fastapi.testclient import TestClient

from app.main import app
from app.scripts.hello_world import MESSAGE, main

client = TestClient(app)


def test_script_prints_and_returns_message(capsys):
    assert main() == MESSAGE
    assert capsys.readouterr().out == MESSAGE + "\n"


def test_hello_world_endpoint():
    response = client.get("/hello-world")
    assert response.status_code == 200
    assert response.json() == {"message": MESSAGE}
