# backend/main.py
# FastAPI application entry point
# ─────────────────────────────────────────────────────────────
# Run: uvicorn backend.main:app --reload --port 8000
# Docs: http://localhost:8000/docs
# ─────────────────────────────────────────────────────────────

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.database import engine
from backend.models import Base
from backend.routers import analysis, auth, resume

# ── Create all tables (if they don't exist yet) ────────────────
# In production use Alembic migrations instead.
Base.metadata.create_all(bind=engine)

# ── App ───────────────────────────────────────────────────────
app = FastAPI(
    title       = "Job Market Skill Matcher",
    description = "API for skill gap analysis, job role matching, and course recommendations.",
    version     = "1.0.0",
)

# ── CORS – allow the frontend (served from same machine) ───────
app.add_middleware(
    CORSMiddleware,
    allow_origins     = ["*"],   # ← restrict to your domain in production
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

# ── Routers ───────────────────────────────────────────────────
app.include_router(auth.router)
app.include_router(resume.router)
app.include_router(analysis.router)

# ── Serve frontend static files ────────────────────────────────
# Uncomment once you have the frontend/ folder ready:
# app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")


# ── Health check ──────────────────────────────────────────────
@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok", "service": "Job Market Skill Matcher"}
