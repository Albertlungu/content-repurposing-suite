# Project Structure (To Be Created)

```
content-repurposing-suite/
├── app/                          # Backend FastAPI application
│   ├── __init__.py
│   ├── main.py                   # FastAPI entry point
│   ├── routers/                  # API endpoints
│   │   ├── __init__.py
│   │   ├── upload.py            # File upload handling
│   │   ├── process.py           # Content processing
│   │   └── export.py            # Export generation
│   ├── services/                 # Business logic
│   │   ├── __init__.py
│   │   ├── text_processor.py    # NLP/text analysis
│   │   ├── media_processor.py   # Audio/video handling
│   │   └── template_engine.py   # Platform templates
│   ├── models/                  # Data models
│   │   ├── __init__.py
│   │   ├── project.py           # Project data model
│   │   └── user.py              # User/session model
│   └── utils/                   # Utilities
│       ├── __init__.py
│       ├── file_helpers.py      # File operations
│       └── ml_helpers.py        # ML model loading
├── frontend/                    # Static frontend
│   ├── index.html              # Main application
│   ├── styles.css              # Tailwind-compiled CSS
│   ├── script.js               # Vanilla JS for UI
│   └── assets/                 # Images, icons
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── test_upload.py
│   └── test_processor.py
├── models/                     # Local ML models (if any)
│   └── README.md              # Model download instructions
├── data/                       # Example/test data
├── requirements.txt           # Python dependencies
├── Procfile                   # For deployment (optional)
├── README.md                  # Project documentation
└── .env.example               # Environment variables template
```

## Initial Files to Create (Phase 3)
1. `requirements.txt` - Python dependencies
2. `app/main.py` - Basic FastAPI server
3. `frontend/index.html` - Basic UI with upload form
4. `app/services/text_processor.py` - Simple NLP with spaCy/VADER

## Dependencies (requirements.txt draft)
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
spacy==3.7.2
vaderSentiment==3.3.2
pillow==10.1.0
python-multipart==0.0.6
sqlite3
```

Note: whisper.cpp would be added later as optional component.