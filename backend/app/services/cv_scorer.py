
import re


def score_contact(text):
    score = 0

    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        score += 5

    if re.search(r"\+?\d[\d\s-]{8,}\d", text):
        score += 5

    return score


def score_summary(text):
    match = re.search(
        r"(profile|summary|professional summary|objective)\s*(.*?)(?=\n(?:experience|projects|education|skills)\b|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return 0

    summary_text = match.group(2).strip()
    word_count = len(summary_text.split())

    if word_count >= 50:
        return 10
    elif word_count >= 25:
        return 7
    elif word_count >= 10:
        return 4

    return 2


def score_skills(skills):
    count = len(skills)

    if count >= 15:
        return 20
    elif count >= 10:
        return 15
    elif count >= 5:
        return 10
    elif count >= 1:
        return 5

    return 0


def score_education(text):
    text_lower = text.lower()

    score = 0

    if "education" in text_lower:
        score += 5

    if re.search(r"\b(bachelor|b\.?s\.?|master|m\.?s\.?|phd|intermediate|matriculation)\b", text_lower):
        score += 7

    if re.search(r"\b(19|20)\d{2}\b", text):
        score += 3

    return min(score, 15)


def score_projects(text):
    match = re.search(
        r"\bprojects\b(.*?)(?=\n(?:skills|education|experience|certifications|languages)\b|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return 0

    project_text = match.group(1)

    # Count non-empty lines as a simple first approximation.
    project_count = len([
        line for line in project_text.splitlines()
        if line.strip()
    ])

    if project_count >= 8:
        return 20
    elif project_count >= 5:
        return 15
    elif project_count >= 2:
        return 10
    elif project_count >= 1:
        return 5

    return 0


def score_experience(text):
    match = re.search(
        r"\b(experience|work experience|professional experience)\b(.*?)(?=\n(?:projects|education|skills|certifications)\b|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return 0

    experience_text = match.group(2).strip()

    if len(experience_text.split()) >= 30:
        return 15
    elif len(experience_text.split()) >= 10:
        return 10
    else:
        return 5


def score_formatting(text):
    score = 10

    if len(text.strip()) < 300:
        score -= 3

    if len(re.findall(r"\n", text)) < 5:
        score -= 2

    if re.search(r"([A-Za-z])\1{5,}", text):
        score -= 2

    return max(score, 0)


def calculate_cv_score(text, skills):

    scores = {
        "contact_information": score_contact(text),
        "professional_summary": score_summary(text),
        "technical_skills": score_skills(skills),
        "education": score_education(text),
        "projects": score_projects(text),
        "experience": score_experience(text),
        "formatting_readability": score_formatting(text)
    }

    total_score = sum(scores.values())

    return {
        "category_scores": scores,
        "total_score": total_score,
        "maximum_score": 100
    }
