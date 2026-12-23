from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200


def test_spam_message():

    response = client.post(
        "/classify",
        json={
            "message": "Congratulations! You have won a FREE prize. "
                       "Call now to claim your cash reward!"
        }
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "Spam"


def test_ham_message():

    response = client.post(
        "/classify",
        json={
            "message": "See you at the library after class today."
        }
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "Ham"


def test_empty_message():

    response = client.post(
        "/classify",
        json={"message": ""}
    )

    assert response.status_code == 422


def test_missing_message():

    response = client.post(
        "/classify",
        json={}
    )

    assert response.status_code == 422


def test_whitespace_message():

    response = client.post(
        "/classify",
        json={"message": "   "}
    )

    assert response.status_code == 422