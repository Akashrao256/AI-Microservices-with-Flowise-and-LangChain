const API_BASE = window.location.origin;

// Tab Switching
function switchTab(tab) {
    // Hide all sections
    document.querySelectorAll('.service-section').forEach(section => {
        section.classList.add('hidden');
    });
    
    // Remove active class from all tabs
    document.querySelectorAll('[id^="tab-"]').forEach(tabBtn => {
        tabBtn.classList.remove('tab-active', 'text-purple-600');
        tabBtn.classList.add('text-gray-600');
    });
    
    // Show selected section and activate tab
    document.getElementById(`section-${tab}`).classList.remove('hidden');
    const activeTab = document.getElementById(`tab-${tab}`);
    activeTab.classList.add('tab-active', 'text-purple-600');
    activeTab.classList.remove('text-gray-600');
}

// Show/Hide Loading
function showLoading() {
    document.getElementById('loading-overlay').classList.remove('hidden');
}

function hideLoading() {
    document.getElementById('loading-overlay').classList.add('hidden');
}

// Show Toast Notification
function showToast(message, type = 'success') {
    const toast = document.createElement('div');
    toast.className = `fixed top-4 right-4 px-6 py-4 rounded-lg shadow-lg text-white z-50 ${
        type === 'success' ? 'bg-green-500' : 'bg-red-500'
    }`;
    toast.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'} mr-2"></i>
        ${message}
    `;
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// ============= SUMMARIZATION =============

async function summarizeText() {
    const text = document.getElementById('summarize-text').value;
    const summaryType = document.getElementById('summary-type').value;
    
    if (!text.trim()) {
        showToast('Please enter text to summarize', 'error');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE}/api/summarize`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                summary_type: summaryType
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('summarize-output').innerHTML = `
                <p class="text-gray-800 whitespace-pre-wrap">${data.summary}</p>
            `;
            
            // Show stats
            document.getElementById('summarize-stats').classList.remove('hidden');
            document.getElementById('stat-original').textContent = data.original_length;
            document.getElementById('stat-summary').textContent = data.summary_length;
            document.getElementById('stat-ratio').textContent = `${Math.round(data.compression_ratio * 100)}%`;
            
            showToast('Text summarized successfully!');
        } else {
            throw new Error(data.detail || 'Summarization failed');
        }
    } catch (error) {
        showToast(error.message, 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

// ============= DOCUMENT Q&A =============

async function addDocument() {
    const text = document.getElementById('qa-document').value;
    const collection = document.getElementById('qa-collection').value;
    
    if (!text.trim()) {
        showToast('Please enter document text', 'error');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE}/api/documents/add`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                collection_name: collection
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('qa-add-result').innerHTML = `
                <div class="p-4 bg-green-50 rounded-lg border-l-4 border-green-500">
                    <p class="font-semibold text-green-800">✓ Document Added</p>
                    <p class="text-sm text-green-700 mt-1">Collection: ${data.collection}</p>
                    <p class="text-sm text-green-700">Chunks: ${data.chunks_added}</p>
                </div>
            `;
            document.getElementById('qa-add-result').classList.remove('hidden');
            document.getElementById('qa-document').value = '';
            
            showToast('Document added successfully!');
        } else {
            throw new Error(data.detail || 'Failed to add document');
        }
    } catch (error) {
        showToast(error.message, 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

async function queryDocuments() {
    const question = document.getElementById('qa-question').value;
    const collection = document.getElementById('qa-query-collection').value;
    
    if (!question.trim()) {
        showToast('Please enter a question', 'error');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE}/api/documents/query`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                question: question,
                collection_name: collection,
                k: 3
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('qa-answer-text').textContent = data.answer;
            
            const sourcesHtml = data.sources.map((source, idx) => `
                <div class="p-3 bg-gray-50 rounded-lg border border-gray-200">
                    <p class="text-sm font-semibold text-gray-700">Source ${idx + 1}</p>
                    <p class="text-sm text-gray-600 mt-1">${source.content}</p>
                </div>
            `).join('');
            
            document.getElementById('qa-sources').innerHTML = sourcesHtml;
            document.getElementById('qa-answer').classList.remove('hidden');
            
            showToast('Answer generated!');
        } else {
            throw new Error(data.detail || 'Query failed');
        }
    } catch (error) {
        showToast(error.message, 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

// ============= LEARNING PATH =============

async function generateLearningPath() {
    const topic = document.getElementById('learning-topic').value;
    const level = document.getElementById('learning-level').value;
    const duration = parseInt(document.getElementById('learning-duration').value);
    const goalsText = document.getElementById('learning-goals').value;
    
    if (!topic.trim()) {
        showToast('Please enter a topic', 'error');
        return;
    }
    
    const goals = goalsText.trim() ? goalsText.split('\n').filter(g => g.trim()) : null;
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE}/api/learning-path/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                topic: topic,
                skill_level: level,
                duration_weeks: duration,
                goals: goals
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayLearningPath(data);
            showToast('Learning path generated!');
        } else {
            throw new Error(data.detail || 'Failed to generate learning path');
        }
    } catch (error) {
        showToast(error.message, 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

function displayLearningPath(data) {
    let html = '';
    
    // Metadata
    if (data.metadata) {
        html += `
            <div class="mb-6 p-4 bg-purple-50 rounded-lg border-l-4 border-purple-500">
                <h3 class="font-bold text-lg text-purple-900">${data.metadata.topic}</h3>
                <div class="mt-2 text-sm text-purple-700">
                    <span class="inline-block mr-4"><i class="fas fa-signal mr-1"></i>${data.metadata.skill_level}</span>
                    <span class="inline-block"><i class="fas fa-calendar mr-1"></i>${data.metadata.duration_weeks} weeks</span>
                </div>
            </div>
        `;
    }
    
    // Overview
    if (data.overview) {
        html += `
            <div class="mb-6">
                <h3 class="font-bold text-lg mb-2 text-gray-800"><i class="fas fa-info-circle text-blue-500 mr-2"></i>Overview</h3>
                <p class="text-gray-700">${data.overview}</p>
            </div>
        `;
    }
    
    // Prerequisites
    if (data.prerequisites && data.prerequisites.length > 0) {
        html += `
            <div class="mb-6">
                <h3 class="font-bold text-lg mb-2 text-gray-800"><i class="fas fa-list-check text-orange-500 mr-2"></i>Prerequisites</h3>
                <ul class="list-disc list-inside text-gray-700">
                    ${data.prerequisites.map(p => `<li>${p}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Weeks
    if (data.weeks && data.weeks.length > 0) {
        html += `<h3 class="font-bold text-lg mb-4 text-gray-800"><i class="fas fa-calendar-week text-green-500 mr-2"></i>Weekly Breakdown</h3>`;
        
        data.weeks.forEach(week => {
            html += `
                <div class="mb-4 p-4 bg-white border border-gray-200 rounded-lg">
                    <h4 class="font-bold text-purple-600">Week ${week.week}: ${week.title}</h4>
                    ${week.objectives ? `
                        <div class="mt-2">
                            <p class="text-sm font-semibold text-gray-700">Objectives:</p>
                            <ul class="list-disc list-inside text-sm text-gray-600">
                                ${week.objectives.map(o => `<li>${o}</li>`).join('')}
                            </ul>
                        </div>
                    ` : ''}
                    ${week.estimated_hours ? `
                        <p class="text-sm text-gray-500 mt-2"><i class="fas fa-clock mr-1"></i>${week.estimated_hours} hours</p>
                    ` : ''}
                </div>
            `;
        });
    }
    
    // Final Project
    if (data.final_project) {
        html += `
            <div class="mb-6 p-4 bg-yellow-50 rounded-lg border-l-4 border-yellow-500">
                <h3 class="font-bold text-lg mb-2 text-yellow-900"><i class="fas fa-trophy mr-2"></i>Final Project</h3>
                <p class="text-yellow-800">${data.final_project}</p>
            </div>
        `;
    }
    
    // Raw response fallback
    if (data.raw_response || data.note) {
        html += `
            <div class="p-4 bg-gray-50 rounded-lg">
                <pre class="whitespace-pre-wrap text-sm text-gray-700">${data.raw_response || JSON.stringify(data, null, 2)}</pre>
            </div>
        `;
    }
    
    document.getElementById('learning-output').innerHTML = html;
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    console.log('AI Microservices Platform loaded');
});
