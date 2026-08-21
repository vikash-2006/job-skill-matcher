# Job Market Skill Matcher

Upload your resume → Select a job role → Get a fit score + skill gap analysis + course recommendations.

---

## Stack

| Layer    | Technology                       |
|----------|----------------------------------|
| Frontend | HTML5 + CSS3 + Vanilla JS (SPA)  |
| Backend  | Python 3.12 + FastAPI            |
| Database | MySQL 8 + SQLAlchemy ORM         |
| ML       | Regex NLP + weighted scoring     |

---

## Setup

### 1. MySQL

```bash
mysql -u root -p < schema.sql
mysql -u root -p skill_matcher < data/seed.sql
```

### 2. Update DB credentials

Open `backend/database.py` and update:
```python
DB_URL = "mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/skill_matcher"
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the backend

```bash
uvicorn backend.main:app --reload --port 8000
```

API docs → http://localhost:8000/docs

### 5. Open the frontend

Open `frontend/index.html` directly in your browser, **or** serve it with:

```bash
python -m http.server 5500 --directory frontend
```

Then open http://localhost:5500

---

## API Endpoints

| Method | Path                  | Description                      |
|--------|-----------------------|----------------------------------|
| POST   | /auth/register        | Create account                   |
| POST   | /auth/login           | Login, get JWT                   |
| GET    | /auth/me              | Current user info                |
| POST   | /resume/upload-text   | Submit resume text               |
| POST   | /resume/upload-file   | Upload .txt / .pdf file          |
| GET    | /resume/profile       | Get parsed profile               |
| GET    | /resume/skills        | List user's skills               |
| POST   | /resume/skills        | Add a skill manually             |
| DELETE | /resume/skills/{id}   | Remove a skill                   |
| GET    | /jobs                 | List all job roles               |
| GET    | /jobs/{id}            | Job role + required skills       |
| GET    | /skills               | All skills in system             |
| POST   | /analyze              | Run skill gap analysis           |
| GET    | /results              | Past analysis history            |
| GET    | /courses/{skill_id}   | Course recommendations           |

---

## Project Structure

```
job-skill-matcher/
├── schema.sql                  ← MySQL schema
├── requirements.txt
├── data/
│   └── seed.sql                ← Job roles, skills, courses
├── backend/
│   ├── main.py                 ← FastAPI app + CORS
│   ├── database.py             ← SQLAlchemy engine + session
│   ├── models.py               ← ORM models (8 tables)
│   ├── schemas.py              ← Pydantic request/response
│   ├── routers/
│   │   ├── auth.py             ← Register, login, JWT
│   │   ├── resume.py           ← Upload, parse, user skills
│   │   └── analysis.py        ← Job roles, analyze, results
│   └── ml/
│       ├── extractor.py        ← Regex NLP skill extraction
│       └── matcher.py         ← Fit score + gap calculation
└── frontend/
    ├── index.html              ← SPA (all pages)
    ├── css/style.css           ← Dark glassmorphic UI
    └── js/app.js               ← All frontend logic
```
