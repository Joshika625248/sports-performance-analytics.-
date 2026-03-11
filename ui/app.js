document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('video-upload');
    const loadingState = document.getElementById('loading-state');
    const videoContainer = document.getElementById('video-container');
    const repCountEl = document.getElementById('rep-count');
    const formScoreEl = document.getElementById('form-score');
    const formProgressEl = document.getElementById('form-progress');
    const feedbackEl = document.getElementById('ai-feedback');

    // Make sure API server is running on localhost:8000
    const API_URL = 'http://127.0.0.1:8000/analyze';

    fileInput.addEventListener('change', async (event) => {
        const file = event.target.files[0];
        if (!file) return;

        // UI updates for loading
        loadingState.classList.remove('hidden');
        videoContainer.classList.add('hidden');
        
        // Reset metrics
        repCountEl.innerText = '--';
        formScoreEl.innerText = '--';
        formProgressEl.style.width = '0%';
        feedbackEl.innerText = 'Analyzing...';

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                 throw new Error(`Server responded with ${response.status}`);
            }

            const data = await response.json();
            
            // Hide loading
            loadingState.classList.add('hidden');
            videoContainer.classList.remove('hidden');

            if(data.status === 'success') {
                const metrics = data.metrics;
                
                // Animate counts
                animateValue(repCountEl, 0, metrics.reps || 0, 1000);
                
                const score = metrics.form_score || 0;
                animateValue(formScoreEl, 0, score, 1000);
                
                // Update progress bar
                setTimeout(() => {
                    formProgressEl.style.width = `${score}%`;
                    if (score < 60) {
                        formProgressEl.className = "bg-gradient-to-r from-red-400 to-rose-500 h-2.5 rounded-full duration-1000 ease-out";
                    } else if (score < 85) {
                        formProgressEl.className = "bg-gradient-to-r from-yellow-400 to-amber-500 h-2.5 rounded-full duration-1000 ease-out";
                    } else {
                        formProgressEl.className = "bg-gradient-to-r from-green-400 to-emerald-500 h-2.5 rounded-full duration-1000 ease-out";
                    }
                }, 100);

                feedbackEl.innerHTML = `<span class="text-white">${metrics.feedback || "Good Form"}</span>`;
                
                document.getElementById('video-placeholder').innerText = 
                    `Analysis Complete. Output saved to: ${data.processed_video_path}`;
            }

        } catch (error) {
            console.error('Error uploading video:', error);
            loadingState.classList.add('hidden');
            feedbackEl.innerText = 'Analysis failed. Make sure the backend server is running on port 8000.';
            feedbackEl.classList.add('text-red-400');
        }
    });

    // Simple counter animation
    function animateValue(obj, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            obj.innerHTML = Math.floor(progress * (end - start) + start);
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }
});
