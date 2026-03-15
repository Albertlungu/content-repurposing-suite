#!/bin/bash
# Deployment script for Content Repurposing Suite
# Deploys to GitHub and Vercel (free tier)

set -e  # Exit on error

echo "🚀 Content Repurposing Suite Deployment"
echo "======================================"

# Check prerequisites
command -v git >/dev/null 2>&1 || { echo "Git is required but not installed. Aborting." >&2; exit 1; }
command -v node >/dev/null 2>&1 || { echo "Node.js is required for Vercel CLI. Aborting." >&2; exit 1; }

# Check if in correct directory
if [ ! -f "vercel.json" ]; then
    echo "Error: Run this script from the project root directory."
    echo "Current directory: $(pwd)"
    exit 1
fi

# Step 1: Initialize git repository
echo ""
echo "1️⃣ Initializing Git repository..."
if [ ! -d ".git" ]; then
    git init
    git add .
    git commit -m "Initial commit: Content Repurposing Suite MVP"
    echo "✅ Git repository initialized"
else
    echo "⚠️ Git repository already exists"
fi

# Step 2: Create GitHub repository
echo ""
echo "2️⃣ Creating GitHub repository..."
echo "   Note: You need a GitHub account and 'gh' CLI installed"
echo "   If 'gh' is not installed, you can create the repo manually:"
echo "   - Go to https://github.com/new"
echo "   - Create repository 'content-repurposing-suite' (public)"
echo "   - Follow the instructions to push existing repository"
echo ""
read -p "   Do you have 'gh' CLI installed and authenticated? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    gh repo create content-repurposing-suite --public --push --source . || {
        echo "⚠️ Failed to create GitHub repo with 'gh'. Please create manually."
    }
else
    echo "⚠️ Please create GitHub repository manually and push:"
    echo "   git remote add origin https://github.com/YOUR_USERNAME/content-repurposing-suite.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
fi

# Step 3: Deploy to Vercel
echo ""
echo "3️⃣ Deploying to Vercel..."
echo "   You need a Vercel account (free)"
echo ""
echo "   Option A: Automatic deployment via GitHub:"
echo "   - Go to https://vercel.com/new"
echo "   - Import GitHub repository: content-repurposing-suite"
echo "   - Configure: Framework Preset = Other, Output Directory = frontend"
echo "   - Click Deploy"
echo ""
echo "   Option B: Using Vercel CLI:"
read -p "   Install Vercel CLI and deploy now? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    npm i -g vercel
    vercel --prod
else
    echo "⚠️ Please deploy manually via Vercel dashboard"
fi

echo ""
echo "======================================"
echo "🎉 Deployment instructions complete!"
echo ""
echo "Next steps after deployment:"
echo "1. Update frontend/script.js API_BASE to your Vercel URL"
echo "2. Test API endpoints at https://your-app.vercel.app/api/health"
echo "3. Share your live demo link!"
echo ""
echo "For detailed instructions, see DEPLOYMENT.md"
echo "======================================"