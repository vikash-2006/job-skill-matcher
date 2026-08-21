# backend/models.py
# SQLAlchemy ORM models — one class per table
# ─────────────────────────────────────────────────────────────

from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Float,
    Enum, ForeignKey, DateTime, UniqueConstraint, JSON,
)
from sqlalchemy.orm import relationship
from backend.database import Base


# ── 1. users ──────────────────────────────────────────────────
class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String(100), nullable=False)
    email         = Column(String(150), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at    = Column(DateTime, default=datetime.utcnow)

    # relationships
    profile       = relationship("UserProfile",   back_populates="user", uselist=False)
    user_skills   = relationship("UserSkill",     back_populates="user")
    gap_results   = relationship("SkillGapResult", back_populates="user")


# ── 2. job_roles ──────────────────────────────────────────────
class JobRole(Base):
    __tablename__ = "job_roles"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String(100), nullable=False)
    category    = Column(String(100))
    description = Column(Text)

    # relationships
    role_skills = relationship("JobRoleSkill", back_populates="job_role")
    gap_results = relationship("SkillGapResult", back_populates="job_role")


# ── 3. skills ─────────────────────────────────────────────────
class Skill(Base):
    __tablename__ = "skills"

    id       = Column(Integer, primary_key=True, index=True)
    name     = Column(String(100), unique=True, nullable=False, index=True)
    category = Column(String(100))
    level    = Column(
        Enum("beginner", "intermediate", "advanced"),
        default="intermediate",
    )

    # relationships
    role_skills   = relationship("JobRoleSkill",         back_populates="skill")
    user_skills   = relationship("UserSkill",            back_populates="skill")
    courses       = relationship("CourseRecommendation", back_populates="skill")


# ── 4. job_role_skills ────────────────────────────────────────
class JobRoleSkill(Base):
    __tablename__ = "job_role_skills"
    __table_args__ = (
        UniqueConstraint("job_role_id", "skill_id", name="uq_role_skill"),
    )

    id          = Column(Integer, primary_key=True, index=True)
    job_role_id = Column(Integer, ForeignKey("job_roles.id", ondelete="CASCADE"), nullable=False)
    skill_id    = Column(Integer, ForeignKey("skills.id",    ondelete="CASCADE"), nullable=False)
    importance  = Column(
        Enum("must_have", "good_to_have", "optional"),
        default="must_have",
    )

    # relationships
    job_role = relationship("JobRole", back_populates="role_skills")
    skill    = relationship("Skill",   back_populates="role_skills")


# ── 5. user_profiles ─────────────────────────────────────────
class UserProfile(Base):
    __tablename__ = "user_profiles"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    resume_text   = Column(Text)
    parsed_skills = Column(JSON)           # list of skill names extracted by NLP
    updated_at    = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # relationships
    user = relationship("User", back_populates="profile")


# ── 6. user_skills ───────────────────────────────────────────
class UserSkill(Base):
    __tablename__ = "user_skills"
    __table_args__ = (
        UniqueConstraint("user_id", "skill_id", name="uq_user_skill"),
    )

    id          = Column(Integer, primary_key=True, index=True)
    user_id     = Column(Integer, ForeignKey("users.id",  ondelete="CASCADE"), nullable=False)
    skill_id    = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), nullable=False)
    proficiency = Column(
        Enum("beginner", "intermediate", "advanced"),
        default="beginner",
    )

    # relationships
    user  = relationship("User",  back_populates="user_skills")
    skill = relationship("Skill", back_populates="user_skills")


# ── 7. skill_gap_results ─────────────────────────────────────
class SkillGapResult(Base):
    __tablename__ = "skill_gap_results"

    id             = Column(Integer, primary_key=True, index=True)
    user_id        = Column(Integer, ForeignKey("users.id",     ondelete="CASCADE"), nullable=False)
    job_role_id    = Column(Integer, ForeignKey("job_roles.id", ondelete="CASCADE"), nullable=False)
    fit_score      = Column(Float,   nullable=False)        # 0.0 – 100.0
    missing_skills = Column(JSON)                           # [{id, name, importance}]
    analyzed_at    = Column(DateTime, default=datetime.utcnow)

    # relationships
    user     = relationship("User",    back_populates="gap_results")
    job_role = relationship("JobRole", back_populates="gap_results")


# ── 8. course_recommendations ────────────────────────────────
class CourseRecommendation(Base):
    __tablename__ = "course_recommendations"

    id       = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), nullable=False)
    title    = Column(String(200), nullable=False)
    platform = Column(String(100))
    url      = Column(String(500))
    level    = Column(
        Enum("beginner", "intermediate", "advanced"),
        default="beginner",
    )

    # relationships
    skill = relationship("Skill", back_populates="courses")
