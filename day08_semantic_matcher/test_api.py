import pytest

from fastapi.testclient import TestClient

from main import app

from matcher import load_model


# Start the application once for the test module

@pytest.fixture(scope="module")
def client():

    with TestClient(app) as test_client:

        yield test_client


# Test 1: TF-IDF method

def test_tfidf_method(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J01",
            "method": "tfidf"
        }
    )

    assert response.status_code == 200

    assert response.json()["method"] == "tfidf"


# Test 2: Embedding method

def test_embedding_method(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J02",
            "method": "embedding"
        }
    )

    assert response.status_code == 200

    assert response.json()["method"] == "embedding"


# Test 3: Hybrid method

def test_hybrid_method(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J03",
            "method": "hybrid",
            "alpha": 0.5
        }
    )

    assert response.status_code == 200

    assert response.json()["alpha"] == 0.5


# Test 4: Validate top three results

def test_top_three(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J04",
            "method": "embedding"
        }
    )

    matches = response.json()["top_matches"]

    assert len(matches) == 3

    assert len({
        item["resume_id"]
        for item in matches
    }) == 3

    scores = [item["score"] for item in matches]

    assert scores == sorted(scores, reverse=True)

    for item in matches:

        assert isinstance(item["matched_keywords"], list)


# Test 5: Invalid method

def test_invalid_method(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J01",
            "method": "invalid"
        }
    )

    assert response.status_code == 422


# Test 6: Invalid job ID

def test_invalid_job(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J99",
            "method": "tfidf"
        }
    )

    assert response.status_code == 404


# Test 7: Invalid hybrid weight

def test_invalid_alpha(client):

    response = client.post(
        "/match",
        json={
            "job_id": "J03",
            "method": "hybrid",
            "alpha": 1.5
        }
    )

    assert response.status_code == 422


# Test 8: Verify model reuse

def test_model_loaded_once(client):

    for method in ["embedding", "hybrid"]:

        response = client.post(
            "/match",
            json={
                "job_id": "J05",
                "method": method
            }
        )

        assert response.status_code == 200

    assert load_model.cache_info().misses == 1