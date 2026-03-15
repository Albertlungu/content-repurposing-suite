# Product Requirements Document (PRD)
## AI-Powered Content Repurposing Suite
**Version:** 1.0  
**Date:** 2026-03-15  
**Status:** Phase 2 - Blueprint (Pending Approval)

---

## 1. Product Overview

### Vision
Democratize content repurposing for creators and marketers by automating the transformation of long‑form content into engaging short‑form snippets—without requiring technical skills or expensive tools.

### Problem Statement
- **Time waste:** Creators spend 10–15 hours/week manually clipping, transcribing, and reformatting content.
- **Inconsistency:** Manual repurposing leads to uneven quality and missed opportunities.
- **Platform fragmentation:** Each social platform (TikTok, LinkedIn, Twitter, Instagram) demands different formats, captions, and aspect ratios.
- **Cost:** Existing tools charge $100+/month and still require manual oversight.

### Solution
A web‑based SaaS that:
1. **Ingests** long‑form content (blog posts, YouTube videos, podcasts, PDFs).
2. **Analyzes** it using local NLP/AI to extract key points, quotes, and highlights.
3. **Repurposes** automatically into platform‑optimized snippets (text, images, video clips).
4. **Exports** ready‑to‑post assets with scheduling suggestions.

### Key Differentiators
- **Zero external API costs:** Uses open‑source/local models only.
- **Fully autonomous:** From upload to export, no manual steps required.
- **Platform‑aware:** Outputs are tailored to each platform's best practices.
- **White‑label ready:** Agencies can rebrand the tool for their clients.

---

## 2. Target Users & Personas

### Persona 1: Solo Creator (Alex)
- **Role:** Full‑time YouTuber & podcaster.
- **Goals:** Grow audience, save time, maintain consistent posting schedule.
- **Pain points:** Overwhelmed by repurposing; can't afford expensive tools.
- **Use case:** Uploads a 60‑min podcast; gets 10 TikTok clips, 5 Twitter threads, 3 LinkedIn carousels.

### Persona 2: Social Media Agency (Bella)
- **Role:** Agency founder (5 employees).
- **Goals:** Scale client deliverables, improve margins, reduce manual work.
- **Pain points:** High labor costs, inconsistent quality across team members.
- **Use case:** Processes 20+ client videos monthly; needs white‑labeled exports and batch processing.

### Persona 3: Marketing Manager (Chris)
- **Role:** In‑house marketing at B2B SaaS (50 employees).
- **Goals:** Leverage existing content (webinars, whitepapers) for social engagement.
- **Pain points:** No dedicated social team; content sits unused.
- **Use case:** Uploads webinar recording; gets LinkedIn summary posts, Twitter takeaways, and email snippets.

---

## 3. Core Features (MVP)

### 3.1 Content Ingestion
- **Supported formats:**
  - Text: `.txt`, `.md`, `.docx`, copied URL (blog posts)
  - Video: `.mp4`, `.mov`, YouTube URL (via public API)
  - Audio: `.mp3`, `.wav`, podcast RSS
  - Documents: `.pdf`, `.pptx`
- **Upload methods:** Drag‑and‑drop, URL paste, file picker.
- **Batch upload:** Multiple files at once.

### 3.2 AI Analysis (Local/Open‑Source)
- **Transcription:** Whisper.cpp (local) for audio/video.
- **Key‑point extraction:** spaCy + custom heuristics (no paid API).
- **Sentiment/tone detection:** Rule‑based + VADER.
- **Quote highlighting:** Identifies memorable statements.
- **Topic tagging:** Automatic categorization.

### 3.3 Repurposing Engine
- **Platform templates:**
  - **TikTok/Reels:** 9:16 video clips (5–60s) with captions, trending sounds.
  - **Twitter/X:** Thread generator (5–10 tweets) with hooks.
  - **LinkedIn:** Carousel images (PDF → slides) with professional captions.
  - **Instagram:** Square/carousel posts with hashtag suggestions.
  - **Email newsletters:** Summary paragraphs with CTAs.
- **Custom rules:** Users can define own templates (e.g., "always include CTA," "use these hashtags").

### 3.4 Export & Delivery
- **Media exports:** `.mp4`, `.png`, `.jpg`, `.pdf`.
- **Text exports:** `.txt`, `.docx`, copied to clipboard.
- **Scheduling suggestions:** Best times to post per platform.
- **White‑labeling:** Agency‑level: custom logos, colors, fonts.

### 3.5 User Management
- **Tiers:** Free (1 project/month), Pro ($29/mo), Team ($99/mo), Agency ($299/mo).
- **Projects:** Organize content by campaign/client.
- **History:** View past repurposing jobs.

---

## 4. Technical Architecture

### 4.1 Tech Stack
- **Frontend:** HTML/CSS/JavaScript + Tailwind CSS (static, no framework).
- **Backend:** Python + FastAPI (lightweight, async‑ready).
- **Database:** SQLite (file‑based, zero setup).
- **NLP/ML:** 
  - `spaCy` (en_core_web_sm) for entity extraction, POS tagging.
  - `whisper.cpp` (local build) for transcription.
  - `VADER` for sentiment analysis.
  - `Pillow` + `moviepy` for image/video manipulation.
- **DevOps:** Pure local execution; deploy‑ready for Vercel/Netlify/Railway.

### 4.2 Data Flow
```
User Upload → File Detection → 
  ├─ Text → spaCy analysis → Template engine → Export
  ├─ Audio/Video → whisper.cpp → Text → (as above)
  └─ PDF/PPT → text extraction → (as above)
```

### 4.3 Directory Structure (in sandbox)
```
content‑repurposing‑suite/
├── app/
│   ├── main.py              # FastAPI entry
│   ├── routers/             # API endpoints
│   ├── services/            # Business logic
│   └── utils/               # Helpers
├── frontend/
│   ├── index.html           # Main UI
│   ├── styles.css           # Tailwind‑compiled
│   └── script.js            # Vanilla JS
├── models/                  # Local ML models
├── tests/                   # Unit/integration
└── requirements.txt         # Python dependencies
```

### 4.4 AI/ML Implementation (No Paid APIs)
- **All models run locally** (CPU‑only; ~2–5 secs per minute of audio).
- **Whisper.cpp:** Compiled binary included in repo (MIT license).
- **spaCy:** Small English model (`en_core_web_sm`) downloaded on first run.
- **Fallback:** If local processing fails, use rule‑based heuristics (e.g., extract first/last sentences, count keywords).

### 4.5 Constraints & Assumptions
- **No external API calls** (except public YouTube URL fetching).
- **No user authentication in MVP** (session‑based; no passwords).
- **All processing happens in‑memory**; files deleted after session.
- **CPU‑bound:** Will be slow on low‑end hardware; acceptable for MVP.

---

## 5. Go‑To‑Market Strategy

### 5.1 Launch Channels
- **Product Hunt:** Day‑1 launch with exclusive discount.
- **Twitter/X:** Thread showcasing before/after examples.
- **LinkedIn:** Target marketing managers with case studies.
- **Reddit:** r/socialmedia, r/marketing, r/Entrepreneur.
- **SEO:** Long‑tail keywords ("repurpose YouTube video to TikTok free").

### 5.2 Pricing & Packaging
| Tier       | Price   | Projects/month | Export formats | White‑label |
|------------|---------|----------------|----------------|-------------|
| **Free**   | $0      | 1              | Basic          | No          |
| **Pro**    | $29     | 10             | All            | No          |
| **Team**   | $99     | 50             | All            | Yes         |
| **Agency** | $299    | Unlimited      | All            | Yes + API   |

**Annual discount:** 20% off if paid yearly.

### 5.3 Marketing Assets (to create)
- Landing page (features, pricing, testimonials).
- Demo video (2‑min screen recording).
- Case‑study PDFs (before/after time savings).
- Social‑media kit (ready‑to‑post graphics).
- Email sequence (welcome, onboarding, upsell).

### 5.4 KPIs & Success Metrics
- **Month 1:** 100 sign‑ups, 10% conversion to paid.
- **Month 3:** $1k MRR, 50% retention.
- **Month 6:** $5k MRR, expand to 3 new platform templates.
- **Year 1:** $50k MRR, launch affiliate program.

---

## 6. Development Roadmap

### Phase 1: MVP (4 weeks)
- Basic text ingestion & repurposing (Twitter threads only).
- Local NLP with spaCy.
- Minimal UI (upload, process, download).

### Phase 2: Multimedia (3 weeks)
- Audio/video support (whisper.cpp integration).
- TikTok/Reels video clipping.
- Enhanced UI with previews.

### Phase 3: Platform Expansion (2 weeks)
- LinkedIn carousels, Instagram grids.
- Scheduling suggestions.
- User accounts (SQLite).

### Phase 4: Polish & Launch (1 week)
- White‑labeling for agencies.
- Performance optimizations.
- Landing page + marketing copy.

---

## 7. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Local ML too slow | High | Offer "quick mode" (rule‑based) and "quality mode" (ML). |
| Whisper.cpp size (~500MB) | Medium | Download on‑demand; offer cloud‑only tier later. |
| No network effects | Medium | Focus on agencies (high‑value, sticky). |
| Competition (Descript, etc.) | Low | Price advantage ($0 vs $30+/month). |

---

## 8. Approval Checklist
- [ ] Albert approves this PRD.
- [ ] Albert approves the tech stack (Python/FastAPI, Tailwind, SQLite, local ML).
- [ ] Albert confirms no paid APIs will be used.
- [ ] Albert agrees to proceed to Phase 3 (Autonomous Development).

---

**Next Step:** Await approval, then begin Phase 3 (coding).