from fastapi.testclient import TestClient

from main import app, JOBS, WEIGHT

from scoring import combined_score, rank_reports


client = TestClient(app)


# Test 1 - Valid API request

def test_valid_request():

    response = client.post(
        "/match-report",
        json={"job_id": "J03", "top_k": 3}
    )

    assert response.status_code == 200

    assert response.json()["job_id"] == "J03"


# Test 2 - Correct number of results

def test_number_of_results():

    response = client.post(
        "/match-report",
        json={"job_id": "J01", "top_k": 5}
    )

    assert response.status_code == 200

    assert len(response.json()["results"]) == 5


# Test 3 - Unknown job ID

def test_unknown_job():

    response = client.post(
        "/match-report",
        json={"job_id": "J99", "top_k": 3}
    )

    assert response.status_code == 404


# Test 4 - Zero results

def test_zero_results():

    response = client.post(
        "/match-report",
        json={"job_id": "J01", "top_k": 0}
    )

    assert response.status_code == 422


# Test 5 - More than ten results

def test_excessive_results():

    response = client.post(
        "/match-report",
        json={"job_id": "J01", "top_k": 11}
    )

    assert response.status_code == 422


# Test 6 - Correct ranking order

def test_ranking_order():

    response = client.post(
        "/match-report",
        json={"job_id": "J03", "top_k": 10}
    )

    results = response.json()["results"]

    # Retrieve returned scores
    scores = [

        item["combined_score"]

        for item in results

    ]

    # Verify descending order
    assert scores == sorted(scores, reverse=True)

    # Independently calculate expected rankings
    candidates = JOBS["J03"]["candidates"]

    expected = sorted(

        candidates,

        key=lambda item: (

            -(

                WEIGHT * item["hybrid_score"]

                + (1 - WEIGHT) * item["skill_coverage"]

            ),

            item["resume_id"]

        )

    )

    # Verify correct top ten resume IDs
    assert [x["resume_id"] for x in results] == [

        x["resume_id"] for x in expected[:10]

    ]


# Test 7 - Required report fields

def test_report_fields():

    response = client.post(
        "/match-report",
        json={"job_id": "J02", "top_k": 3}
    )

    required_fields = {

        "resume_id",

        "rank",

        "hybrid_score",

        "skill_coverage",

        "combined_score",

        "matched_skills",

        "missing_skills",

        "reason"

    }

    for item in response.json()["results"]:

        assert required_fields.issubset(item)

        assert item["reason"].strip()


# Test 8 - Score range validation

def test_score_range():

    response = client.post(
        "/match-report",
        json={"job_id": "J05", "top_k": 5}
    )

    for item in response.json()["results"]:

        assert 0 <= item["combined_score"] <= 1

        assert 0 <= item["hybrid_score"] <= 1

        assert 0 <= item["skill_coverage"] <= 1


# Test 9 - Mathematical correctness

def test_combined_score_formula():

    score = combined_score(0.80, 0.90, 0.50)

    assert abs(score - 0.85) < 1e-9

    assert combined_score(0.80, 0.90, 1.0) == 0.80

    assert combined_score(0.80, 0.90, 0.0) == 0.90


# Test 10 - Consistent tie handling

def test_tie_breaking():

    candidates = [

        {

            "resume_id": "R02",

            "hybrid_score": 0.5,

            "skill_coverage": 0.5,

            "matched_skills": ["Python"],

            "missing_skills": ["SQL"]

        },

        {

            "resume_id": "R01",

            "hybrid_score": 0.5,

            "skill_coverage": 0.5,

            "matched_skills": ["Python"],

            "missing_skills": ["SQL"]

        }

    ]

    ranked = rank_reports(candidates, 0.5)

    assert ranked[0]["resume_id"] == "R01"

    assert ranked[1]["resume_id"] == "R02"