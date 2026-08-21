-- ============================================================
-- Job Market Skill Matcher - MySQL Schema
-- Run: mysql -u root -p < schema.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS skill_matcher;
USE skill_matcher;

-- ------------------------------------------------------------
-- 1. users
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    name          VARCHAR(100)  NOT NULL,
    email         VARCHAR(150)  UNIQUE NOT NULL,
    password_hash VARCHAR(255)  NOT NULL,
    created_at    TIMESTAMP     DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------
-- 2. job_roles  (Data Analyst, ML Engineer, Python Dev …)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS job_roles (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    title       VARCHAR(100) NOT NULL,
    category    VARCHAR(100),          -- "Data", "Backend", "ML"
    description TEXT
);

-- ------------------------------------------------------------
-- 3. skills  (master list of every skill in the system)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS skills (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    name     VARCHAR(100) UNIQUE NOT NULL,
    category VARCHAR(100),             -- "Programming", "ML", "Cloud", "Database"
    level    ENUM('beginner','intermediate','advanced') DEFAULT 'intermediate'
);

-- ------------------------------------------------------------
-- 4. job_role_skills  (which skills each role needs)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS job_role_skills (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    job_role_id INT NOT NULL,
    skill_id    INT NOT NULL,
    importance  ENUM('must_have','good_to_have','optional') DEFAULT 'must_have',
    FOREIGN KEY (job_role_id) REFERENCES job_roles(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id)    REFERENCES skills(id)    ON DELETE CASCADE,
    UNIQUE KEY uq_role_skill (job_role_id, skill_id)
);

-- ------------------------------------------------------------
-- 5. user_profiles  (resume text + NLP-parsed skills)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS user_profiles (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    user_id       INT  UNIQUE NOT NULL,
    resume_text   TEXT,
    parsed_skills JSON,                -- ["Python","SQL","Pandas"]
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- 6. user_skills  (skills a user has confirmed / self-rated)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS user_skills (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    skill_id    INT NOT NULL,
    proficiency ENUM('beginner','intermediate','advanced') DEFAULT 'beginner',
    FOREIGN KEY (user_id)  REFERENCES users(id)  ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE,
    UNIQUE KEY uq_user_skill (user_id, skill_id)
);

-- ------------------------------------------------------------
-- 7. skill_gap_results  (stored analysis per user+role)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS skill_gap_results (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    user_id        INT     NOT NULL,
    job_role_id    INT     NOT NULL,
    fit_score      FLOAT   NOT NULL,   -- 0.0 to 100.0
    missing_skills JSON,               -- [{"id":3,"name":"Docker","importance":"must_have"}]
    analyzed_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id)     REFERENCES users(id)     ON DELETE CASCADE,
    FOREIGN KEY (job_role_id) REFERENCES job_roles(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- 8. course_recommendations  (courses mapped to each skill)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS course_recommendations (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    skill_id INT          NOT NULL,
    title    VARCHAR(200) NOT NULL,
    platform VARCHAR(100),             -- "Coursera", "YouTube", "Udemy"
    url      VARCHAR(500),
    level    ENUM('beginner','intermediate','advanced') DEFAULT 'beginner',
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
);
