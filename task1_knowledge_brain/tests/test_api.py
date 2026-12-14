import sys
from pathlib import Path

from fastapi.testclient import TestClient

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_DIR = PROJECT_ROOT / "task1_knowledge_brain" / "app"

sys.path.insert(0, str(APP_DIR))

import main

client = TestClient(main.app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Knowledge Brain is running!"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_ask_returns_answer(monkeypatch):

    def fake_generate_answer(question):
        return {
            "answer": "Go to General Settings to change your logo.",
            "sources": [
                {
                    "title": "Logo Settings",
                    "url": "https://example.com/logo"
                }
            ]
        }

    monkeypatch.setattr(main, "generate_answer", fake_generate_answer)

    response = client.post(
        "/ask",
        json={"question": "How can I change my logo?"}
    )

    assert response.status_code == 200
    assert "answer" in response.json()
    assert len(response.json()["sources"]) == 1


def test_ask_requires_question():
    response = client.post("/ask", json={})
    assert response.status_code == 422


def test_ask_handles_generation_error(monkeypatch):
    def fake_generate_answer(question):
        raise Exception("API error")

    monkeypatch.setattr(main, "generate_answer", fake_generate_answer)

    response = client.post("/ask", json={"question": "Test question"})

    assert response.status_code == 500


def test_image_rejects_unsupported_file():
    response = client.post(
        "/ask-with-image",
        data={"question": "Describe this image"},
        files={"image": ("test.txt", b"hello", "text/plain")}
    )

    assert response.status_code == 400


def test_image_rejects_empty_file():
    response = client.post(
        "/ask-with-image",
        data={"question": "Describe this image"},
        files={"image": ("empty.png", b"", "image/png")}
    )

    assert response.status_code == 400


def test_image_rejects_large_file():
    response = client.post(
        "/ask-with-image",
        data={"question": "Describe this image"},
        files={"image": ("large.png", b"x" * (5 * 1024 * 1024 + 1), "image/png")}
    )

    assert response.status_code == 400


def test_image_returns_answer(monkeypatch):
    def fake_generate_answer(question, image_data, content_type):
        return {"answer": "Image description", "sources": []}

    monkeypatch.setattr(main, "generate_answer", fake_generate_answer)

    response = client.post(
        "/ask-with-image",
        data={"question": "Describe this image"},
        files={"image": ("test.png", b"image data", "image/png")}
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Image description"


def test_image_handles_generation_error(monkeypatch):
    def fake_generate_answer(question, image_data, content_type):
        raise Exception("Image API error")

    monkeypatch.setattr(main, "generate_answer", fake_generate_answer)

    response = client.post(
        "/ask-with-image",
        data={"question": "Describe this image"},
        files={"image": ("test.png", b"image data", "image/png")}
    )

    assert response.status_code == 500