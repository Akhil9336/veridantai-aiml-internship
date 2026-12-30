from fastapi.testclient import TestClient

from main import app

from extractor import extract_skills


client = TestClient(app)


# Test 1: Valid request

def test_valid_request():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J03", "resume_id": "R03"}
    )

    assert response.status_code == 200

    assert response.json()["job_id"] == "J03"


# Test 2: Correct matched and missing skills

def test_skill_gap_result():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J03", "resume_id": "R03"}
    )

    data = response.json()

    assert data["total_required"] == 9

    assert data["total_matched"] == 8

    assert data["missing_skills"] == ["Docker"]


# Test 3: Coverage calculation

def test_coverage_calculation():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J03", "resume_id": "R03"}
    )

    data = response.json()

    assert data["coverage_percentage"] == 88.89


# Test 4: Unknown job ID

def test_unknown_job():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J99", "resume_id": "R01"}
    )

    assert response.status_code == 404

    assert response.json()["detail"] == "Unknown job ID"


# Test 5: Unknown resume ID

def test_unknown_resume():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J01", "resume_id": "R99"}
    )

    assert response.status_code == 404

    assert response.json()["detail"] == "Unknown resume ID"


# Test 6: No matching skills

def test_no_matching_skills():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J01", "resume_id": "R04"}
    )

    data = response.json()

    assert response.status_code == 200

    assert data["matched_skills"] == []

    assert data["coverage_percentage"] == 0.0

    assert data["missing_skills"] == data["required_skills"]


# Test 7: Missing input field

def test_missing_field():

    response = client.post(
        "/skill-gap",
        json={"job_id": "J01"}
    )

    assert response.status_code == 422


# Test 8: Empty input

def test_empty_input():

    response = client.post(
        "/skill-gap",
        json={"job_id": "   ", "resume_id": "R01"}
    )

    assert response.status_code == 422


# Test 9: Skill aliases

def test_skill_aliases():

    skills = extract_skills(
        "JS, Postgres, sklearn and Golang"
    )

    assert skills == {

        "JavaScript",

        "PostgreSQL",

        "Scikit-learn",

        "Go"

    }


# Test 10: C++ and C# handling

def test_special_programming_languages():

    skills = extract_skills("C++ and C#")

    assert skills == {"C++", "C#"}

    assert "C" not in skills


# Test 11: Short programming language names

def test_short_language_names():

    skills = extract_skills(
        "Programming experience in C, R and Go."
    )

    assert skills == {"C", "R", "Go"}


# Test 12: Avoid false positives

def test_false_positives():

    skills = extract_skills(
        "We go home after working in R&D."
    )

    assert skills == set()