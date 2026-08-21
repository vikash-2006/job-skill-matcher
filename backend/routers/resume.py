# backend/routers/resume.py
# Resume upload (text or PDF), NLP parsing, user skill management
# ─────────────────────────────────────────────────────────────

import io
from typing import List

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.ml.extractor import clean_resume_text, extract_skills
from backend.models import Skill, User, UserProfile, UserSkill
from backend.routers.auth import get_current_user
from backend.schemas import (
    ProfileOut,
    ResumeUpload,
    SkillOut,
    UserSkillAdd,
    UserSkillOut,
)

router = APIRouter(prefix="/resume", tags=["Resume"])


# ── Helper: sync extracted skills → user_skills table ─────────
def _sync_user_skills(user_id: int, skill_names: List[str], db: Session) -> None:
    """
    For every skill name extracted from the resume:
      - Look it up in the skills table (case-insensitive).
      - If found and not already in user_skills, add it.
    """
    for name in skill_names:
        skill = db.query(Skill).filter(Skill.name == name).first()
        if not skill:
            continue

        exists = (
            db.query(UserSkill)
            .filter(UserSkill.user_id == user_id, UserSkill.skill_id == skill.id)
            .first()
        )
        if not exists:
            db.add(UserSkill(user_id=user_id, skill_id=skill.id, proficiency="beginner"))

    db.commit()


# ── Routes ────────────────────────────────────────────────────

@router.post("/upload-text", response_model=ProfileOut)
def upload_text(
    body:         ResumeUpload = ...,
    current_user: User         = Depends(get_current_user),
    db:           Session      = Depends(get_db),
):
    """
    Accept raw resume text, run NLP extraction, save to user_profiles.
    Also auto-populates user_skills from extracted skills.
    """
    cleaned = clean_resume_text(body.resume_text)
    skills  = extract_skills(cleaned)

    # upsert profile
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if profile:
        profile.resume_text   = cleaned
        profile.parsed_skills = skills
    else:
        profile = UserProfile(
            user_id       = current_user.id,
            resume_text   = cleaned,
            parsed_skills = skills,
        )
        db.add(profile)

    db.commit()
    db.refresh(profile)

    # sync extracted skills into user_skills
    _sync_user_skills(current_user.id, skills, db)

    return profile


@router.post("/upload-file", response_model=ProfileOut)
async def upload_file(
    file:         UploadFile = File(...),
    current_user: User       = Depends(get_current_user),
    db:           Session    = Depends(get_db),
):
    """
    Accept a .txt or .pdf file.
    For PDF files install: pip install pdfminer.six
    """
    content_bytes = await file.read()

    if file.content_type == "application/pdf" or file.filename.endswith(".pdf"):
        try:
            from pdfminer.high_level import extract_text as pdf_extract
            text = pdf_extract(io.BytesIO(content_bytes))
        except ImportError:
            raise HTTPException(
                status_code=500,
                detail="PDF support requires pdfminer.six. Run: pip install pdfminer.six",
            )
    else:
        text = content_bytes.decode("utf-8", errors="ignore")

    cleaned = clean_resume_text(text)
    skills  = extract_skills(cleaned)

    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if profile:
        profile.resume_text   = cleaned
        profile.parsed_skills = skills
    else:
        profile = UserProfile(
            user_id       = current_user.id,
            resume_text   = cleaned,
            parsed_skills = skills,
        )
        db.add(profile)

    db.commit()
    db.refresh(profile)
    _sync_user_skills(current_user.id, skills, db)
    return profile


@router.get("/profile", response_model=ProfileOut)
def get_profile(
    current_user: User    = Depends(get_current_user),
    db:           Session = Depends(get_db),
):
    """Return the current user's parsed profile."""
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="No resume uploaded yet.")
    return profile


# ── User Skill CRUD ───────────────────────────────────────────

@router.get("/skills", response_model=List[UserSkillOut])
def list_user_skills(
    current_user: User    = Depends(get_current_user),
    db:           Session = Depends(get_db),
):
    """List all skills the current user has."""
    rows = (
        db.query(UserSkill)
        .filter(UserSkill.user_id == current_user.id)
        .all()
    )
    return [
        UserSkillOut(
            skill_id    = r.skill_id,
            skill_name  = r.skill.name,
            proficiency = r.proficiency,
        )
        for r in rows
    ]


@router.post("/skills", response_model=UserSkillOut, status_code=201)
def add_user_skill(
    body:         UserSkillAdd = ...,
    current_user: User         = Depends(get_current_user),
    db:           Session      = Depends(get_db),
):
    """Manually add a skill for the current user."""
    skill = db.query(Skill).filter(Skill.id == body.skill_id).first()
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found.")

    exists = (
        db.query(UserSkill)
        .filter(UserSkill.user_id == current_user.id, UserSkill.skill_id == body.skill_id)
        .first()
    )
    if exists:
        exists.proficiency = body.proficiency
        db.commit()
        db.refresh(exists)
        row = exists
    else:
        row = UserSkill(
            user_id     = current_user.id,
            skill_id    = body.skill_id,
            proficiency = body.proficiency,
        )
        db.add(row)
        db.commit()
        db.refresh(row)

    return UserSkillOut(
        skill_id    = row.skill_id,
        skill_name  = skill.name,
        proficiency = row.proficiency,
    )


@router.delete("/skills/{skill_id}", status_code=204)
def remove_user_skill(
    skill_id:     int,
    current_user: User    = Depends(get_current_user),
    db:           Session = Depends(get_db),
):
    """Remove a skill from the current user's profile."""
    row = (
        db.query(UserSkill)
        .filter(UserSkill.user_id == current_user.id, UserSkill.skill_id == skill_id)
        .first()
    )
    if not row:
        raise HTTPException(status_code=404, detail="Skill not found in your profile.")
    db.delete(row)
    db.commit()
