
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.resume import router as resume_router
app = FastAPI(
    title="AI CV Analyzer API",
    description="Backend API for AI-powered CV analysis",
    version="1.0.0"
)
app.include_router(resume_router, prefix="/api/resumes", tags=["Resumes"])
# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AI CV Analyzer API is running!",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
