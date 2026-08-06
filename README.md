# The Enrollment app — your team's repo

This is your team's copy of the one app you build on all workshop long — you clone it, build in it,
and commit and deploy from it. The step-by-step instructions live in the **workshop guide** (a
separate repo your facilitator links); this repo is the app itself. It has three parts:

| Part | What it is | Tech | Port |
|---|---|---|---|
| `frontend/` | the web page that lists and adds students | Nuxt 3 (Vue) | 3000 |
| `backend/` | the API the page talks to | FastAPI (Python) | 8000 |
| a database | where students are stored | Postgres 16 | 5432 |

The frontend calls the backend at `/api/...`; the backend reads and writes Postgres. That's the whole
app — a page, an API, and a database.

---

## You don't run this by hand during the workshop

The whole point of the course is to run it with **Docker**, and every lab does that for you — Lab 1
containerizes the frontend, Day 2's Compose lab brings all three parts up together with one command.
**Start with the workshop guide (the labs your facilitator gave you), not here.** You do not need Python, Node, or Postgres installed on
your own machine for the two days — your Dev Container and the containers you build inside it have
them.

This page is only here for the curious: what the app is, and how to run each part directly if you ever
want to poke at it outside a container.

---

## Running it directly (optional, no Docker)

You need Node 20+ (with npm 11+), Python 3.12+, and a running Postgres. Three terminals:

**1. Database** — start Postgres however you like, create the `enrollment` database, and load the
schema:

```bash
# with a local Postgres running and a matching DATABASE_URL:
psql "postgresql://enrollment:enrollment@localhost:5432/enrollment" -f backend/schema.sql
```

**2. Backend** (from `backend/`):

```bash
cp .env.example .env                     # points at the database above
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000    # API on http://localhost:8000
```

Check it: `curl localhost:8000/api/health` should say the database is reachable.

**3. Frontend** (from `frontend/`):

```bash
cp .env.example .env                     # NUXT_PUBLIC_API_BASE=http://localhost:8000
npm install
npm run dev                              # page on http://localhost:3000
```

Open <http://localhost:3000> — you should see the student list, served by the API, backed by
Postgres.

> Both `.env` files are git-ignored; the `.env.example` next to each is the shared template. If the
> page says **"The API is not connected,"** the backend isn't running or `NUXT_PUBLIC_API_BASE` is
> wrong.
