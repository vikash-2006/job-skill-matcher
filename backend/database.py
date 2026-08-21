# backend/database.py
# SQLAlchemy engine + session factory
# ─────────────────────────────────────────────────────────────
# Update DB_URL with your MySQL credentials before running.
# ─────────────────────────────────────────────────────────────

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# ── Connection string ──────────────────────────────────────────
# Format: mysql+pymysql://<user>:<password>@<host>:<port>/<db>
DB_URL = "mysql+pymysql://root:root123@localhost:3306/skill_matcher"

# ── Engine ──────────────────────────────────────────────────────
engine = create_engine(
    DB_URL,
    pool_pre_ping=True,   # drop stale connections automatically
    pool_size=10,
    max_overflow=20,
    echo=False,           # set True to log every SQL query
)

# ── Session factory ────────────────────────────────────────────
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# ── Base class for ORM models ──────────────────────────────────
Base = declarative_base()


# ── FastAPI dependency ─────────────────────────────────────────
def get_db():
    """
    Yields a database session and always closes it afterwards.
    Use as:  db: Session = Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
