# Music Recommender - Quick Reference Guide

## 🚀 Quick Start

```bash
# 1. Clone and setup
git clone https://github.com/adbeka/music-recommender.git
cd music-recommender

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure Spotify API (optional for testing)
cp .env.example .env
# Edit .env with your credentials

# 4. Generate sample data (no Spotify needed)
python generate_sample_data.py

# 5. Run the app
python app.py

# 6. Open browser
# Navigate to http://localhost:5000
```

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Flask web application |
| `recommender.py` | Core recommendation algorithms |
| `spotify_client.py` | Spotify API integration |
| `visualizer.py` | Data visualization tools |
| `config.py` | Configuration settings |
| `demo.py` | Demo/testing script |
| `generate_sample_data.py` | Create sample data |

## 🎯 API Endpoints

### Search
```bash
GET /search?q=query          # Search for tracks
GET /track/{track_id}        # Get track details
```

### Recommendations
```bash
GET /recommend/collaborative  # Collaborative filtering
GET /recommend/content       # Content-based filtering
GET /recommend/hybrid        # Hybrid approach
GET /recommend/mood/{mood}   # Mood-based (happy/sad/energetic/calm/party/focus)
```

### User Actions
```bash
POST /rate                   # Rate a track
GET /user/preferences        # Get user data
POST /playlist/generate      # Generate playlist
```

## 🎨 Recommendation Methods

### Collaborative Filtering
- Best for: Discovering new artists/genres
- Requires: Multiple users with ratings
- Algorithm: User-user similarity via cosine similarity

### Content-Based Filtering
- Best for: Finding similar-sounding music
- Requires: Audio features
- Algorithm: Feature vector similarity

### Hybrid
- Best for: Balanced, accurate recommendations
- Combines: Collaborative + Content-based
- Configurable weights

### Mood-Based
- Best for: Quick discovery by feeling
- Uses: Audio features (valence, energy, etc.)
- Moods: happy, sad, energetic, calm, party, focus

## 🎵 Audio Features

| Feature | Range | Description |
|---------|-------|-------------|
| **Danceability** | 0.0-1.0 | How suitable for dancing |
| **Energy** | 0.0-1.0 | Intensity and activity |
| **Valence** | 0.0-1.0 | Musical positiveness |
| **Acousticness** | 0.0-1.0 | Confidence track is acoustic |
| **Instrumentalness** | 0.0-1.0 | Predicts no vocals |
| **Tempo** | BPM | Speed of the track |
| **Loudness** | dB | Overall loudness |
| **Speechiness** | 0.0-1.0 | Presence of spoken words |

## 🧪 Testing

```bash
# Run all tests
python -m pytest test_recommender.py -v

# Run specific test class
python -m pytest test_recommender.py::TestMusicRecommender -v

# Run with coverage
python -m pytest test_recommender.py --cov=recommender

# Run demo
python demo.py
```

## 🎮 Usage Examples

### Python API
```python
from recommender import MusicRecommender

# Initialize
recommender = MusicRecommender()

# Add preferences
recommender.add_user_preference('user1', 'track123', 0.9)

# Get recommendations
recs = recommender.collaborative_filtering('user1', n_recommendations=10)

# Mood-based
happy_tracks = recommender.mood_based_recommendations('happy', n_recommendations=10)

# Generate playlist
playlist = recommender.generate_playlist(['seed_track1'], playlist_length=20)
```

### Web Interface
1. **Search**: Type song/artist name → Click search
2. **Rate**: Click emoji buttons (❤️👍😐👎)
3. **Recommend**: Choose method → Get suggestions
4. **Mood**: Click mood button → Instant results
5. **Playlist**: Rate tracks → Auto-adds seeds → Generate

## 🔧 Configuration

Edit `config.py` or `.env`:

```python
# Spotify API
SPOTIFY_CLIENT_ID = "your_id"
SPOTIFY_CLIENT_SECRET = "your_secret"

# App settings
DEBUG = True
DEFAULT_RECOMMENDATIONS_COUNT = 10
```

## 🐛 Troubleshooting

### No Spotify credentials?
```bash
# Use sample data instead
python generate_sample_data.py
```

### Import errors?
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Port 5000 in use?
```python
# Edit app.py, change port:
app.run(port=5001)
```

### No recommendations?
```bash
# Need more ratings - rate at least 5-10 tracks
# Or use sample data
python generate_sample_data.py
```

## 📊 Data Files

```
data/
├── user_preferences.json    # User ratings & history
├── sample_tracks.json       # Sample track metadata
└── spotify_cache.json       # Spotify API cache (auto-created)
```

## 🎯 Command Cheatsheet

```bash
# Setup
./start.sh                          # Automated setup (Unix/Mac)
python generate_sample_data.py     # Create test data

# Run
python app.py                       # Start web app
python demo.py                      # Run demo

# Test
python -m pytest test_recommender.py -v    # Run tests
python -m pytest --cov                     # With coverage

# Development
pip install -r requirements.txt     # Install deps
python -m black .                   # Format code
python -m pylint recommender.py    # Lint code
```

## 🌐 URLs

- **Local App**: http://localhost:5000
- **Spotify Dashboard**: https://developer.spotify.com/dashboard
- **GitHub Repo**: https://github.com/adbeka/music-recommender

## 💡 Tips & Tricks

1. **Better recommendations**: Rate at least 10-15 tracks
2. **Quick testing**: Use `generate_sample_data.py`
3. **Save bandwidth**: Cache track features
4. **Multiple users**: Change session user_id in app.py
5. **Export playlists**: Requires Spotify OAuth (see docs)

## 🎓 Learning Resources

- [Spotify Web API Docs](https://developer.spotify.com/documentation/web-api/)
- [Collaborative Filtering](https://en.wikipedia.org/wiki/Collaborative_filtering)
- [Content-Based Filtering](https://en.wikipedia.org/wiki/Content-based_filtering)
- [Audio Feature Analysis](https://developer.spotify.com/documentation/web-api/reference/get-audio-features)

## 📞 Support

- **Issues**: GitHub Issues
- **Docs**: README.md
- **Contributing**: CONTRIBUTING.md

---

**Happy Music Discovery! 🎵**
