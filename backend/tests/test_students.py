"""Tests for the enrollment API.

These are the tests your CI pipeline will run. Read them — they are short on purpose.

Each one does the same three things: set something up, call the API, check what came
back. If you have never written a test before, that is the whole idea.

Run them yourself:

    pytest -v

They use FastAPI's TestClient, which calls the app directly instead of over the
network, so no server needs to be running. A database does.
"""

import pytest
from fastapi.testclient import TestClient

from db import get_connection
from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_test_rows():
    """Remove anything a test created, before and after it runs.

    Tests that leave rows behind make the next run fail for no real reason. Every
    student number used in this file starts with TEST- so they are easy to find.
    """
    def _cleanup():
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute("DELETE FROM students WHERE student_no LIKE 'TEST-%'")
            conn.commit()

    _cleanup()
    yield
    _cleanup()


def test_health_reports_database_connected():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_programs_are_listed():
    response = client.get("/api/programs")

    assert response.status_code == 200
    programs = response.json()
    assert len(programs) >= 1
    assert {"id", "code", "name"} <= set(programs[0])


def test_students_include_their_program():
    """A student is returned together with the programme they belong to."""
    response = client.get("/api/students")

    assert response.status_code == 200
    students = response.json()
    assert len(students) >= 1
    assert "program_code" in students[0]


def test_adding_a_student_then_finding_them():
    new_student = {
        "student_no": "TEST-0001",
        "full_name": "Test Student",
        "year_level": 1,
        "program_id": 1,
    }

    created = client.post("/api/students", json=new_student)
    assert created.status_code == 201
    assert created.json()["student_no"] == "TEST-0001"

    listed = client.get("/api/students").json()
    assert any(s["student_no"] == "TEST-0001" for s in listed)


def test_the_same_student_number_is_rejected():
    student = {
        "student_no": "TEST-0002",
        "full_name": "First",
        "year_level": 1,
        "program_id": 1,
    }
    assert client.post("/api/students", json=student).status_code == 201

    duplicate = client.post("/api/students", json=student)
    assert duplicate.status_code == 409


def test_an_unknown_program_is_rejected():
    response = client.post(
        "/api/students",
        json={
            "student_no": "TEST-0003",
            "full_name": "Nobody",
            "year_level": 1,
            "program_id": 999999,
        },
    )

    assert response.status_code == 400


@pytest.mark.parametrize("year_level", [0, 6, -1])
def test_an_impossible_year_level_is_rejected(year_level):
    """Year level must be 1 to 5. FastAPI rejects this before the database is touched."""
    response = client.post(
        "/api/students",
        json={
            "student_no": f"TEST-year-{year_level}",
            "full_name": "Nobody",
            "year_level": year_level,
            "program_id": 1,
        },
    )

    assert response.status_code == 422
