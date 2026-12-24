from __future__ import annotations

import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

APP_NAME = "BharatAgriSetu API"
VERSION = "2.0.0"

LANGUAGES = [
    {"code": "en", "name": "English", "translation_status": "reviewed-core"},
    {"code": "hi", "name": "Hindi", "translation_status": "review-needed"},
    {"code": "ta", "name": "Tamil", "translation_status": "review-needed"},
    {"code": "te", "name": "Telugu", "translation_status": "review-needed"},
    {"code": "kn", "name": "Kannada", "translation_status": "review-needed"},
    {"code": "ml", "name": "Malayalam", "translation_status": "review-needed"},
    {"code": "mr", "name": "Marathi", "translation_status": "review-needed"},
    {"code": "bn", "name": "Bengali", "translation_status": "review-needed"},
    {"code": "gu", "name": "Gujarati", "translation_status": "review-needed"},
    {"code": "pa", "name": "Punjabi", "translation_status": "review-needed"},
    {"code": "or", "name": "Odia", "translation_status": "review-needed"},
    {"code": "as", "name": "Assamese", "translation_status": "review-needed"},
    {"code": "ur", "name": "Urdu", "translation_status": "review-needed"},
    {"code": "ne", "name": "Nepali", "translation_status": "review-needed"},
    {"code": "kok", "name": "Konkani", "translation_status": "review-needed"},
    {"code": "sa", "name": "Sanskrit", "translation_status": "review-needed"},
    {"code": "sd", "name": "Sindhi", "translation_status": "review-needed"},
    {"code": "mai", "name": "Maithili", "translation_status": "review-needed"},
    {"code": "doi", "name": "Dogri", "translation_status": "review-needed"},
    {"code": "ks", "name": "Kashmiri", "translation_status": "review-needed"},
    {"code": "mni", "name": "Meitei", "translation_status": "translation-pending"},
    {"code": "brx", "name": "Bodo", "translation_status": "translation-pending"},
    {"code": "sat", "name": "Santali", "translation_status": "translation-pending"},
    {"code": "trp", "name": "Kokborok", "translation_status": "translation-pending"},
    {"code": "kha", "name": "Khasi", "translation_status": "translation-pending"},
    {"code": "lus", "name": "Mizo", "translation_status": "translation-pending"},
    {"code": "grt", "name": "Garo", "translation_status": "translation-pending"},
    {"code": "tcy", "name": "Tulu", "translation_status": "translation-pending"},
    {"code": "kfa", "name": "Kodava", "translation_status": "translation-pending"},
    {"code": "bfd", "name": "Badaga", "translation_status": "translation-pending"},
    {"code": "saz", "name": "Saurashtra", "translation_status": "translation-pending"},
    {"code": "lbj", "name": "Ladakhi", "translation_status": "translation-pending"},
]

app = FastAPI(
    title=APP_NAME,
    version=VERSION,
    description=(
        "A development API foundation for BharatAgriSetu. "
        "Agricultural content is educational and must be validated locally."
    ),
)

origins = [
    item.strip()
    for item in os.getenv(
        "CORS_ORIGINS",
        "https://kumudeshgandhiraj-web.github.io,http://localhost:5500,http://127.0.0.1:5500",
    ).split(",")
    if item.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)


class AssistantRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1200)
    language: str = Field(default="en", min_length=2, max_length=8)
    state: str | None = Field(default=None, max_length=80)
    district: str | None = Field(default=None, max_length=80)


class CropGuidanceRequest(BaseModel):
    state: str = Field(min_length=2, max_length=80)
    district: str = Field(min_length=2, max_length=80)
    soil: Literal["sandy", "clay", "loamy", "black", "red", "unknown"] = "unknown"
    water: Literal["low", "medium", "high", "unknown"] = "unknown"
    season: Literal["kharif", "rabi", "zaid", "year-round", "unknown"] = "unknown"


@app.get("/")
def root():
    return {
        "name": APP_NAME,
        "version": VERSION,
        "status": "development",
        "docs": "/docs",
        "health": "/api/v1/health",
    }


@app.get("/api/v1/health")
def health():
    return {"status": "ok", "service": APP_NAME, "version": VERSION}


@app.get("/api/v1/languages")
def get_languages():
    return {"count": len(LANGUAGES), "languages": LANGUAGES}


@app.post("/api/v1/crop-guidance")
def crop_guidance(payload: CropGuidanceRequest):
    # Deliberately returns no crop prescription until verified agronomy data
    # and a district-specific ruleset are integrated.
    return {
        "status": "needs-local-validation",
        "location": {"state": payload.state, "district": payload.district},
        "inputs": {
            "soil": payload.soil,
            "water": payload.water,
            "season": payload.season,
        },
        "message": (
            "Your inputs were received. District-specific crop recommendations "
            "are not enabled yet. Confirm choices with your local Krishi Vigyan "
            "Kendra or agriculture department before investing."
        ),
        "recommendations": [],
        "source_status": "no-live-agronomy-source-connected",
    }


@app.post("/api/v1/assistant")
def assistant(payload: AssistantRequest):
    provider = os.getenv("AI_PROVIDER", "").strip()
    api_key = os.getenv("AI_API_KEY", "").strip()
    if not provider or not api_key:
        raise HTTPException(
            status_code=503,
            detail=(
                "Kisan AI is not configured yet. Add a supported provider and "
                "API key to the server environment; never put keys in frontend code."
            ),
        )
    # Provider integration is intentionally not faked. Add a vetted adapter,
    # retrieval sources, rate limits and safety evaluation before enabling it.
    raise HTTPException(
        status_code=501,
        detail="The selected AI provider adapter has not been implemented or tested.",
    )
