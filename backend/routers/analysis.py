# backend/routers/analysis.py
# Job roles listing, skill gap analysis, results, course recommendations
# ─────────────────────────────────────────────────────────────

from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.ml.matcher import compute_fit_score, get_matched_skills, get_missing_skills
from backend.models import (
    CourseRecommendation,
    JobRole,
    JobRoleSkill,
    Skill,
    SkillGapResult,
    User,
    UserProfile,
    UserSkill,
)
from backend.routers.auth import get_current_user
from backend.schemas import (
    AnalysisResult,
    AnalyzeRequest,
    CourseOut,
    JobRoleDetail,
    JobRoleOut,
    MissingSkill,
)

router = APIRouter(tags=["Analysis"])


# ════════════════════════════════════════════════════════════════
# JOB ROLES
# ════════════════════════════════════════════════════════════════

@router.get("/jobs", response_model=List[JobRoleOut])
def list_jobs(
    category: str | None = None,
    db: Session           = Depends(get_db),
):
    """
    List all job roles.
    Optional ?category= filter (e.g. Data, Backend, ML).
    """
    query = db.query(JobRole)
    if category:
        query = query.filter(JobRole.category.ilike(f"%{category}%"))
    return query.all()


@router.get("/jobs/{job_id}", response_model=JobRoleDetail)
def get_job(job_id: int, db: Session = Depends(get_db)):
    """
    Get a job role with its full required skill list.
    """
    role = db.query(JobRole).filter(JobRole.id == job_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Job role not found.")

    required = [
        {"id": rs.skill_id, "name": rs.skill.name, "importance": rs.importance}
        for rs in role.role_skills
    ]

    return JobRoleDetail(
        id              = role.id,
        title           = role.title,
        category        = role.category,
        description     = role.description,
        required_skills = required,
    )


# ════════════════════════════════════════════════════════════════
# SKILLS (master list)
# ════════════════════════════════════════════════════════════════

@router.get("/skills", response_model=List[dict])
def list_all_skills(
    category: str | None = None,
    db: Session           = Depends(get_db),
):
    """
    Return all skills in the system.
    Optional ?category= filter.
    """
    query = db.query(Skill)
    if category:
        query = query.filter(Skill.category.ilike(f"%{category}%"))
    return [
        {"id": s.id, "name": s.name, "category": s.category, "level": s.level}
        for s in query.all()
    ]


# ════════════════════════════════════════════════════════════════
# ANALYSIS
# ════════════════════════════════════════════════════════════════

@router.post("/analyze", response_model=AnalysisResult)
def analyze(
    body:         AnalyzeRequest = ...,
    current_user: User           = Depends(get_current_user),
    db:           Session        = Depends(get_db),
):
    """
    Core endpoint: compare user skills against a job role.

    Steps:
    1. Load the job role's required skills.
    2. Collect the user's current skills (from user_skills table +
       anything parsed from their resume).
    3. Run weighted fit score computation.
    4. Identify missing skills + attach course recommendations.
    5. Store result in skill_gap_results.
    6. Return full analysis to the frontend.
    """

    # ── 1. Load job role ──────────────────────────────────────
    role = db.query(JobRole).filter(JobRole.id == body.job_role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Job role not found.")

    required_skills = [
        {"id": rs.skill_id, "name": rs.skill.name, "importance": rs.importance}
        for rs in role.role_skills
    ]

    # ── 2. Get user skills ────────────────────────────────────
    user_skill_rows = (
        db.query(UserSkill)
        .filter(UserSkill.user_id == current_user.id)
        .all()
    )
    user_skill_names = [row.skill.name for row in user_skill_rows]

    # Also include NLP-parsed skills from resume (may not be in user_skills yet)
    profile = (
        db.query(UserProfile)
        .filter(UserProfile.user_id == current_user.id)
        .first()
    )
    if profile and profile.parsed_skills:
        parsed = profile.parsed_skills if isinstance(profile.parsed_skills, list) else []
        user_skill_names = list(set(user_skill_names + parsed))

    # ── 3. Compute score ──────────────────────────────────────
    fit_score = compute_fit_score(user_skill_names, required_skills)

    # ── 4. Missing skills + courses ───────────────────────────
    raw_missing   = get_missing_skills(user_skill_names, required_skills)
    matched_names = get_matched_skills(user_skill_names, required_skills)

    missing_out: List[MissingSkill] = []
    for ms in raw_missing:
        # fetch courses for this skill
        courses_db = (
            db.query(CourseRecommendation)
            .filter(CourseRecommendation.skill_id == ms["id"])
            .limit(3)
            .all()
        )
        courses = [
            {
                "title":    c.title,
                "platform": c.platform,
                "url":      c.url,
                "level":    c.level,
            }
            for c in courses_db
        ]
        missing_out.append(
            MissingSkill(
                id         = ms["id"],
                name       = ms["name"],
                importance = ms["importance"],
                courses    = courses,
            )
        )

    # ── 5. Store result ───────────────────────────────────────
    gap_result = SkillGapResult(
        user_id        = current_user.id,
        job_role_id    = role.id,
        fit_score      = fit_score,
        missing_skills = [
            {"id": m.id, "name": m.name, "importance": m.importance}
            for m in missing_out
        ],
        analyzed_at    = datetime.utcnow(),
    )
    db.add(gap_result)
    db.commit()
    db.refresh(gap_result)

    # ── 6. Return ─────────────────────────────────────────────
    return AnalysisResult(
        user_id        = current_user.id,
        job_role_id    = role.id,
        job_role_title = role.title,
        fit_score      = fit_score,
        matched_skills = matched_names,
        missing_skills = missing_out,
        analyzed_at    = gap_result.analyzed_at,
    )


@router.get("/results", response_model=List[dict])
def get_results(
    current_user: User    = Depends(get_current_user),
    db:           Session = Depends(get_db),
):
    """
    Return all past analysis results for the current user.
    Sorted by most recent first.
    """
    rows = (
        db.query(SkillGapResult)
        .filter(SkillGapResult.user_id == current_user.id)
        .order_by(SkillGapResult.analyzed_at.desc())
        .all()
    )
    return [
        {
            "id":             r.id,
            "job_role_id":    r.job_role_id,
            "job_role_title": r.job_role.title,
            "fit_score":      r.fit_score,
            "missing_count":  len(r.missing_skills) if r.missing_skills else 0,
            "analyzed_at":    r.analyzed_at.isoformat(),
        }
        for r in rows
    ]


# ════════════════════════════════════════════════════════════════
# COURSES
# ════════════════════════════════════════════════════════════════

@router.get("/courses/{skill_id}", response_model=List[CourseOut])
def get_courses(skill_id: int, db: Session = Depends(get_db)):
    """Return all course recommendations for a given skill."""
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found.")

    courses = (
        db.query(CourseRecommendation)
        .filter(CourseRecommendation.skill_id == skill_id)
        .all()
    )
    return courses
