-- ============================================================
-- Seed Data for Job Market Skill Matcher
-- ============================================================

USE skill_matcher;

-- ------------------------------------------------------------
-- Skills (master list)
-- ------------------------------------------------------------
INSERT IGNORE INTO skills (name, category, level) VALUES
('Python',             'Programming',   'intermediate'),
('SQL',                'Database',      'intermediate'),
('Java',               'Programming',   'intermediate'),
('JavaScript',         'Programming',   'intermediate'),
('R',                  'Programming',   'intermediate'),
('Pandas',             'Data Science',  'intermediate'),
('NumPy',              'Data Science',  'intermediate'),
('Matplotlib',         'Data Science',  'beginner'),
('Seaborn',            'Data Science',  'beginner'),
('scikit-learn',       'ML',            'intermediate'),
('TensorFlow',         'ML',            'advanced'),
('PyTorch',            'ML',            'advanced'),
('XGBoost',            'ML',            'intermediate'),
('NLP / spaCy',        'ML',            'advanced'),
('Feature Engineering','ML',            'intermediate'),
('Apache Spark',       'Big Data',      'advanced'),
('Airflow',            'Big Data',      'intermediate'),
('Kafka',              'Big Data',      'advanced'),
('dbt',                'Big Data',      'intermediate'),
('ETL Pipelines',      'Big Data',      'intermediate'),
('MySQL',              'Database',      'intermediate'),
('PostgreSQL',         'Database',      'intermediate'),
('MongoDB',            'Database',      'intermediate'),
('Redis',              'Database',      'intermediate'),
('AWS',                'Cloud',         'intermediate'),
('GCP',                'Cloud',         'intermediate'),
('Azure',              'Cloud',         'intermediate'),
('Docker',             'DevOps',        'intermediate'),
('Git',                'DevOps',        'beginner'),
('FastAPI',            'Backend',       'intermediate'),
('Flask',              'Backend',       'intermediate'),
('REST APIs',          'Backend',       'intermediate'),
('Power BI',           'Visualization', 'beginner'),
('Tableau',            'Visualization', 'beginner'),
('Excel',              'Visualization', 'beginner'),
('Statistics',         'Data Science',  'intermediate'),
('Linear Algebra',     'Data Science',  'intermediate');

-- ------------------------------------------------------------
-- Job Roles
-- ------------------------------------------------------------
INSERT IGNORE INTO job_roles (id, title, category, description) VALUES
(1, 'Data Analyst',        'Data',    'Analyze data to derive business insights using SQL, Python, and visualization tools.'),
(2, 'Data Scientist',      'Data',    'Build predictive models and perform advanced analytics using ML and statistics.'),
(3, 'ML Engineer',         'ML',      'Design, build, and deploy machine learning models at scale.'),
(4, 'Data Engineer',       'Data',    'Build and maintain data pipelines, ETL processes, and data infrastructure.'),
(5, 'Backend Developer',   'Backend', 'Develop server-side logic, APIs, and database integrations.'),
(6, 'Full Stack Developer','Backend', 'Build both frontend and backend of web applications.'),
(7, 'Cloud Engineer',      'Cloud',   'Design and manage cloud infrastructure on AWS, GCP, or Azure.');

-- ------------------------------------------------------------
-- Job Role - Skill mappings
-- ------------------------------------------------------------

-- Data Analyst
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 1, id, 'must_have' FROM skills WHERE name IN ('Python', 'SQL', 'Excel', 'Pandas', 'Statistics');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 1, id, 'good_to_have' FROM skills WHERE name IN ('Matplotlib', 'Seaborn', 'Power BI', 'Tableau');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 1, id, 'optional' FROM skills WHERE name IN ('R', 'Git');

-- Data Scientist
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 2, id, 'must_have' FROM skills WHERE name IN ('Python', 'SQL', 'Statistics', 'scikit-learn', 'Pandas');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 2, id, 'good_to_have' FROM skills WHERE name IN ('TensorFlow', 'PyTorch', 'NumPy', 'Feature Engineering', 'Matplotlib');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 2, id, 'optional' FROM skills WHERE name IN ('XGBoost', 'NLP / spaCy', 'R', 'Linear Algebra');

-- ML Engineer
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 3, id, 'must_have' FROM skills WHERE name IN ('Python', 'TensorFlow', 'PyTorch', 'scikit-learn', 'Docker');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 3, id, 'good_to_have' FROM skills WHERE name IN ('AWS', 'Feature Engineering', 'Git', 'REST APIs', 'SQL');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 3, id, 'optional' FROM skills WHERE name IN ('Kafka', 'Apache Spark', 'FastAPI');

-- Data Engineer
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 4, id, 'must_have' FROM skills WHERE name IN ('Python', 'SQL', 'ETL Pipelines', 'Apache Spark');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 4, id, 'good_to_have' FROM skills WHERE name IN ('Airflow', 'Kafka', 'dbt', 'Docker', 'AWS');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 4, id, 'optional' FROM skills WHERE name IN ('PostgreSQL', 'MongoDB', 'Redis', 'Git');

-- Backend Developer
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 5, id, 'must_have' FROM skills WHERE name IN ('Python', 'SQL', 'REST APIs', 'Git');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 5, id, 'good_to_have' FROM skills WHERE name IN ('FastAPI', 'Flask', 'Docker', 'PostgreSQL');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 5, id, 'optional' FROM skills WHERE name IN ('Redis', 'MongoDB', 'AWS');

-- Full Stack Developer
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 6, id, 'must_have' FROM skills WHERE name IN ('JavaScript', 'Python', 'SQL', 'Git', 'REST APIs');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 6, id, 'good_to_have' FROM skills WHERE name IN ('Docker', 'PostgreSQL', 'MongoDB');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 6, id, 'optional' FROM skills WHERE name IN ('AWS', 'Redis');

-- Cloud Engineer
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 7, id, 'must_have' FROM skills WHERE name IN ('AWS', 'Docker', 'Git');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 7, id, 'good_to_have' FROM skills WHERE name IN ('GCP', 'Azure', 'Python', 'REST APIs');
INSERT IGNORE INTO job_role_skills (job_role_id, skill_id, importance)
SELECT 7, id, 'optional' FROM skills WHERE name IN ('Kafka', 'Airflow');

-- ------------------------------------------------------------
-- Course Recommendations
-- ------------------------------------------------------------
INSERT IGNORE INTO course_recommendations (skill_id, title, platform, url, level) VALUES
((SELECT id FROM skills WHERE name='Python'), 'Python for Everybody', 'Coursera', 'https://www.coursera.org/specializations/python', 'beginner'),
((SELECT id FROM skills WHERE name='Python'), 'Automate the Boring Stuff with Python', 'Udemy', 'https://www.udemy.com/course/automate/', 'beginner'),
((SELECT id FROM skills WHERE name='SQL'), 'Complete SQL Bootcamp', 'Udemy', 'https://www.udemy.com/course/the-complete-sql-bootcamp/', 'beginner'),
((SELECT id FROM skills WHERE name='SQL'), 'SQL for Data Science', 'Coursera', 'https://www.coursera.org/learn/sql-for-data-science', 'beginner'),
((SELECT id FROM skills WHERE name='Pandas'), 'Data Analysis with Pandas', 'YouTube', 'https://www.youtube.com/watch?v=ZyhVh-qRZPA', 'beginner'),
((SELECT id FROM skills WHERE name='Pandas'), 'Pandas Documentation Tutorial', 'Official', 'https://pandas.pydata.org/docs/getting_started/', 'beginner'),
((SELECT id FROM skills WHERE name='scikit-learn'), 'Machine Learning by Andrew Ng', 'Coursera', 'https://www.coursera.org/learn/machine-learning', 'beginner'),
((SELECT id FROM skills WHERE name='scikit-learn'), 'Scikit-learn Crash Course', 'YouTube', 'https://www.youtube.com/watch?v=0B5eIE_1vpU', 'beginner'),
((SELECT id FROM skills WHERE name='TensorFlow'), 'Deep Learning Specialization', 'Coursera', 'https://www.coursera.org/specializations/deep-learning', 'intermediate'),
((SELECT id FROM skills WHERE name='TensorFlow'), 'TensorFlow Developer Certificate', 'Coursera', 'https://www.coursera.org/professional-certificates/tensorflow-in-practice', 'intermediate'),
((SELECT id FROM skills WHERE name='PyTorch'), 'PyTorch for Deep Learning', 'Udemy', 'https://www.udemy.com/course/pytorch-for-deep-learning/', 'intermediate'),
((SELECT id FROM skills WHERE name='Docker'), 'Docker Mastery', 'Udemy', 'https://www.udemy.com/course/docker-mastery/', 'beginner'),
((SELECT id FROM skills WHERE name='Docker'), 'Docker Getting Started', 'Official', 'https://docs.docker.com/get-started/', 'beginner'),
((SELECT id FROM skills WHERE name='AWS'), 'AWS Cloud Practitioner', 'Coursera', 'https://www.coursera.org/professional-certificates/aws-cloud-technology-consultant', 'beginner'),
((SELECT id FROM skills WHERE name='AWS'), 'AWS Solutions Architect', 'Udemy', 'https://www.udemy.com/course/aws-certified-solutions-architect-associate/', 'intermediate'),
((SELECT id FROM skills WHERE name='Git'), 'Git & GitHub Crash Course', 'YouTube', 'https://www.youtube.com/watch?v=RGOj5yH7evk', 'beginner'),
((SELECT id FROM skills WHERE name='Statistics'), 'Statistics with Python', 'Coursera', 'https://www.coursera.org/specializations/statistics-with-python', 'beginner'),
((SELECT id FROM skills WHERE name='Statistics'), 'Khan Academy Statistics', 'Khan Academy', 'https://www.khanacademy.org/math/statistics-probability', 'beginner'),
((SELECT id FROM skills WHERE name='FastAPI'), 'FastAPI Official Tutorial', 'Official', 'https://fastapi.tiangolo.com/tutorial/', 'beginner'),
((SELECT id FROM skills WHERE name='REST APIs'), 'REST API Design', 'YouTube', 'https://www.youtube.com/watch?v=Q-BpqyOT3a8', 'beginner'),
((SELECT id FROM skills WHERE name='Flask'), 'Flask Mega Tutorial', 'Official', 'https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world', 'beginner'),
((SELECT id FROM skills WHERE name='Excel'), 'Excel Skills for Business', 'Coursera', 'https://www.coursera.org/specializations/excel', 'beginner'),
((SELECT id FROM skills WHERE name='Tableau'), 'Tableau Training', 'Coursera', 'https://www.coursera.org/professional-certificates/google-data-analytics', 'beginner'),
((SELECT id FROM skills WHERE name='Power BI'), 'Power BI Complete Guide', 'Udemy', 'https://www.udemy.com/course/microsoft-power-bi-up-running-with-power-bi-desktop/', 'beginner'),
((SELECT id FROM skills WHERE name='Apache Spark'), 'Apache Spark with Python', 'Udemy', 'https://www.udemy.com/course/spark-and-python-for-big-data-with-pyspark/', 'intermediate'),
((SELECT id FROM skills WHERE name='ETL Pipelines'), 'ETL with Python', 'YouTube', 'https://www.youtube.com/watch?v=dvMBBody2t4', 'beginner'),
((SELECT id FROM skills WHERE name='Kafka'), 'Apache Kafka for Beginners', 'Udemy', 'https://www.udemy.com/course/apache-kafka/', 'beginner'),
((SELECT id FROM skills WHERE name='Airflow'), 'Airflow Fundamentals', 'Astronomer', 'https://academy.astronomer.io/', 'beginner'),
((SELECT id FROM skills WHERE name='Feature Engineering'), 'Feature Engineering for ML', 'Coursera', 'https://www.coursera.org/learn/feature-engineering', 'intermediate'),
((SELECT id FROM skills WHERE name='NLP / spaCy'), 'NLP with Python', 'Coursera', 'https://www.coursera.org/specializations/natural-language-processing', 'intermediate'),
((SELECT id FROM skills WHERE name='JavaScript'), 'JavaScript Complete Guide', 'Udemy', 'https://www.udemy.com/course/the-complete-javascript-course/', 'beginner'),
((SELECT id FROM skills WHERE name='MongoDB'), 'MongoDB University', 'Official', 'https://university.mongodb.com/', 'beginner'),
((SELECT id FROM skills WHERE name='PostgreSQL'), 'PostgreSQL Tutorial', 'Official', 'https://www.postgresqltutorial.com/', 'beginner'),
((SELECT id FROM skills WHERE name='Redis'), 'Redis University', 'Official', 'https://university.redis.com/', 'beginner'),
((SELECT id FROM skills WHERE name='Linear Algebra'), 'Linear Algebra - Khan Academy', 'Khan Academy', 'https://www.khanacademy.org/math/linear-algebra', 'beginner'),
((SELECT id FROM skills WHERE name='GCP'), 'GCP Fundamentals', 'Coursera', 'https://www.coursera.org/specializations/gcp-data-machine-learning', 'beginner'),
((SELECT id FROM skills WHERE name='Azure'), 'Azure Fundamentals', 'Microsoft', 'https://learn.microsoft.com/en-us/training/paths/az-900-describe-cloud-concepts/', 'beginner');
