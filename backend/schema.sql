-- Enrollment — database schema and starting data.
--
-- Two tables. A program is a degree programme (BSCS, BSIT); a student belongs to one.
-- Run this once against an empty database:
--
--     psql "$DATABASE_URL" -f schema.sql
--
-- ⚠ THIS FILE DELETES YOUR DATA. It drops both tables before recreating them, so every
-- student you have added is lost and the list returns to the five below.
--
-- That is deliberate — it gives you a clean reset — but do not reach for it to "fix"
-- something mid-lab. Later on you will check that a student you added is still there
-- after a container restarts; re-running this file is the one thing that makes it look
-- like the data did not survive, when in fact you erased it yourself.

DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS programs;

CREATE TABLE programs (
    id    SERIAL PRIMARY KEY,
    code  TEXT NOT NULL UNIQUE,
    name  TEXT NOT NULL
);

CREATE TABLE students (
    id          SERIAL PRIMARY KEY,
    student_no  TEXT NOT NULL UNIQUE,
    full_name   TEXT NOT NULL,
    year_level  INTEGER NOT NULL CHECK (year_level BETWEEN 1 AND 5),
    program_id  INTEGER NOT NULL REFERENCES programs(id)
);

INSERT INTO programs (code, name) VALUES
    ('BSCS', 'BS Computer Science'),
    ('BSIT', 'BS Information Technology'),
    ('BSEMC', 'BS Entertainment and Multimedia Computing');

INSERT INTO students (student_no, full_name, year_level, program_id) VALUES
    ('2023-0001', 'Ana Reyes',        3, 1),
    ('2023-0002', 'Miguel Santos',    2, 1),
    ('2022-0114', 'Joy Dela Cruz',    4, 2),
    ('2024-0087', 'Paolo Villanueva', 1, 2),
    ('2023-0056', 'Grace Lim',        3, 3);
