
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from uuid import uuid4
from app.services.file_extractor import extract_text
from app.services.cv_analyzer import analyze_cv

router = APIRouter()

UPLOAD_DIR = Path("backend/uploads")
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_EXTENSIONS = [".pdf", ".docx"]


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    # Check file extension
    file_extension = Path(file.filename).suffix.lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed."
        )

    # Read file content
    contents = await file.read()

    # Check file size
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File size must not exceed 5 MB."
        )

    # Generate a unique filename
    unique_filename = f"{uuid4()}{file_extension}"
    file_path = UPLOAD_DIR / unique_filename

    # Save file
    with open(file_path, "wb") as uploaded_file:
        uploaded_file.write(contents)

    # Extract text from the uploaded CV
    try:
        extracted_text = extract_text(file_path)
        # Analyze extracted CV text
        analysis = analyze_cv(extracted_text)

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Could not extract text from file: {str(error)}"
        )

    return {
        "message": "CV uploaded successfully!",
        "original_filename": file.filename,
        "saved_filename": unique_filename,
        "file_size": len(contents),
        "extracted_text": extracted_text,
        "character_count": len(extracted_text),
        # Analyze extracted CV text
        "analysis": analysis
    }
