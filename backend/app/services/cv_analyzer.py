
import re


def extract_name(text):
    lines = text.strip().split("\n")

    for line in lines:
        line = line.strip()

        if line and not re.search(r"@|[0-9]", line):
            if line.lower() not in ["projects", "education", "skills", "profile"]:
                return line

    return "Not identified"


def extract_email(text):
    email = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return email.group(0) if email else "Not identified"


def extract_phone(text):
    phone = re.search(r"\+?\d[\d\s-]{8,}\d", text)

    return phone.group(0).strip() if phone else "Not identified"


def extract_skills(text):
    
    known_skills = [
    # Programming languages
        "Python", "C++", "Java", "JavaScript",

    # Frontend
        "React", "HTML", "CSS",

    # Backend
        "FastAPI", "REST APIs", "Node.js",

    # Databases
        "SQL", "MySQL", "PostgreSQL", "SQLite",

    # Data science
        "Pandas", "NumPy", "Matplotlib",
        "Machine Learning", "Data Science",
        "Data Analysis", "Data Cleaning",
        "Data Visualization", "EDA",

    # AI and computer vision
        "OpenCV", "Computer Vision", "YOLO",
        "VLM", "VLM fine-tuning",
        "Moondream", "Scikit-learn",
        "TF-IDF", "Image preprocessing",

    # Deployment and tools
        "AWS EC2", "Streamlit",
        "Git", "GitHub", "Jupyter Notebook",
        "VS Code", "PyCharm", "Google Colab"
    ]


    found_skills = []

    for skill in known_skills:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills



def extract_sections(text):

    sections = {
        "education": ["education", "academic background"],
        "projects": ["projects", "personal projects"],
        "experience": [
            "experience",
            "work experience",
            "professional experience"
        ],
        "certifications": ["certifications", "certificates"],
        "summary": [
            "profile",
            "summary",
            "professional summary",
            "objective"
        ]
    }

    # Check headings line by line
    lines = [line.strip().lower() for line in text.splitlines()]

    found_sections = {}

    for section, keywords in sections.items():

        found_sections[section] = any(
            line in keywords for line in lines
        )

    return found_sections
    

def analyze_cv(text):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "sections": extract_sections(text)
    }
