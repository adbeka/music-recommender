# 🎵 Music Recommender

An intelligent music recommendation system powered by machine learning and the Spotify API. Discover your next favorite song through personalized recommendations, mood-based searches, and AI-generated playlists.

## ✨ Awesome Features

### 🎯 Multiple Recommendation Algorithms
- **Collaborative Filtering**: Recommendations based on users with similar taste
- **Content-Based Filtering**: Suggestions based on audio features you enjoy
- **Hybrid Approach**: Combines both methods for the best results
- **Mood-Based Recommendations**: Find music that matches your current mood (happy, sad, energetic, calm, party, focus)
- **Similar Tracks Discovery**: Find tracks that sound similar to any given track

### 🎼 Spotify Integration
- Search the entire Spotify catalog
- Access real-time audio features (danceability, energy, valence, etc.)
- Preview tracks directly in the app
- Get Spotify's own recommendation engine suggestions

### 🎨 Interactive Web Interface
- Modern, responsive design with a Spotify-inspired theme
- Rate tracks with a simple interface (love, like, meh, dislike)
- Real-time search with instant results
- Track details modal with audio preview
- User preference dashboard

### 📊 Data Visualization & Analytics
- Audio feature radar charts
- Listening history timeline
- Rating distribution analysis
- Mood distribution scatter plots
- Feature comparison between liked and disliked songs
- **Favorite Artists & Genres**: See your most listened to artists and genres
- **Listening Statistics Dashboard**: Track your music discovery journey
  - Total tracks rated and listened
  - Rating distribution (loved, liked, disliked)
  - Diversity score showing variety in your taste
  - Top artists and genres

### 🎹 Smart Playback Features
- **AI-Powered Playlist Generation**: Create playlists from seed tracks with smooth transitions
- **Smart Queue**: Automatically queue similar tracks based on what's playing
- **Recently Played**: Track your listening history
- **Audio Feature Filters**: Find tracks matching specific criteria (e.g., high energy dance tracks)

### 🔄 Track Analysis & Comparison
- **Track Comparison**: Compare audio features side-by-side between two tracks
- **Similarity Scoring**: See how similar tracks are based on multiple audio features
- **Feature Profiling**: Detailed breakdown of each track's audio characteristics

### 💾 Data Management
- **Persistent Learning**: Saves your preferences and listening history
- **Export/Import**: Backup and restore your entire music profile
- **Cross-Device Sync**: Import your data on different devices
- Tracks listening patterns over time

### 🎼 Advanced Filtering
- Filter by danceability, energy, valence, acousticness, tempo, and more
- Combine multiple filters for precise track discovery
- Discover hidden gems that match your exact mood

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Spotify Developer Account (for API access)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/adbeka/music-recommender.git
   cd music-recommender
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Spotify API credentials**
   - Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - Create a new app
   - Copy your Client ID and Client Secret
   - Add `http://localhost:5000/callback` as a Redirect URI

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your credentials:
   ```
   SPOTIFY_CLIENT_ID=your_client_id_here
   SPOTIFY_CLIENT_SECRET=your_client_secret_here
   SPOTIFY_REDIRECT_URI=http://localhost:5000/callback
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:5000`

## 📖 How to Use

### 1. Search & Rate Music
- Use the search bar to find tracks
- Rate songs using the emoji buttons:
  - ❤️ Love it (1.0)
  - 👍 Like it (0.7)
  - 😐 Meh (0.3)
  - 👎 Dislike (0.0)

### 2. Get Recommendations
- Navigate to the "Get Recommendations" tab
- Choose your preferred method:
  - **Collaborative**: Best when you've rated many songs
  - **Content-Based**: Best for discovering similar sounding music
  - **Hybrid**: Combines both for balanced results

### 3. Mood-Based Discovery
- Go to the "Mood-Based" tab
- Select your current mood
- Get instant recommendations matching that vibe

### 4. Generate Playlists
- Search and rate tracks you love
- Loved tracks (❤️) are automatically added as seeds
- Click "Generate Playlist" to create a cohesive playlist
- The system creates smooth transitions between songs

### 5. View Your Preferences
- Check the "My Preferences" tab
- See your listening statistics
- Review your liked songs

## 🏗️ Project Structure

```
music-recommender/
├── app.py                  # Flask web application
├── recommender.py          # Core recommendation engine
├── spotify_client.py       # Spotify API integration
├── visualizer.py          # Data visualization module
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── data/                 # User data storage
│   └── .gitkeep
├── static/
│   ├── css/
│   │   └── style.css    # Application styles
│   └── js/
│       └── app.js       # Frontend JavaScript
└── templates/
    └── index.html       # Main HTML template
```

## 🎯 API Endpoints

### Search & Track Info
- `GET /search?q=<query>` - Search for tracks
- `GET /track/<track_id>` - Get track details and audio features
- `GET /similar/<track_id>?n=<number>` - Find tracks similar to a given track

### Ratings & Preferences
- `POST /rate` - Rate a track
- `GET /user/preferences` - Get user preferences and history
- `GET /statistics` - Get detailed listening statistics (total tracks, favorite artists/genres, diversity score)

### Recommendations
- `GET /recommend/<method>` - Get recommendations (collaborative/content/hybrid)
- `GET /recommend/mood/<mood>` - Get mood-based recommendations
- `POST /spotify/recommendations` - Get Spotify API recommendations

### Playlist & Queue
- `POST /playlist/generate` - Generate a playlist from seed tracks
- `GET /queue/<track_id>?length=<number>` - Create smart queue based on current track
- `GET /recently-played?n=<number>` - Get recently played tracks

### Filtering & Discovery
- `POST /filter` - Filter tracks by audio feature ranges
  - Body: `{"filters": {"danceability_min": 0.6, "danceability_max": 1.0, "energy_min": 0.7, "energy_max": 1.0}, "n": 50}`

### Track Analysis
- `POST /compare` - Compare audio features between two tracks
  - Body: `{"track_id1": "...", "track_id2": "..."}`

### Data Management
- `GET /export` - Export all user data (backup)
- `POST /import` - Import user data (restore from backup)

### Utilities
- `GET /genres` - Get available genres
- `POST /cache/tracks` - Cache track features

## 🧠 How It Works

### Collaborative Filtering
Uses user-user similarity based on cosine similarity of rating vectors. Finds users with similar taste and recommends tracks they enjoyed.

### Content-Based Filtering
Analyzes audio features (danceability, energy, valence, etc.) of tracks you like and finds similar-sounding songs.

### Mood Detection
Maps audio features to emotional states:
- **Happy**: High valence + high energy
- **Sad**: Low valence + low energy
- **Energetic**: High energy + fast tempo
- **Calm**: Low energy + high acousticness
- **Party**: High danceability + high energy
- **Focus**: High instrumentalness + moderate energy

### Playlist Generation
Creates coherent playlists by:
1. Starting with seed tracks
2. Finding the most similar track based on audio features
3. Iteratively adding tracks that create smooth transitions
4. Ensuring variety while maintaining flow

## 🛠️ Technologies Used

- **Backend**: Flask, Python 3.8+
- **Machine Learning**: scikit-learn, NumPy, pandas
- **Data Visualization**: Matplotlib, Seaborn, Plotly
- **API**: Spotify Web API (spotipy)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3

## 🎨 Features in Detail

### Audio Features
The system analyzes these Spotify audio features:
- **Danceability**: How suitable for dancing (0.0 to 1.0)
- **Energy**: Intensity and activity measure (0.0 to 1.0)
- **Valence**: Musical positiveness/happiness (0.0 to 1.0)
- **Acousticness**: Likelihood of being acoustic (0.0 to 1.0)
- **Instrumentalness**: Predicts lack of vocals (0.0 to 1.0)
- **Tempo**: Overall tempo in BPM
- **Loudness**: Overall loudness in decibels
- **Speechiness**: Presence of spoken words (0.0 to 1.0)

## 🔒 Privacy & Data

- All user preferences are stored locally in `data/user_preferences.json`
- No data is shared with third parties
- Spotify authentication uses OAuth 2.0 for secure access
- You can delete your data anytime by removing the data files

## 🤝 Contributing

Contributions are welcome! Here are some ideas:
- Add more recommendation algorithms (matrix factorization, deep learning)
- Implement user authentication and multi-user support
- Add social features (share playlists, follow friends)
- Integrate more music services (Apple Music, YouTube Music)
- Improve visualization with interactive charts
- Add artist and genre-based recommendations

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Spotify Web API](https://developer.spotify.com/documentation/web-api/) for music data
- [spotipy](https://spotipy.readthedocs.io/) for the excellent Python library
- The open-source community for the amazing tools and libraries

## 📧 Contact

Have questions or suggestions? Feel free to open an issue or reach out!

---

**Made with ❤️ and 🎵**