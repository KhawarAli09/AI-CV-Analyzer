
from backend.app.services.cv_analyzer import analyze_cv

sample_text = """
Khawar Ali
Data Science Developer
khawarali@example.com
+92 3455251879

PROFILE
Computer Science student interested in Python and Machine Learning.

EDUCATION
BS Computer Science

PROJECTS
Real-Time Face Detection System

SKILLS
Python, C++, OpenCV, Pandas, NumPy, GitHub
"""

result = analyze_cv(sample_text)

print(result)
