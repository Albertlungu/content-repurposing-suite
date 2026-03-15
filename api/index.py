"""
Content Repurposing Suite - Vercel Serverless API
Adapted for serverless deployment with minimal dependencies.
"""

import os
import sys
import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Try to import text processor (may fail without spaCy installed)
try:
    from app.services.text_processor import text_processor
    NLP_AVAILABLE = True
except ImportError as e:
    logging.warning(f"NLP modules not available: {e}")
    NLP_AVAILABLE = False

# Initialize FastAPI app
app = FastAPI(
    title="Content Repurposing Suite API",
    description="Serverless version for Vercel deployment",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/")
async def root():
    return {
        "service": "Content Repurposing Suite API",
        "version": "1.0.0",
        "status": "running",
        "deployment": "vercel-serverless",
        "nlp_available": NLP_AVAILABLE,
        "constraints": ["no_external_apis", "serverless"]
    }

@app.get("/health")
async def health():
    return {"status": "healthy", "nlp": NLP_AVAILABLE}

# Text processing endpoint
@app.post("/process/text")
async def process_text(text: str):
    """
    Process text content for repurposing.
    """
    if not text or len(text.strip()) == 0:
        raise HTTPException(status_code=400, detail="No text provided")
    
    word_count = len(text.split())
    
    # Use NLP if available, otherwise mock analysis
    if NLP_AVAILABLE:
        try:
            analysis = text_processor.analyze_text(text)
            return {
                "processed": True,
                "word_count": analysis.get("word_count", word_count),
                "sentence_count": analysis.get("sentence_count", 1),
                "estimated_reading_time_minutes": analysis.get("estimated_reading_time_minutes", 0.1),
                "topics": analysis.get("topics", ["content", "repurposing"]),
                "highlights": analysis.get("highlights", [text[:100] + "..." if len(text) > 100 else text]),
                "platform_suggestions": analysis.get("platform_suggestions", [
                    {"platform": "twitter", "snippets": 3, "reason": "Short, engaging highlights"},
                    {"platform": "linkedin", "snippets": 2, "reason": "Professional insights"}
                ]),
                "sentiment": analysis.get("sentiment", {
                    "compound": 0.0,
                    "positive": 0.0,
                    "neutral": 1.0,
                    "negative": 0.0,
                    "label": "neutral"
                })
            }
        except Exception as e:
            logging.error(f"NLP processing error: {e}")
            # Fall through to mock response
    
    # Mock response for demo or when NLP unavailable
    return {
        "processed": True,
        "word_count": word_count,
        "sentence_count": max(1, word_count // 10),
        "estimated_reading_time_minutes": round(word_count / 200, 1),
        "topics": ["content", "repurposing", "demo"],
        "highlights": [
            text[:100] + "..." if len(text) > 100 else text,
            "This is a sample highlight for demonstration."
        ],
        "platform_suggestions": [
            {"platform": "twitter", "snippets": 3, "reason": "Short, engaging highlights"},
            {"platform": "linkedin", "snippets": 2, "reason": "Professional insights"},
            {"platform": "tiktok", "snippets": 1, "reason": "Engaging content hooks"}
        ],
        "sentiment": {
            "compound": 0.1,
            "positive": 0.3,
            "neutral": 0.6,
            "negative": 0.1,
            "label": "neutral"
        }
    }

# Project endpoints (mock for serverless)
@app.post("/projects")
async def create_project(name: str):
    """Create a new project (mock for serverless)."""
    import uuid
    return {
        "project_id": str(uuid.uuid4()),
        "name": name,
        "status": "created",
        "message": "Project created (mock - no persistence in serverless)"
    }

@app.get("/projects")
async def list_projects():
    """List projects (mock for serverless)."""
    return {
        "projects": [
            {
                "id": "demo-1",
                "name": "Demo Project",
                "status": "completed",
                "created_at": "2026-03-15T00:00:00Z"
            }
        ]
    }

# File upload endpoint (mock)
@app.post("/upload")
async def upload_file(file: bytes = b""):
    """Upload a file (mock for serverless)."""
    return {
        "file_id": "mock-file-id",
        "filename": "uploaded_file.txt",
        "content_type": "text/plain",
        "message": "File upload simulated (serverless mock)"
    }

# Vercel serverless handler
from mangum import Mangum
handler = Mangum(app)

# For local testing
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)