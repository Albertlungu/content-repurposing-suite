# Content Repurposing Suite

AI-powered tool for repurposing long-form content into short-form snippets for social media and other platforms.

## Project Status
**Phase:** 3 (Autonomous Development - MVP Built)  
**Budget:** $0 (No external APIs, no paid services)  
**Status:** Local MVP complete + Vercel deployment configured

## Features (MVP v0.1)

### Backend (Python/FastAPI)
- **Text Analysis:** Local NLP using spaCy + VADER (fallback heuristics)
- **Platform Suggestions:** Automatically suggests Twitter, LinkedIn, TikTok, Instagram
- **Snippet Generation:** Platform-specific formatting
- **Project Management:** SQLite database for projects/files
- **File Upload:** Basic endpoint (metadata only in MVP)

### Frontend (HTML/JS/Tailwind)
- **Upload Interface:** Drag & drop, URL input
- **Real-time Processing:** Progress indicators
- **Results Display:** Platform cards with previews
- **Project Dashboard:** Recent projects list
- **Responsive Design:** Works on mobile/desktop

### Constraints Met
- ✅ **$0 budget:** No external APIs, no paid services
- ✅ **No crypto/dropshipping:** Content marketing tool
- ✅ **Fully autonomous:** All code written within sandbox
- ✅ **Deployment-ready:** Local codebase complete

## Quick Start

### 1. Install Dependencies
```bash
cd projects/content-repurposing-suite
pip install -r requirements.txt
# Install spaCy model (optional)
python -m spacy download en_core_web_sm
```

### 2. Run Backend
```bash
cd app
python main.py
```
Server starts at `http://localhost:8000`

### 3. Open Frontend
Open `frontend/index.html` in browser or serve via backend (uncomment static mount in main.py).

### 4. Test API
```bash
# Health check
curl http://localhost:8000/health

# Create project
curl -X POST "http://localhost:8000/api/projects?name=TestProject"

# Process text
curl -X POST http://localhost:8000/api/process/text \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a test article about AI content repurposing."}'
```

## Project Structure
```
content-repurposing-suite/
├── app/                    # FastAPI backend
│   ├── main.py            # Server entry point
│   ├── routers/           # API endpoints
│   ├── services/          # Business logic (NLP, processing)
│   ├── models/            # Data models
│   └── utils/             # Helpers
├── frontend/              # Static frontend
│   ├── index.html         # Main interface
│   ├── styles.css         # Custom CSS
│   └── script.js          # Frontend logic
├── data/                  # SQLite database & uploads
├── tests/                 # Test suite
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Technical Details

### NLP Stack (Local Only)
- **spaCy:** Entity extraction, POS tagging (en_core_web_sm)
- **VADER:** Sentiment analysis
- **Fallback:** Rule-based heuristics if models unavailable
- **No external API calls:** All processing on-device

### Database
- **SQLite:** File-based, zero configuration
- **Tables:** projects, files
- **No authentication:** Session-based for MVP

### Frontend
- **Vanilla JS:** No framework dependencies
- **Tailwind CSS:** Via CDN for prototyping
- **Responsive:** Mobile-first design

## Next Steps (If Project Continues)

### Phase 3.5 (Enhancements)
1. **File Processing:** Actual file upload/storage
2. **Audio/Video:** whisper.cpp integration for transcription
3. **Media Generation:** Pillow/moviepy for image/video creation
4. **Export:** Downloadable assets (PDF, images, video clips)

### Phase 4 (Polish)
1. **Authentication:** User accounts
2. **White-labeling:** Agency customization
3. **Scheduling:** Social media calendar integration
4. **Analytics:** Performance tracking

## Business Model
**Tiered SaaS:**
- Free: 1 project/month
- Pro ($29/mo): 10 projects/month
- Team ($99/mo): 50 projects/month + white-label
- Agency ($299/mo): Unlimited + API access

**Target Market:** Social media agencies, content creators, marketing departments

## Development Notes
- Built entirely within OpenClaw sandbox
- Zero external dependencies (beyond open-source libraries)
- All code written by PAT (DeepSeek-powered Technical Co-Founder)
- MVP completed in Phase 3 as per requirements

## Live Deployment (Vercel)

The project is now configured for **free live deployment** on Vercel + GitHub:

### Deployment Files Added
- `vercel.json` - Vercel configuration for full-stack deployment
- `api/index.py` - Serverless FastAPI backend for Vercel
- `api/requirements.txt` - Python dependencies for serverless
- `deploy.sh` - Automated deployment script
- `DEPLOYMENT.md` - Detailed deployment guide

### One-Command Deployment (Linux/macOS)
```bash
cd projects/content-repurposing-suite
chmod +x deploy.sh
./deploy.sh
```

### Manual Deployment Steps
1. **Create GitHub repository** (public, free)
2. **Push code** to GitHub
3. **Import to Vercel** (vercel.com/new)
4. **Deploy** (free tier, no credit card required)

### Live Demo URL
After deployment, your app will be available at:
`https://content-repurposing-suite.vercel.app`

### Cost: $0
- GitHub: Free public repos
- Vercel: Free tier (100GB bandwidth, serverless functions)
- No domain cost (uses `.vercel.app` subdomain)

## License
MIT (for demonstration purposes)