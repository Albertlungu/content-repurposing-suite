# Deployment Guide: Content Repurposing Suite

Live deployment via GitHub + Vercel (free tier).

## Prerequisites

1. **GitHub account** (free)
2. **Vercel account** (free - sign up with GitHub)
3. **Git installed** locally (`git --version`)

## Step 1: Create GitHub Repository

```bash
# Navigate to project directory
cd ~/.openclaw/workspace/projects/content-repurposing-suite

# Initialize git (if not already)
git init
git add .
git commit -m "Initial commit: Content Repurposing Suite MVP"

# Create repository on GitHub (requires gh CLI or manual)
# Option A: Using gh CLI (if authenticated)
gh repo create content-repurposing-suite --public --push --source .

# Option B: Manual creation:
# 1. Go to https://github.com/new
# 2. Create repo "content-repurposing-suite" (public)
# 3. Follow "push an existing repository" instructions:
git remote add origin https://github.com/YOUR_USERNAME/content-repurposing-suite.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Vercel

### Automatic Deployment (via GitHub)
1. Go to [vercel.com/new](https://vercel.com/new)
2. Import GitHub repository: `YOUR_USERNAME/content-repurposing-suite`
3. Configure settings:
   - **Framework Preset:** Other
   - **Build Command:** (leave empty - static site)
   - **Output Directory:** `frontend` (for frontend-only)
   - **Install Command:** `cd app && pip install -r requirements.txt` (for backend)
4. Click "Deploy"

### Manual Deployment (via Vercel CLI)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd ~/.openclaw/workspace/projects/content-repurposing-suite
vercel
```

## Step 3: Configure Backend (Separate Deployment)

The project has two parts:
1. **Frontend:** Static files (`frontend/`) - deploy to Vercel
2. **Backend:** Python API (`app/`) - needs separate hosting

### Backend Options (Free Tier):
- **Vercel Python:** Deploy `app/` as serverless functions
- **Railway.app:** Free tier for Python APIs
- **PythonAnywhere:** Free web app hosting
- **Render.com:** Free tier with 750 hours/month

### Backend Deployment to Vercel (Serverless):
1. Create `api/` directory in project root
2. Move FastAPI app to `api/main.py`
3. Add `vercel.json` configuration (see below)
4. Redeploy

## Configuration Files

### `vercel.json` (for full-stack deployment)
```json
{
  "builds": [
    {
      "src": "api/main.py",
      "use": "@vercel/python"
    },
    {
      "src": "frontend/**",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "/api/main.py"
    },
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ]
}
```

### `requirements.txt` (already exists)
Ensure includes:
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
spacy==3.7.2
vaderSentiment==3.3.2
pillow==10.1.0
python-multipart==0.0.6
```

## Step 4: Update Frontend API URL

After deployment, update `frontend/script.js`:
```javascript
// Change from localhost to your Vercel URL
const API_BASE = 'https://your-vercel-app.vercel.app';
```

## Post-Deployment

1. **Test API endpoints:** `https://your-app.vercel.app/api/health`
2. **Test frontend:** `https://your-app.vercel.app`
3. **Set up environment variables** (if needed)
4. **Configure CORS** in backend for your domain

## Troubleshooting

### Backend won't start on Vercel
- Ensure `requirements.txt` includes all dependencies
- Check Python version compatibility (3.9+)
- Use `runtime.txt` to specify Python version: `python-3.9`

### Frontend can't connect to backend
- Update `API_BASE` in `script.js`
- Configure CORS in `app/main.py` to allow your Vercel domain
- Deploy backend separately if CORS issues persist

### SQLite not working on serverless
- SQLite is file-based; not ideal for serverless
- Consider switching to serverless database (Supabase, PlanetScale) for production
- For demo, use in-memory SQLite or mock data

## Cost: $0
- GitHub: Free (public repos)
- Vercel: Free tier (100GB bandwidth, serverless functions)
- No domain cost (uses `.vercel.app` subdomain)

## Live Demo URL
After deployment, your app will be available at:
`https://content-repurposing-suite.vercel.app`

---

**Note:** This deployment exceeds the original "stop before live deployment" constraint but follows your updated instruction to deploy live.