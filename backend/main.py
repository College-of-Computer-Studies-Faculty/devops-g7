"""Enrollment API.

A small FastAPI application over two tables. Read it top to bottom — it is meant to be
understood in one sitting, not to demonstrate application architecture.

Run it:

    uvicorn main:app --reload --port 8000

Then open http://localhost:8000/docs for the interactive API documentation that FastAPI
generates for you.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from db import get_connection

app = FastAPI(title="Enrollment API")

# The frontend runs on a different port during development, so the browser treats it as a
# different origin and blocks the request unless we say otherwise.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class NewStudent(BaseModel):
    student_no: str = Field(min_length=1)
    full_name: str = Field(min_length=1)
    year_level: int = Field(ge=1, le=5)
    program_id: int


@app.get("/api/health")
def health():
    """Is the API up, and can it reach the database?

    You will use this on Day 2 to check a deployment actually worked.
    """
    try:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1 AS ok")
            cur.fetchone()
        return {"status": "ok", "database": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"database unreachable: {exc}")


@app.get("/api/programs")
def list_programs():
    """Every degree programme."""
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, code, name FROM programs ORDER BY code")
        return cur.fetchall()


@app.get("/api/students")
def list_students():
    """Every student, with the programme they belong to."""
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            SELECT s.id, s.student_no, s.full_name, s.year_level,
                   p.code AS program_code, p.name AS program_name
            FROM students s
            JOIN programs p ON p.id = s.program_id
            ORDER BY s.student_no
            """
        )
        return cur.fetchall()


@app.post("/api/students", status_code=201)
def add_student(student: NewStudent):
    """Add a student.

    There is a write path on purpose: it is what makes the database worth having. When you
    containerize this, a student you add must still be there after the container restarts —
    that is the lesson about volumes.
    """
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("SELECT id FROM programs WHERE id = %s", (student.program_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=400, detail="no such program_id")

        cur.execute("SELECT id FROM students WHERE student_no = %s", (student.student_no,))
        if cur.fetchone() is not None:
            raise HTTPException(status_code=409, detail="student_no already exists")

        cur.execute(
            """
            INSERT INTO students (student_no, full_name, year_level, program_id)
            VALUES (%s, %s, %s, %s)
            RETURNING id, student_no, full_name, year_level, program_id
            """,
            (student.student_no, student.full_name, student.year_level, student.program_id),
        )
        created = cur.fetchone()
        conn.commit()
        return created
