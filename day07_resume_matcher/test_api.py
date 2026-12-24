from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


# Test 1: Valid job ID
def test_valid_job():

    response = client.post(
        "/match",
        json={"job_id": "J01"}
    )

    assert response.status_code == 200
    assert response.json()["job_role"] == "Data Analyst"


# Test 2: Exactly three unique resumes
def test_top_three():

    response = client.post(
        "/match",
        json={"job_id": "J02"}
    )

    matches = response.json()["top_matches"]

    assert len(matches) == 3

    assert len({
        item["resume_id"] for item in matches
    }) == 3


# Test 3: Validate scores and ranking order
def test_similarity_scores():

    response = client.post(
        "/match",
        json={"job_id": "J03"}
    )

    matches = response.json()["top_matches"]

    scores = [item["score"] for item in matches]

    assert all(0 <= score <= 1 for score in scores)

    assert scores == sorted(scores, reverse=True)


# Test 4: Validate matched keywords
def test_matched_keywords():

    response = client.post(
        "/match",
        json={"job_id": "J04"}
    )

    matches = response.json()["top_matches"]

    for item in matches:

        assert isinstance(item["matched_keywords"], list)
        assert len(item["matched_keywords"]) > 0


# Test 5: Unknown job ID
def test_invalid_job():

    response = client.post(
        "/match",
        json={"job_id": "J99"}
    )

    assert response.status_code == 404


# Test 6: Missing job ID
def test_missing_job():

    response = client.post(
        "/match",
        json={}
    )

    assert response.status_code == 422


# Test 7: Empty job ID
def test_empty_job():

    response = client.post(
        "/match",
        json={"job_id": "   "}
    )

    assert response.status_code == 422