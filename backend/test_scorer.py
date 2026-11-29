
from backend.app.services.cv_scorer import calculate_cv_score

sample_text = """
Khawar Ali
khawarali@example.com
+92 3455251879

PROFILE
Computer Science student with experience in Python development,
machine learning, data analysis, and computer vision projects.

EXPERIENCE
AI/ML Intern at a software company. Worked on computer vision
projects, model training, API development, and deployment.

PROJECTS
Real-Time Person Detection System
Pakistani Food Classifier
Spam Email Detection System

EDUCATION
BS Computer Science
2024 - 2028
"""

sample_skills = [
    "Python", "C++", "OpenCV", "FastAPI",
    "Pandas", "NumPy", "Machine Learning",
    "YOLO", "Streamlit", "MySQL"
]

result = calculate_cv_score(sample_text, sample_skills)

print("CV SCORE:", result["total_score"], "/ 100")
print("\nCATEGORY SCORES:")

for category, score in result["category_scores"].items():
    print(category, ":", score)
