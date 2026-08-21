-- ============================================================
-- Seed Data  –  run AFTER schema.sql
-- mysql -u root -p skill_matcher < data/seed.sql
-- ============================================================

USE skill_matcher;

-- ------------------------------------------------------------
-- Job Roles
-- ------------------------------------------------------------
INSERT INTO job_roles (title, category, description) VALUES
('Data Analyst',       'Data',    'Analyses data to extract business insights using SQL, Excel, and BI tools.'),
('Data Engineer',      'Data',    'Builds and maintains data pipelines, warehouses, and ETL processes.'),
('ML Engineer',        'ML',      'Designs, trains, and deploys machine learning models at scale.'),
('Python Developer',   'Backend', 'Builds backend services and APIs using Python frameworks.'),
('Data Scientist',     'Data',    'Combines statistical analysis and ML to solve complex business problems.');

-- ------------------------------------------------------------
-- Skills
-- ------------------------------------------------------------
INSERT INTO skills (name, category, level) VALUES
-- Programming
('Python',            'Programming', 'intermediate'),
('SQL',               'Database',    'intermediate'),
('Java',              'Programming', 'intermediate'),
('JavaScript',        'Programming', 'intermediate'),
('R',                 'Programming', 'intermediate'),
-- Data / ML
('Pandas',            'Data',        'intermediate'),
('NumPy',             'Data',        'beginner'),
('Matplotlib',        'Data',        'beginner'),
('Seaborn',           'Data',        'beginner'),
('scikit-learn',      'ML',          'intermediate'),
('TensorFlow',        'ML',          'advanced'),
('PyTorch',           'ML',          'advanced'),
('XGBoost',           'ML',          'intermediate'),
('NLP / spaCy',       'ML',          'intermediate'),
('Feature Engineering','ML',         'intermediate'),
-- Data Engineering
('Apache Spark',      'Data Eng',    'advanced'),
('Airflow',           'Data Eng',    'intermediate'),
('Kafka',             'Data Eng',    'advanced'),
('dbt',               'Data Eng',    'intermediate'),
('ETL Pipelines',     'Data Eng',    'intermediate'),
-- Databases / Cloud
('MySQL',             'Database',    'intermediate'),
('PostgreSQL',        'Database',    'intermediate'),
('MongoDB',           'Database',    'intermediate'),
('Redis',             'Database',    'intermediate'),
('AWS',               'Cloud',       'intermediate'),
('GCP',               'Cloud',       'intermediate'),
('Azure',             'Cloud',       'intermediate'),
-- Dev / Tools
('Docker',            'DevOps',      'intermediate'),
('Git',               'DevOps',      'beginner'),
('FastAPI',           'Backend',     'intermediate'),
('Flask',             'Backend',     'intermediate'),
('REST APIs',         'Backend',     'intermediate'),
-- BI / Visualisation
('Power BI',          'BI',          'intermediate'),
('Tableau',           'BI',          'intermediate'),
('Excel',             'BI',          'beginner'),
-- Stats
('Statistics',        'Math',        'intermediate'),
('Linear Algebra',    'Math',        'intermediate');

-- ------------------------------------------------------------
-- job_role_skills
-- ------------------------------------------------------------

-- Data Analyst
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 1, id, 'must_have'    FROM skills WHERE name IN ('SQL','Python','Excel','Statistics');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 1, id, 'good_to_have' FROM skills WHERE name IN ('Power BI','Tableau','Pandas','Matplotlib','Seaborn');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 1, id, 'optional'     FROM skills WHERE name IN ('R','Git','AWS');

-- Data Engineer
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 2, id, 'must_have'    FROM skills WHERE name IN ('Python','SQL','ETL Pipelines','Docker','Git');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 2, id, 'good_to_have' FROM skills WHERE name IN ('Apache Spark','Airflow','Kafka','dbt','PostgreSQL','AWS');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 2, id, 'optional'     FROM skills WHERE name IN ('MongoDB','Redis','GCP','Azure');

-- ML Engineer
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 3, id, 'must_have'    FROM skills WHERE name IN ('Python','scikit-learn','Statistics','Linear Algebra','Git','Docker');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 3, id, 'good_to_have' FROM skills WHERE name IN ('TensorFlow','PyTorch','XGBoost','Feature Engineering','NLP / spaCy','AWS');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 3, id, 'optional'     FROM skills WHERE name IN ('Apache Spark','Kafka','REST APIs','GCP');

-- Python Developer
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 4, id, 'must_have'    FROM skills WHERE name IN ('Python','REST APIs','Git','Docker','SQL');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 4, id, 'good_to_have' FROM skills WHERE name IN ('FastAPI','Flask','PostgreSQL','Redis','AWS');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 4, id, 'optional'     FROM skills WHERE name IN ('MongoDB','Kafka','Azure','JavaScript');

-- Data Scientist
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 5, id, 'must_have'    FROM skills WHERE name IN ('Python','SQL','Statistics','Linear Algebra','scikit-learn','Pandas','NumPy');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 5, id, 'good_to_have' FROM skills WHERE name IN ('TensorFlow','XGBoost','Feature Engineering','NLP / spaCy','Tableau','Matplotlib','Git');
INSERT INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 5, id, 'optional'     FROM skills WHERE name IN ('R','Spark','Docker','AWS','Power BI');

-- ------------------------------------------------------------
-- Course Recommendations
-- ------------------------------------------------------------
INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Python for Everybody', 'Coursera', 'https://www.coursera.org/specializations/python', 'beginner'
FROM skills WHERE name = 'Python';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'SQL for Data Science', 'Coursera', 'https://www.coursera.org/learn/sql-for-data-science', 'beginner'
FROM skills WHERE name = 'SQL';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Pandas Tutorial – Full Course', 'YouTube', 'https://www.youtube.com/watch?v=vmEHCJofslg', 'beginner'
FROM skills WHERE name = 'Pandas';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Machine Learning Specialization', 'Coursera', 'https://www.coursera.org/specializations/machine-learning-introduction', 'intermediate'
FROM skills WHERE name = 'scikit-learn';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Docker for Beginners', 'YouTube', 'https://www.youtube.com/watch?v=fqMOX6JJhGo', 'beginner'
FROM skills WHERE name = 'Docker';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Deep Learning Specialization', 'Coursera', 'https://www.coursera.org/specializations/deep-learning', 'advanced'
FROM skills WHERE name = 'TensorFlow';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Statistics for Data Science', 'Udemy', 'https://www.udemy.com/course/statistics-for-data-science-and-business-analysis/', 'beginner'
FROM skills WHERE name = 'Statistics';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Apache Spark with Python', 'Udemy', 'https://www.udemy.com/course/taming-big-data-with-apache-spark-hands-on/', 'advanced'
FROM skills WHERE name = 'Apache Spark';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'FastAPI Full Course', 'YouTube', 'https://www.youtube.com/watch?v=7t2alSnE2-I', 'intermediate'
FROM skills WHERE name = 'FastAPI';

INSERT INTO course_recommendations (skill_id, title, platform, url, level)
SELECT id, 'Tableau for Beginners', 'Udemy', 'https://www.udemy.com/course/tableau10/', 'beginner'
FROM skills WHERE name = 'Tableau';
