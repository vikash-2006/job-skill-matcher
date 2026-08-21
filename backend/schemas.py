# backend/schemas.py
# Pydantic models for request validation and API responses
# ─────────────────────────────────────────────────────────────

from __future__ import annotations
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, field_validator


# ════════════════════════════════════════════════════════════════
# AUTH
# ════════════════════════════════════════════════════════════════

class UserRegister(BaseModel):
    name:     str
    email:    EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def min_length(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters.")
        return v


class UserLogin(BaseModel):
    email:    EmailStr


class TokenResponse(BaseModel):
    access_token: str
    token_type:   str = "bearer"


class UserOut(BaseModel):
    id:         int
    name:       str
    email:      str
    created_at: datetime

    class Config:
        from_attributes = True


# ════════════════════════════════════════════════════════════════
# RESUME / PROFILE
# ════════════════════════════════════════════════════════════════

class ResumeUpload(BaseModel):
    """Used when sending resume text directly as JSON."""
    resume_text: str


class ProfileOut(BaseModel):
    id:            int
    user_id:       int
    resume_text:   Optional[str]
    parsed_skills: Optional[List[str]]
    updated_at:    Optional[datetime]

    class Config:
        from_attributes = True


# ════════════════════════════════════════════════════════════════
# SKILLS
# ════════════════════════════════════════════════════════════════

class SkillOut(BaseModel):
    id:       int
    name:     str
    category: Optional[str]
    level:    str

    class Config:
        from_attributes = True


class UserSkillAdd(BaseModel):
    skill_id:    int
    proficiency: str = "beginner"


class UserSkillOut(BaseModel):
    skill_id:    int
    skill_name:  str
    proficiency: str

    class Config:
        from_attributes = True


# ════════════════════════════════════════════════════════════════
# JOB ROLES
# ════════════════════════════════════════════════════════════════

class JobRoleOut(BaseModel):
    id:          int
    title:       str
    category:    Optional[str]
    description: Optional[str]

    class Config:
        from_attributes = True


class JobRoleDetail(JobRoleOut):
    required_skills: List[dict]   # [{id, name, importance}]


# ════════════════════════════════════════════════════════════════
# ANALYSIS
# ════════════════════════════════════════════════════════════════

class AnalyzeRequest(BaseModel):
    job_role_id: int


class MissingSkill(BaseModel):
    id:         int
    name:       str
    importance: str
    courses:    List[dict] = []   # [{title, platform, url, level}]


class AnalysisResult(BaseModel):
    user_id:        int
    job_role_id:    int
    job_role_title: str
    fit_score:      float          # 0.0 – 100.0
    matched_skills: List[str]
    missing_skills: List[MissingSkill]
    analyzed_at:    datetime

    class Config:
        from_attributes = True


# ════════════════════════════════════════════════════════════════
# COURSES
# ════════════════════════════════════════════════════════════════

class CourseOut(BaseModel):
    id:       int
    skill_id: int
    title:    str
    platform: Optional[str]
    url:      Optional[str]
    level:    str

    class Config:
        from_attributes = True
