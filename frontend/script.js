/**
 * Content Repurposing Suite - Frontend JavaScript
 * MVP v0.1 - Local processing only, no external APIs
 */

const API_BASE = ''; // Relative path for deployment (frontend and API on same domain)
let currentProjectId = null;

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const progressSection = document.getElementById('progressSection');
const progressBar = document.getElementById('progressBar');
const progressPercent = document.getElementById('progressPercent');
const urlInput = document.getElementById('urlInput');
const processUrlBtn = document.getElementById('processUrlBtn');
const resultsSection = document.getElementById('resultsSection');
const projectsList = document.getElementById('projectsList');
const newProjectBtn = document.getElementById('newProjectBtn');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    console.log('Content Repurposing Suite Frontend v0.1');
    checkBackendHealth();
    loadProjects();
    
    // Event Listeners
    uploadArea.addEventListener('click', () => fileInput.click());
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('drop', handleFileDrop);
    fileInput.addEventListener('change', handleFileSelect);
    processUrlBtn.addEventListener('click', processUrl);
    newProjectBtn.addEventListener('click', createNewProject);
});

// Backend Health Check
async function checkBackendHealth() {
    try {
        const response = await fetch(`${API_BASE}/api/health`);
        if (response.ok) {
            console.log('Backend is healthy');
        } else {
            console.warn('Backend may be unavailable');
        }
    } catch (error) {
        console.error('Cannot reach backend:', error);
        showNotification('Backend server is not running. Please start the backend server.', 'error');
    }
}

// File Handling
function handleDragOver(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.style.borderColor = '#3b82f6';
    uploadArea.style.backgroundColor = '#f8fafc';
}

function handleDragLeave(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.style.borderColor = '';
    uploadArea.style.backgroundColor = '';
}

function handleFileDrop(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.style.borderColor = '';
    uploadArea.style.backgroundColor = '';
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        processFiles(files);
    }
}

function handleFileSelect(e) {
    const files = e.target.files;
    if (files.length > 0) {
        processFiles(files);
    }
}

// Process Files
async function processFiles(files) {
    showProgress(10);
    
    // Create a new project if none exists
    if (!currentProjectId) {
        const projectName = `Project ${new Date().toLocaleDateString()}`;
        const project = await createProject(projectName);
        if (project) {
            currentProjectId = project.project_id;
            loadProjects(); // Refresh list
        }
    }
    
    // Upload each file
    for (let i = 0; i < files.length; i++) {
        const file = files[i];
        const progress = 10 + (i / files.length) * 70;
        showProgress(progress);
        
        await uploadFile(file);
    }
    
    // Process content
    showProgress(90);
    const result = await processContent();
    
    // Show results
    showProgress(100);
    setTimeout(() => {
        hideProgress();
        showResults(result);
        showNotification(`Processed ${files.length} file(s) successfully!`, 'success');
    }, 500);
}

// Upload file to backend
async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch(`${API_BASE}/api/upload`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error(`Upload failed: ${response.status}`);
        }
        
        const data = await response.json();
        console.log('File uploaded:', data);
        return data;
    } catch (error) {
        console.error('Upload error:', error);
        showNotification(`Failed to upload ${file.name}`, 'error');
        throw error;
    }
}

// Process content (text for now)
async function processContent() {
    try {
        // Use the new text processing endpoint
        const response = await fetch(`${API_BASE}/api/process/text`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: "This is sample content. In the full version, this would be extracted from uploaded files. This demonstrates the AI-powered content repurposing capabilities of the Content Repurposing Suite."
            })
        });
        
        if (!response.ok) {
            throw new Error(`Processing failed: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Ensure platform_suggestions has the expected structure
        if (data.platform_suggestions && Array.isArray(data.platform_suggestions)) {
            // Map to expected format if needed
            data.platform_suggestions = data.platform_suggestions.map(suggestion => ({
                platform: suggestion.platform,
                snippets: suggestion.snippets || 1,
                reason: suggestion.reason || "Content analysis"
            }));
        }
        
        return data;
    } catch (error) {
        console.error('Processing error:', error);
        // Return mock data matching new API structure
        return {
            processed: true,
            word_count: 42,
            sentence_count: 3,
            estimated_reading_time_minutes: 0.2,
            topics: ["content", "repurposing", "demo"],
            highlights: [
                "This demonstrates the AI-powered content repurposing capabilities",
                "Sample content for demonstration purposes"
            ],
            platform_suggestions: [
                { platform: "twitter", snippets: 3, reason: "Short, engaging highlights" },
                { platform: "linkedin", snippets: 2, reason: "Professional insights" },
                { platform: "tiktok", snippets: 1, reason: "Engaging content hooks" }
            ],
            sentiment: {
                compound: 0.5,
                positive: 0.6,
                neutral: 0.3,
                negative: 0.1,
                label: "positive"
            }
        };
    }
}

// Process URL
async function processUrl() {
    const url = urlInput.value.trim();
    if (!url) {
        showNotification('Please enter a URL', 'warning');
        return;
    }
    
    showProgress(30);
    
    // For MVP, just show mock processing
    setTimeout(() => {
        showProgress(100);
        setTimeout(() => {
            hideProgress();
            showNotification(`URL processing would be implemented for: ${url}`, 'info');
            urlInput.value = '';
        }, 500);
    }, 1500);
}

// Project Management
async function createNewProject() {
    const projectName = prompt('Enter project name:', `Project ${new Date().toLocaleDateString()}`);
    if (!projectName) return;
    
    const project = await createProject(projectName);
    if (project) {
        currentProjectId = project.project_id;
        loadProjects();
        showNotification(`Project "${projectName}" created`, 'success');
    }
}

async function createProject(name) {
    try {
        const response = await fetch(`${API_BASE}/api/projects?name=${encodeURIComponent(name)}`, {
            method: 'POST'
        });
        
        if (!response.ok) {
            throw new Error(`Project creation failed: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Project creation error:', error);
        showNotification('Failed to create project', 'error');
        return null;
    }
}

async function loadProjects() {
    try {
        const response = await fetch(`${API_BASE}/api/projects`);
        if (!response.ok) return;
        
        const data = await response.json();
        renderProjects(data.projects);
    } catch (error) {
        console.error('Failed to load projects:', error);
    }
}

function renderProjects(projects) {
    if (!projects || projects.length === 0) {
        projectsList.innerHTML = '<div class="text-gray-500 italic">No projects yet</div>';
        return;
    }
    
    projectsList.innerHTML = projects.map(project => `
        <div class="p-3 border rounded-lg hover:bg-gray-50 cursor-pointer ${project.id === currentProjectId ? 'bg-blue-50 border-blue-200' : ''}">
            <div class="flex justify-between items-center">
                <div>
                    <div class="font-medium">${project.name}</div>
                    <div class="text-sm text-gray-500">${formatDate(project.created_at)}</div>
                </div>
                <span class="status-badge ${project.status === 'completed' ? 'status-completed' : 'status-processing'}">
                    ${project.status}
                </span>
            </div>
        </div>
    `).join('');
}

// Results Display
function showResults(data) {
    resultsSection.classList.remove('hidden');
    
    const resultsContainer = resultsSection.querySelector('.grid');
    resultsContainer.innerHTML = '';
    
    if (data.platform_suggestions) {
        data.platform_suggestions.forEach(suggestion => {
            const platformCard = createPlatformCard(suggestion);
            resultsContainer.appendChild(platformCard);
        });
    }
}

function createPlatformCard(suggestion) {
    const card = document.createElement('div');
    card.className = 'platform-card';
    
    const platforms = {
        twitter: { name: 'Twitter / X', icon: '🐦', color: 'blue', desc: 'Thread generator' },
        linkedin: { name: 'LinkedIn', icon: '💼', color: 'blue-800', desc: 'Carousel posts' },
        tiktok: { name: 'TikTok/Reels', icon: '🎵', color: 'pink', desc: 'Short video clips' },
        instagram: { name: 'Instagram', icon: '📷', color: 'purple', desc: 'Grid posts' }
    };
    
    const platform = platforms[suggestion.platform] || { name: suggestion.platform, icon: '🔄', color: 'gray', desc: 'Content snippets' };
    
    card.innerHTML = `
        <div class="flex justify-between items-start mb-4">
            <div class="flex items-center">
                <div class="w-10 h-10 mr-3 text-2xl">${platform.icon}</div>
                <div>
                    <div class="font-bold text-lg">${platform.name}</div>
                    <div class="text-gray-600">${platform.desc}</div>
                </div>
            </div>
            <span class="px-3 py-1 bg-${platform.color}-100 text-${platform.color}-800 rounded-full font-medium">
                ${suggestion.snippets} snippets
            </span>
        </div>
        <div class="mb-4">
            <div class="text-sm text-gray-500 mb-2">Preview:</div>
            <div class="bg-gray-50 p-3 rounded-lg text-gray-700 italic">
                "This is a sample ${suggestion.platform} snippet. Real content would be generated here."
            </div>
        </div>
        <div class="flex space-x-3">
            <button class="flex-1 px-4 py-2 bg-${platform.color}-600 text-white rounded-lg hover:bg-${platform.color}-700 transition font-medium">
                Copy Text
            </button>
            <button class="flex-1 px-4 py-2 border border-${platform.color}-600 text-${platform.color}-600 rounded-lg hover:bg-${platform.color}-50 transition font-medium">
                Download Assets
            </button>
        </div>
    `;
    
    return card;
}

// UI Helpers
function showProgress(percent) {
    progressSection.classList.remove('hidden');
    progressBar.style.width = `${percent}%`;
    progressPercent.textContent = `${Math.round(percent)}%`;
}

function hideProgress() {
    progressSection.classList.add('hidden');
    progressBar.style.width = '0%';
    progressPercent.textContent = '0%';
}

function showNotification(message, type = 'info') {
    // Remove existing notification
    const existing = document.querySelector('.notification');
    if (existing) existing.remove();
    
    // Create notification
    const notification = document.createElement('div');
    notification.className = `notification fixed top-4 right-4 z-50 px-6 py-3 rounded-lg shadow-lg font-medium ${
        type === 'error' ? 'bg-red-100 text-red-800 border border-red-200' :
        type === 'success' ? 'bg-green-100 text-green-800 border border-green-200' :
        type === 'warning' ? 'bg-yellow-100 text-yellow-800 border border-yellow-200' :
        'bg-blue-100 text-blue-800 border border-blue-200'
    }`;
    
    notification.textContent = message;
    document.body.appendChild(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.opacity = '0';
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => notification.remove(), 300);
        }
    }, 5000);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

// Export for debugging
window.CRS = {
    API_BASE,
    currentProjectId,
    createProject,
    uploadFile,
    processContent,
    loadProjects
};