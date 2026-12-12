
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from PIL import Image
from pathlib import Path

from safety import analyze_safety
from crack import analyze_crack
from valuation import ValuationRequest, calculate_valuation
from planning import PlanningRequest, generate_project_plan
from daily import DailyRequest, generate_daily_plan
from chatbot import ChatRequest, generate_chat_response
from weather import WeatherRequest, generate_weather_advisory

import uuid
import io


app = FastAPI(title="Construction Intelligence API")


# ==========================================
# REQUEST MODELS
# ==========================================

class SafetyRequest(BaseModel):
    description: str


# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://constructiq-frontend-one.vercel.app",
        "https://constructiq-frontend-git-main-my-website-44b3.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# UPLOAD DIRECTORY
# ==========================================

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


# ==========================================
# HOME ENDPOINT
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Construction Intelligence API is running!",
        "status": "success"
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health():
    return {"status": "healthy"}


# ==========================================
# CONSTRUCTION IMAGE UPLOAD
# ==========================================

@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):

    allowed_types = ["image/jpeg", "image/png", "image/webp"]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG, PNG and WEBP images are allowed."
        )

    contents = await file.read()

    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Image size must be below 10 MB."
        )

    try:
        image = Image.open(io.BytesIO(contents))
        image.verify()

        image = Image.open(io.BytesIO(contents))
        width, height = image.size

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file."
        )

    extension = {
        "image/jpeg": ".jpg",
        "image/png": ".png",
        "image/webp": ".webp"
    }[file.content_type]

    filename = f"{uuid.uuid4()}{extension}"
    file_path = UPLOAD_DIR / filename

    with open(file_path, "wb") as buffer:
        buffer.write(contents)

    return {
        "message": "Construction image uploaded successfully",
        "filename": filename,
        "width": width,
        "height": height,
        "size_bytes": len(contents),
        "status": "success"
    }


# ==========================================
# CONSTRUCTION SITE SAFETY ANALYSIS
# ==========================================

@app.post("/analyze-safety")
def analyze_site_safety(request: SafetyRequest):

    try:
        report = analyze_safety(request.description)
        return report.model_dump()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Safety analysis failed."
        )


# ==========================================
# STRUCTURAL CRACK ANALYSIS
# ==========================================

@app.post("/analyze-crack")
def analyze_structural_crack(request: SafetyRequest):

    try:
        report = analyze_crack(request.description)
        return report.model_dump()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Crack analysis failed."
        )


# ==========================================
# REAL ESTATE VALUATION
# ==========================================

@app.post("/calculate-valuation")
def calculate_property_valuation(request: ValuationRequest):

    try:
        report = calculate_valuation(request)
        return report.model_dump()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Property valuation failed."
        )


# ==========================================
# CONSTRUCTION PROJECT PLANNING
# ==========================================

@app.post("/generate-project-plan")
def generate_construction_plan(request: PlanningRequest):

    try:
        report = generate_project_plan(request)
        return report.model_dump()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Project planning failed."
        )


# ==========================================
# DAILY CONSTRUCTION SITE ASSISTANT
# ==========================================

@app.post("/generate-daily-plan")
def generate_site_daily_plan(request: DailyRequest):

    try:
        report = generate_daily_plan(request)
        return report.model_dump()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Daily site plan generation failed."
        )


# ==========================================
# CONSTRUCTION KNOWLEDGE CHATBOT
# ==========================================

@app.post("/chat")
def construction_chat(request: ChatRequest):

    try:
        report = generate_chat_response(request)
        return report.model_dump()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Construction chatbot failed."
        )


# ==========================================
# WEATHER-AWARE CONSTRUCTION SITE ADVISORY
# ==========================================

@app.post("/weather-advisory")
def construction_weather_advisory(request: WeatherRequest):

    try:
        report = generate_weather_advisory(request)
        return report.model_dump()

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Weather advisory generation failed."
        )
