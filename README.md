# AI CV Analyzer

A web-based application that helps students and job seekers analyze their CVs, identify skills, evaluate CV quality, and discover suitable career opportunities.

The project is being developed as a **Web Engineering semester project** using React and FastAPI.

## Project Overview

AI CV Analyzer aims to simplify the CV evaluation process.

Users will be able to upload their CVs in PDF or DOCX format. The system extracts relevant information, identifies skills and sections, calculates a CV score, and provides feedback to help users improve their resumes.

Future functionality will include AI-generated recommendations and job matching based on candidate skills and qualifications.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, JavaScript, HTML, CSS |
| Frontend Tool | Vite |
| Backend | Python, FastAPI |
| API | REST API |
| Database (Planned) | PostgreSQL |
| ORM (Planned) | SQLAlchemy |
| PDF Extraction | PyMuPDF |
| DOCX Extraction | python-docx |
| Version Control | Git and GitHub |
| AI Integration (Planned) | Google Gemini API |

## Current Features

- Modern dark-themed dashboard.
- CV upload interface.
- PDF and DOCX file support.
- File size validation (maximum 5 MB).
- Backend API built with FastAPI.
- Frontend-to-backend communication.
- Text extraction from PDF and DOCX files.
- Basic identification of candidate information, including name, email, and phone number.
- Rule-based technical skill detection.
- Basic CV section detection.
- Initial Python-based CV scoring module.

## Planned Features

- User registration and login.
- PostgreSQL database integration.
- AI-powered CV feedback and recommendations.
- Identification of CV strengths and weaknesses.
- Improved CV scoring and evaluation.
- Automatic job role recommendations.
- Custom job description matching.
- Matched and missing skill identification.
- Analysis history and report management.

## Project Structure

```text
AI-CV-Analyzer/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   └── resume.py
│   │   ├── services/
│   │   │   ├── cv_analyzer.py
│   │   │   ├── cv_scorer.py
│   │   │   └── file_extractor.py
│   │   └── main.py
│   │
│   ├── uploads/
│   ├── requirements.txt
│   ├── test_analyzer.py
│   └── test_scorer.py
│
├── public/
│
├── src/
│   ├── components/
│   │   └── Dashboard.jsx
│   ├── pages/
│   │   └── UploadCV.jsx
│   ├── services/
│   │   └── api.js
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
│
├── .gitignore
├── index.html
├── package.json
├── package-lock.json
└── vite.config.js
```

## Getting Started

### Prerequisites

Install the following before running the project:

- Node.js and npm
- Python 3.12
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/khawarali09/AI-CV-Analyzer.git
cd AI-CV-Analyzer
```

### 2. Setup the Frontend

Install the dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at:

`http://localhost:5173`

### 3. Setup the Backend

Create a Python virtual environment:

```bash
py -3.12 -m venv backend/venv
```

Activate it in Windows PowerShell:

```powershell
.\backend\venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
python -m pip install -r backend/requirements.txt
```

Start the FastAPI server from the project root:

```bash
python -m uvicorn app.main:app --reload --app-dir backend
```

The backend API will be available at:

`http://127.0.0.1:8000`

### 4. API Documentation

FastAPI provides interactive API documentation at:

`http://127.0.0.1:8000/docs`

## Current Development Status

**Project status:** Under Development

The initial React frontend and FastAPI backend have been created. CV upload, file extraction, and basic rule-based analysis are implemented.

Database integration, authentication, AI-powered feedback, and job matching are planned for upcoming development stages.

## Future Job Recommendations

The planned job recommendation system will support roles such as:

- Python Developer
- Frontend Developer
- Backend Developer
- Software Engineer
- Data Analyst
- Machine Learning Engineer
- Computer Vision Engineer
- React Developer

## Project Goals

- Build a practical full-stack web application.
- Understand frontend and backend integration.
- Implement CV processing using Python.
- Apply database management concepts.
- Explore AI-powered resume analysis.
- Develop a useful project for academic demonstration and portfolio development.

## Author

**Khawar Ali**

BS Computer Science Student

GitHub: [@khawarali09](https://github.com/khawarali09)

---

*This project is developed for educational purposes as part of a Web Engineering semester project.*