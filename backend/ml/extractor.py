# backend/ml/extractor.py
# NLP pipeline: extract skills from raw resume text
# Uses keyword matching (no spaCy model download required).
# ─────────────────────────────────────────────────────────────

import re
from typing import List


# ── Master skill keyword list ──────────────────────────────────
# Keys are canonical skill names (must match skills.name in DB).
# Values are regex alternatives / aliases for that skill.
SKILL_PATTERNS: dict[str, list[str]] = {
    "Python":           [r"python"],
    "SQL":              [r"\bsql\b", r"mysql", r"postgresql", r"sqlite"],
    "Java":             [r"\bjava\b"],
    "JavaScript":       [r"javascript", r"\bjs\b", r"node\.?js"],
    "R":                [r"\br\b", r"r-lang", r"rlang"],
    "Pandas":           [r"pandas"],
    "NumPy":            [r"numpy"],
    "Matplotlib":       [r"matplotlib"],
    "Seaborn":          [r"seaborn"],
    "scikit-learn":     [r"scikit[\-\s]?learn", r"sklearn"],
    "TensorFlow":       [r"tensorflow", r"tf\b"],
    "PyTorch":          [r"pytorch", r"torch"],
    "XGBoost":          [r"xgboost", r"xgb"],
    "NLP / spaCy":      [r"nlp", r"spacy", r"natural language processing", r"text mining"],
    "Feature Engineering": [r"feature engineering", r"feature extraction"],
    "Apache Spark":     [r"apache spark", r"\bspark\b", r"pyspark"],
    "Airflow":          [r"airflow", r"apache airflow"],
    "Kafka":            [r"kafka", r"apache kafka"],
    "dbt":              [r"\bdbt\b", r"data build tool"],
    "ETL Pipelines":    [r"etl", r"data pipeline", r"data ingestion"],
    "MySQL":            [r"mysql"],
    "PostgreSQL":       [r"postgresql", r"postgres"],
    "MongoDB":          [r"mongodb", r"mongo"],
    "Redis":            [r"redis"],
    "AWS":              [r"\baws\b", r"amazon web services", r"s3\b", r"ec2\b", r"lambda"],
    "GCP":              [r"\bgcp\b", r"google cloud"],
    "Azure":            [r"azure", r"microsoft azure"],
    "Docker":           [r"docker", r"containerization", r"kubernetes", r"k8s"],
    "Git":              [r"\bgit\b", r"github", r"gitlab", r"version control"],
    "FastAPI":          [r"fastapi"],
    "Flask":            [r"\bflask\b"],
    "REST APIs":        [r"rest\s?api", r"restful", r"api development"],
    "Power BI":         [r"power bi", r"powerbi"],
    "Tableau":          [r"tableau"],
    "Excel":            [r"\bexcel\b", r"ms excel", r"microsoft excel", r"vlookup", r"pivot"],
    "Statistics":       [r"statistics", r"statistical analysis", r"hypothesis testing", r"regression"],
    "Linear Algebra":   [r"linear algebra", r"matrix", r"vectors"],
}


def extract_skills(text: str) -> List[str]:
    """
    Given raw resume text, return a list of canonical skill names
    that were found using regex pattern matching.

    Args:
        text: Raw resume text (may contain newlines, bullet points, etc.)

    Returns:
        Sorted list of unique matched skill names.
    """
    if not text:
        return []

    text_lower = text.lower()
    found: set[str] = set()

    for skill_name, patterns in SKILL_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text_lower, re.IGNORECASE):
                found.add(skill_name)
                break   # no need to check more aliases for this skill

    return sorted(found)


def clean_resume_text(raw: str) -> str:
    """
    Basic text cleaning before skill extraction.
    - Removes non-printable characters
    - Collapses multiple spaces / newlines
    - Strips leading/trailing whitespace
    """
    # remove non-printable except newline and tab
    text = re.sub(r"[^\x20-\x7E\n\t]", " ", raw)
    # collapse multiple whitespace (not newlines)
    text = re.sub(r"[ \t]+", " ", text)
    # collapse multiple newlines
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
