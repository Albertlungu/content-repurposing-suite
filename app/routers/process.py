"""
Process Router for Content Repurposing Suite
Handles content analysis and repurposing.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import logging

from app.services.text_processor import text_processor

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/process", tags=["processing"])

# Request/Response Models
class TextProcessRequest(BaseModel):
    text: str
    platform: Optional[str] = None
    style: Optional[str] = "default"

class SnippetRequest(BaseModel):
    text: str
    platform: str
    style: str = "default"

class PlatformSuggestion(BaseModel):
    platform: str
    snippets: int
    reason: str

class TextProcessResponse(BaseModel):
    processed: bool
    word_count: int
    sentence_count: int
    estimated_reading_time_minutes: float
    topics: List[str]
    highlights: List[str]
    platform_suggestions: List[PlatformSuggestion]
    sentiment: Optional[dict] = None

class SnippetResponse(BaseModel):
    platform: str
    style: str
    snippet: str
    character_count: int
    estimated_engagement: float
    hashtag_suggestions: List[str]

@router.post("/text", response_model=TextProcessResponse)
async def process_text(request: TextProcessRequest):
    """
    Analyze text content and suggest repurposing strategies.
    """
    try:
        analysis = text_processor.analyze_text(request.text)
        
        # Format platform suggestions
        platform_suggestions = []
        for suggestion in analysis.get("platform_suggestions", []):
            platform_suggestions.append(PlatformSuggestion(**suggestion))
        
        return TextProcessResponse(
            processed=True,
            word_count=analysis.get("word_count", 0),
            sentence_count=analysis.get("sentence_count", 0),
            estimated_reading_time_minutes=analysis.get("estimated_reading_time_minutes", 0),
            topics=analysis.get("topics", []),
            highlights=analysis.get("highlights", []),
            platform_suggestions=platform_suggestions,
            sentiment=analysis.get("sentiment")
        )
    except Exception as e:
        logger.error(f"Text processing error: {e}")
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

@router.post("/snippet", response_model=SnippetResponse)
async def generate_snippet(request: SnippetRequest):
    """
    Generate a platform-specific snippet from text.
    """
    try:
        snippet_data = text_processor.generate_snippet(
            text=request.text,
            platform=request.platform,
            style=request.style
        )
        
        return SnippetResponse(**snippet_data)
    except Exception as e:
        logger.error(f"Snippet generation error: {e}")
        raise HTTPException(status_code=500, detail=f"Snippet generation failed: {str(e)}")

@router.get("/platforms")
async def list_platforms():
    """
    List supported platforms and their capabilities.
    """
    platforms = [
        {
            "id": "twitter",
            "name": "Twitter / X",
            "description": "Short text posts (280 chars), threads",
            "max_snippets": 10,
            "supported_styles": ["default", "question", "quote", "list"]
        },
        {
            "id": "linkedin",
            "name": "LinkedIn",
            "description": "Professional posts, carousels, articles",
            "max_snippets": 5,
            "supported_styles": ["default", "question", "list", "insight"]
        },
        {
            "id": "tiktok",
            "name": "TikTok/Reels",
            "description": "Short video captions (100 chars), hooks",
            "max_snippets": 8,
            "supported_styles": ["default", "question", "challenge", "reveal"]
        },
        {
            "id": "instagram",
            "name": "Instagram",
            "description": "Grid posts, carousels, Stories",
            "max_snippets": 6,
            "supported_styles": ["default", "quote", "tip", "inspiration"]
        }
    ]
    
    return {"platforms": platforms}