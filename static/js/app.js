// Emotion Detection System JavaScript

class EmotionDetectorApp {
    constructor() {
        this.chart = null;
        this.emotionIcons = {
            'joy': 'fas fa-smile',
            'sadness': 'fas fa-frown',
            'anger': 'fas fa-angry',
            'fear': 'fas fa-surprise',
            'surprise': 'fas fa-grimace',
            'disgust': 'fas fa-sick'
        };
        
        this.emotionColors = {
            'joy': '#28a745',
            'sadness': '#007bff',
            'anger': '#dc3545',
            'fear': '#ffc107',
            'surprise': '#17a2b8',
            'disgust': '#6c757d'
        };
        
        this.init();
    }
    
    init() {
        this.setupEventListeners();
        this.setupExampleButtons();
    }
    
    setupEventListeners() {
        const form = document.getElementById('emotionForm');
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            this.detectEmotion();
        });
        
        // Auto-resize textarea
        const textarea = document.getElementById('textInput');
        textarea.addEventListener('input', () => {
            textarea.style.height = 'auto';
            textarea.style.height = textarea.scrollHeight + 'px';
        });
    }
    
    setupExampleButtons() {
        const exampleButtons = document.querySelectorAll('.example-btn');
        exampleButtons.forEach(button => {
            button.addEventListener('click', () => {
                const text = button.getAttribute('data-text');
                document.getElementById('textInput').value = text;
                this.detectEmotion();
            });
        });
    }
    
    async detectEmotion() {
        const textInput = document.getElementById('textInput');
        const text = textInput.value.trim();
        
        if (!text) {
            this.showError('Please enter some text to analyze.');
            return;
        }
        
        this.showLoading();
        
        try {
            const response = await fetch('/api/detect', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                this.displayResults(data);
            } else {
                this.showError(data.error || 'An error occurred while detecting emotions.');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showError('Network error. Please check your connection and try again.');
        }
    }
    
    showLoading() {
        this.hideAllSections();
        document.getElementById('loadingSpinner').classList.remove('d-none');
    }
    
    displayResults(data) {
        this.hideAllSections();
        
        // Update primary emotion
        const emotionIcon = document.getElementById('emotionIcon');
        const primaryEmotion = document.getElementById('primaryEmotion');
        const emotionDescription = document.getElementById('emotionDescription');
        const confidenceScore = document.getElementById('confidenceScore');
        
        emotionIcon.className = this.emotionIcons[data.emotion] || 'fas fa-question';
        primaryEmotion.textContent = data.emotion.charAt(0).toUpperCase() + data.emotion.slice(1);
        emotionDescription.textContent = data.description;
        confidenceScore.textContent = (data.confidence * 100).toFixed(1) + '%';
        
        // Update emotion breakdown
        this.updateEmotionBreakdown(data.all_emotions);
        
        // Update chart
        this.updateChart(data.all_emotions);
        
        // Show results
        document.getElementById('resultsContainer').classList.remove('d-none');
        document.getElementById('resultsContainer').classList.add('fade-in');
    }
    
    updateEmotionBreakdown(emotions) {
        const breakdownContainer = document.getElementById('emotionBreakdown');
        breakdownContainer.innerHTML = '';
        
        // Sort emotions by confidence score
        const sortedEmotions = Object.entries(emotions)
            .sort(([,a], [,b]) => b - a);
        
        sortedEmotions.forEach(([emotion, confidence]) => {
            const emotionDiv = document.createElement('div');
            emotionDiv.className = 'mb-3';
            
            const label = document.createElement('div');
            label.className = 'd-flex justify-content-between align-items-center mb-1';
            label.innerHTML = `
                <span class="emotion-${emotion}">
                    <i class="${this.emotionIcons[emotion]}"></i>
                    ${emotion.charAt(0).toUpperCase() + emotion.slice(1)}
                </span>
                <span class="badge bg-secondary">${(confidence * 100).toFixed(1)}%</span>
            `;
            
            const progressDiv = document.createElement('div');
            progressDiv.className = 'progress';
            progressDiv.innerHTML = `
                <div class="progress-bar progress-${emotion}" 
                     role="progressbar" 
                     style="width: ${confidence * 100}%"
                     aria-valuenow="${confidence * 100}" 
                     aria-valuemin="0" 
                     aria-valuemax="100">
                </div>
            `;
            
            emotionDiv.appendChild(label);
            emotionDiv.appendChild(progressDiv);
            breakdownContainer.appendChild(emotionDiv);
        });
    }
    
    updateChart(emotions) {
        const ctx = document.getElementById('emotionChart').getContext('2d');
        
        // Destroy existing chart if it exists
        if (this.chart) {
            this.chart.destroy();
        }
        
        const labels = Object.keys(emotions).map(emotion => 
            emotion.charAt(0).toUpperCase() + emotion.slice(1)
        );
        const data = Object.values(emotions);
        const colors = Object.keys(emotions).map(emotion => this.emotionColors[emotion]);
        
        this.chart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Confidence Score',
                    data: data,
                    backgroundColor: colors,
                    borderColor: colors,
                    borderWidth: 2,
                    borderRadius: 8,
                    borderSkipped: false,
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return context.parsed.y.toFixed(3);
                            }
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 1,
                        ticks: {
                            callback: function(value) {
                                return (value * 100).toFixed(0) + '%';
                            }
                        }
                    },
                    x: {
                        ticks: {
                            maxRotation: 45,
                            minRotation: 0
                        }
                    }
                },
                animation: {
                    duration: 1000,
                    easing: 'easeInOutQuart'
                }
            }
        });
    }
    
    showError(message) {
        this.hideAllSections();
        const errorContainer = document.getElementById('errorContainer');
        const errorMessage = document.getElementById('errorMessage');
        
        errorMessage.textContent = message;
        errorContainer.classList.remove('d-none');
        errorContainer.classList.add('fade-in');
    }
    
    hideAllSections() {
        document.getElementById('loadingSpinner').classList.add('d-none');
        document.getElementById('resultsContainer').classList.add('d-none');
        document.getElementById('errorContainer').classList.add('d-none');
        document.getElementById('initialState').classList.add('d-none');
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new EmotionDetectorApp();
});

// Add some utility functions
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        // Show a temporary success message
        const toast = document.createElement('div');
        toast.className = 'toast position-fixed top-0 end-0 m-3';
        toast.innerHTML = `
            <div class="toast-header">
                <strong class="me-auto">Success</strong>
                <button type="button" class="btn-close" data-bs-dismiss="toast"></button>
            </div>
            <div class="toast-body">
                Text copied to clipboard!
            </div>
        `;
        document.body.appendChild(toast);
        
        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();
        
        // Remove toast after it's hidden
        toast.addEventListener('hidden.bs.toast', () => {
            document.body.removeChild(toast);
        });
    });
}

// Add keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to submit form
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const form = document.getElementById('emotionForm');
        form.dispatchEvent(new Event('submit'));
    }
    
    // Escape to clear form
    if (e.key === 'Escape') {
        document.getElementById('textInput').value = '';
        document.getElementById('initialState').classList.remove('d-none');
        document.getElementById('resultsContainer').classList.add('d-none');
        document.getElementById('errorContainer').classList.add('d-none');
    }
});
