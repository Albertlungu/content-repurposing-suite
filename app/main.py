"""
Content Repurposing Suite - FastAPI Main Application
Zero external API costs, local processing only.
"""

import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse, HTMLResponse
import sqlite3
import json
from pathlib import Path

# Import routers
from app.routers import process

# Create data directory if it doesn't exist
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

# Initialize FastAPI app
app = FastAPI(
    title="Content Repurposing Suite",
    description="AI-powered content repurposing with zero external API costs",
    version="0.1.0"
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to actual frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(process.router)

# Database setup
DB_PATH = DATA_DIR / "projects.db"

def init_db():
    """Initialize SQLite database with required tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Projects table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Files table  
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id TEXT PRIMARY KEY,
            project_id TEXT,
            filename TEXT NOT NULL,
            file_type TEXT NOT NULL,
            file_size INTEGER,
            upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects (id)
        )
    """)
    
    conn.commit()
    conn.close()

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()
    print("Content Repurposing Suite backend started")

# Basic health check endpoint
@app.get("/")
async def root():
    return {
        "service": "Content Repurposing Suite",
        "version": "0.1.0",
        "status": "running",
        "features": ["text_processing", "file_upload", "project_management"],
        "constraints": ["no_external_apis", "local_processing_only"]
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

# Project management endpoints
@app.post("/api/projects")
async def create_project(name: str):
    """Create a new project."""
    import uuid
    project_id = str(uuid.uuid4())
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO projects (id, name) VALUES (?, ?)",
        (project_id, name)
    )
    conn.commit()
    conn.close()
    
    return {"project_id": project_id, "name": name, "status": "created"}

@app.get("/api/projects")
async def list_projects():
    """List all projects."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, status, created_at FROM projects ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    
    projects = []
    for row in rows:
        projects.append({
            "id": row[0],
            "name": row[1],
            "status": row[2],
            "created_at": row[3]
        })
    
    return {"projects": projects}

# File upload endpoint (simplified for MVP)
@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload a file for processing."""
    if not file:
        raise HTTPException(status_code=400, detail="No file provided")
    
    # For MVP, just save metadata
    import uuid
    file_id = str(uuid.uuid4())
    
    # In a real implementation, we would save the file to disk
    # For now, just return metadata
    return {
        "file_id": file_id,
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "File upload received (processing not implemented yet)"
    }

# Text processing endpoint now handled by process router
# @app.post("/api/process/text") - removed, using router instead

# Serve frontend static files (will be mounted later)
# app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)