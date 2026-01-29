// Music Recommender App JavaScript

class MusicRecommender {
    constructor() {
        this.seedTracks = new Set();
        this.init();
    }

    init() {
        this.setupTabs();
        this.setupSearch();
        this.setupRecommendations();
        this.setupMood();
        this.setupPlaylist();
        this.loadPreferences();
    }

    // Tab Management
    setupTabs() {
        const tabBtns = document.querySelectorAll('.tab-btn');
        const tabContents = document.querySelectorAll('.tab-content');

        tabBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                const tabName = btn.dataset.tab;

                tabBtns.forEach(b => b.classList.remove('active'));
                tabContents.forEach(c => c.classList.remove('active'));

                btn.classList.add('active');
                document.getElementById(tabName).classList.add('active');

                // Load data when switching to preferences tab
                if (tabName === 'preferences') {
                    this.loadPreferences();
                }
            });
        });
    }

    // Search Functionality
    setupSearch() {
        const searchBtn = document.getElementById('search-btn');
        const searchInput = document.getElementById('search-input');

        const performSearch = () => {
            const query = searchInput.value.trim();
            if (query) {
                this.searchTracks(query);
            }
        };

        searchBtn.addEventListener('click', performSearch);
        searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
    }

    async searchTracks(query) {
        const resultsDiv = document.getElementById('search-results');
        resultsDiv.innerHTML = '<div class="loading">Searching</div>';

        try {
            const response = await fetch(`/search?q=${encodeURIComponent(query)}`);
            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            this.displayTracks(data.tracks, resultsDiv, true);
        } catch (error) {
            this.showNotification('Search failed: ' + error.message, 'error');
            resultsDiv.innerHTML = '';
        }
    }

    // Display Tracks
    displayTracks(tracks, container, showRating = false) {
        if (!tracks || tracks.length === 0) {
            container.innerHTML = '<p class="hint">No tracks found</p>';
            return;
        }

        container.innerHTML = tracks.map(track => `
            <div class="track-card" data-track-id="${track.id}">
                <img src="${track.image_url || 'https://via.placeholder.com/300'}" 
                     alt="${track.name}" class="track-image">
                <div class="track-info">
                    <div class="track-name">${track.name}</div>
                    <div class="track-artists">${track.artists.join(', ')}</div>
                </div>
                ${showRating ? `
                    <div class="track-actions">
                        <div class="rating-buttons">
                            <button class="rating-btn" data-rating="1.0" title="Love it">❤️</button>
                            <button class="rating-btn" data-rating="0.7" title="Like it">👍</button>
                            <button class="rating-btn" data-rating="0.3" title="Meh">😐</button>
                            <button class="rating-btn" data-rating="0.0" title="Dislike">👎</button>
                        </div>
                    </div>
                ` : ''}
            </div>
        `).join('');

        // Add event listeners
        container.querySelectorAll('.track-card').forEach(card => {
            const trackId = card.dataset.trackId;
            const track = tracks.find(t => t.id === trackId);

            // Click on card for details
            card.querySelector('.track-image, .track-info').addEventListener('click', () => {
                this.showTrackDetails(track);
            });

            // Rating buttons
            if (showRating) {
                card.querySelectorAll('.rating-btn').forEach(btn => {
                    btn.addEventListener('click', (e) => {
                        e.stopPropagation();
                        const rating = parseFloat(btn.dataset.rating);
                        this.rateTrack(trackId, rating);
                        
                        // Visual feedback
                        card.querySelectorAll('.rating-btn').forEach(b => b.classList.remove('loved', 'liked', 'disliked'));
                        if (rating >= 0.8) btn.classList.add('loved');
                        else if (rating >= 0.5) btn.classList.add('liked');
                        else btn.classList.add('disliked');
                    });
                });
            }
        });
    }

    async rateTrack(trackId, rating) {
        try {
            const response = await fetch('/rate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ track_id: trackId, rating: rating })
            });

            if (response.ok) {
                const message = rating >= 0.7 ? 'Added to liked songs!' : 'Rating saved!';
                this.showNotification(message);
                
                // Add to seed tracks if loved
                if (rating >= 0.8) {
                    this.addSeedTrack(trackId);
                }
            }
        } catch (error) {
            this.showNotification('Failed to save rating', 'error');
        }
    }

    // Recommendations
    setupRecommendations() {
        document.querySelectorAll('.method-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const method = btn.dataset.method;
                this.getRecommendations(method);
            });
        });
    }

    async getRecommendations(method) {
        const resultsDiv = document.getElementById('recommendation-results');
        resultsDiv.innerHTML = '<div class="loading">Generating recommendations</div>';

        try {
            const response = await fetch(`/recommend/${method}?n=15`);
            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            this.displayTracks(data.tracks, resultsDiv, true);
        } catch (error) {
            this.showNotification('Failed to get recommendations: ' + error.message, 'error');
            resultsDiv.innerHTML = '<p class="hint">Please rate some tracks first to get personalized recommendations!</p>';
        }
    }

    // Mood-based Recommendations
    setupMood() {
        document.querySelectorAll('.mood-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const mood = btn.dataset.mood;
                this.getMoodRecommendations(mood);
            });
        });
    }

    async getMoodRecommendations(mood) {
        const resultsDiv = document.getElementById('mood-results');
        resultsDiv.innerHTML = '<div class="loading">Finding ' + mood + ' music</div>';

        try {
            const response = await fetch(`/recommend/mood/${mood}?n=15`);
            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            this.displayTracks(data.tracks, resultsDiv, true);
        } catch (error) {
            this.showNotification('Failed to get mood recommendations: ' + error.message, 'error');
            resultsDiv.innerHTML = '<p class="hint">No tracks found for this mood. Try rating some tracks first!</p>';
        }
    }

    // Playlist Generation
    setupPlaylist() {
        const generateBtn = document.getElementById('generate-playlist-btn');
        generateBtn.addEventListener('click', () => {
            this.generatePlaylist();
        });
    }

    addSeedTrack(trackId) {
        if (this.seedTracks.size >= 5) {
            this.showNotification('Maximum 5 seed tracks allowed', 'error');
            return;
        }

        this.seedTracks.add(trackId);
        this.updateSeedTracksDisplay();
    }

    removeSeedTrack(trackId) {
        this.seedTracks.delete(trackId);
        this.updateSeedTracksDisplay();
    }

    updateSeedTracksDisplay() {
        const container = document.getElementById('seed-tracks-list');
        const generateBtn = document.getElementById('generate-playlist-btn');

        if (this.seedTracks.size === 0) {
            container.innerHTML = '';
            generateBtn.disabled = true;
        } else {
            container.innerHTML = Array.from(this.seedTracks).map(id => `
                <div class="seed-track">
                    <span>Track ${id.substring(0, 8)}...</span>
                    <span class="remove" data-track-id="${id}">✕</span>
                </div>
            `).join('');

            generateBtn.disabled = false;

            // Add remove listeners
            container.querySelectorAll('.remove').forEach(btn => {
                btn.addEventListener('click', () => {
                    this.removeSeedTrack(btn.dataset.trackId);
                });
            });
        }
    }

    async generatePlaylist() {
        const resultsDiv = document.getElementById('playlist-results');
        resultsDiv.innerHTML = '<div class="loading">Generating playlist</div>';

        try {
            const response = await fetch('/playlist/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    seed_tracks: Array.from(this.seedTracks),
                    length: 20
                })
            });

            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            this.displayTracks(data.tracks, resultsDiv, false);
            this.showNotification('Playlist generated successfully!');
        } catch (error) {
            this.showNotification('Failed to generate playlist: ' + error.message, 'error');
            resultsDiv.innerHTML = '';
        }
    }

    // User Preferences
    async loadPreferences() {
        const statsDiv = document.getElementById('preferences-stats');
        const tracksDiv = document.getElementById('liked-tracks');

        try {
            const response = await fetch('/user/preferences');
            const data = await response.json();

            // Display stats
            statsDiv.innerHTML = `
                <div class="stat-card">
                    <div class="stat-value">${data.preferences.length}</div>
                    <div class="stat-label">Liked Songs</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">${data.history_count}</div>
                    <div class="stat-label">Listening History</div>
                </div>
            `;

            // Display liked tracks
            this.displayTracks(data.preferences, tracksDiv, false);
        } catch (error) {
            this.showNotification('Failed to load preferences', 'error');
        }
    }

    // Track Details Modal
    async showTrackDetails(track) {
        const modal = document.getElementById('track-modal');
        const detailsDiv = document.getElementById('track-details');

        detailsDiv.innerHTML = '<div class="loading">Loading track details</div>';
        modal.style.display = 'block';

        try {
            const response = await fetch(`/track/${track.id}`);
            const data = await response.json();

            detailsDiv.innerHTML = `
                <h2>${data.track.name}</h2>
                <p><strong>Artists:</strong> ${data.track.artists.join(', ')}</p>
                <p><strong>Album:</strong> ${data.track.album}</p>
                ${data.track.preview_url ? `
                    <audio controls style="width: 100%; margin: 20px 0;">
                        <source src="${data.track.preview_url}" type="audio/mpeg">
                    </audio>
                ` : ''}
                ${data.features ? `
                    <h3>Audio Features</h3>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 15px;">
                        <div>Danceability: ${(data.features.danceability * 100).toFixed(0)}%</div>
                        <div>Energy: ${(data.features.energy * 100).toFixed(0)}%</div>
                        <div>Valence (Mood): ${(data.features.valence * 100).toFixed(0)}%</div>
                        <div>Acousticness: ${(data.features.acousticness * 100).toFixed(0)}%</div>
                    </div>
                ` : ''}
                <a href="${data.track.external_url}" target="_blank" style="display: inline-block; margin-top: 20px; color: var(--primary);">
                    Open in Spotify →
                </a>
            `;
        } catch (error) {
            detailsDiv.innerHTML = '<p>Failed to load track details</p>';
        }
    }

    // Notifications
    showNotification(message, type = 'success') {
        const notification = document.getElementById('notification');
        notification.textContent = message;
        notification.className = 'notification ' + type;
        notification.style.display = 'block';

        setTimeout(() => {
            notification.style.display = 'none';
        }, 3000);
    }
}

// Modal close handler
document.addEventListener('DOMContentLoaded', () => {
    const app = new MusicRecommender();

    // Close modal
    const modal = document.getElementById('track-modal');
    const closeBtn = document.querySelector('.close');
    
    closeBtn.onclick = () => modal.style.display = 'none';
    window.onclick = (e) => {
        if (e.target === modal) {
            modal.style.display = 'none';
        }
    };
});
