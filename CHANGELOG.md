# Changelog

All notable changes to the Music Recommender project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-01-31

### 🎊 Major Feature Update

#### Added
- **Recently Played Tracking**
  - Automatic tracking of last 50 played tracks per user
  - New API endpoint `GET /recently-played` to retrieve listening history
  - Seamless integration with existing listening history system

- **Similar Tracks Discovery**
  - Find tracks similar to any given track based on audio features
  - Cosine similarity calculation across multiple audio dimensions
  - New API endpoint `GET /similar/<track_id>` with similarity scores
  - Supports similarity-based recommendations

- **Audio Feature Filtering**
  - Advanced filtering by audio features (danceability, energy, valence, etc.)
  - Customizable range filters for multiple features simultaneously
  - New API endpoint `POST /filter` with flexible filter criteria
  - Intelligent scoring system to rank matching tracks

- **Listening Statistics Dashboard**
  - Comprehensive listening analytics per user
  - Total tracks rated and total listens counter
  - Rating distribution breakdown (loved/liked/disliked)
  - Diversity score showing variety in musical taste
  - Top 5 favorite artists tracking
  - Top 5 favorite genres tracking
  - New API endpoint `GET /statistics`

- **Smart Queue Feature**
  - Automatic queue generation based on current track
  - Filters out recently played tracks for variety
  - Uses similarity algorithms for cohesive listening experience
  - New API endpoint `GET /queue/<track_id>`

- **Track Comparison Tool**
  - Side-by-side audio feature comparison
  - Feature difference calculations
  - Overall similarity score between tracks
  - New API endpoint `POST /compare`
  - Useful for understanding why recommendations are made

- **Export/Import Functionality**
  - Complete data backup capability
  - Export all user preferences, history, and track data
  - Import data to restore or transfer between devices
  - New API endpoints `GET /export` and `POST /import`
  - JSON format for easy portability
  - Includes export timestamp for versioning

- **Enhanced Track Metadata**
  - Storage of artist and genre information
  - Automatic metadata caching on track rating
  - Supports analytics and favorite calculations
  - Integrated with existing track feature storage

#### Changed
- **Recommendation Engine**
  - Enhanced `add_listening_history` to update recently played
  - Improved data persistence to include new fields
  - Updated save/load functions for backward compatibility

- **API Enhancement**
  - Updated `/rate` endpoint to cache track metadata
  - Improved error handling across all new endpoints
  - Better response formatting with additional context

- **Demo Scripts**
  - Added `demo_new_features.py` showcasing all new capabilities
  - Interactive demonstrations of each feature
  - Usage examples for API integration

#### Fixed
- Track metadata now properly cached on first rating
- Recently played list maintains chronological order
- Export includes all necessary data for complete restoration

## [1.0.0] - 2026-01-29

### 🎉 Initial Release

#### Added
- **Core Recommendation Engine**
  - Collaborative filtering using user-user similarity
  - Content-based filtering using audio features
  - Hybrid recommendation combining both methods
  - Mood-based recommendations (happy, sad, energetic, calm, party, focus)
  - Smart playlist generation with smooth transitions

- **Spotify Integration**
  - Search across Spotify's catalog
  - Fetch real-time audio features
  - Track preview support
  - Artist and album metadata

- **Web Interface**
  - Modern, responsive design with Spotify-inspired theme
  - Search and rate tracks interface
  - Multiple recommendation views
  - Mood-based discovery
  - Playlist generator with seed tracks
  - User preferences dashboard
  - Track details modal with audio preview

- **Data Visualization**
  - Audio feature radar charts
  - Listening history timeline
  - Rating distribution analysis
  - Mood distribution scatter plots
  - Feature comparison charts

- **User Management**
  - Persistent user preferences storage
  - Listening history tracking
  - Rating system (love, like, meh, dislike)
  - Session-based user identification

- **Development Tools**
  - Comprehensive test suite (15 unit tests)
  - Sample data generator
  - Demo script for quick testing
  - Automated setup script

- **Documentation**
  - Comprehensive README
  - Quick start guide
  - Contributing guidelines
  - API documentation
  - Code examples

#### Technical Details
- Python 3.8+ with Flask web framework
- scikit-learn for machine learning algorithms
- NumPy and pandas for data processing
- Matplotlib and Seaborn for visualizations
- Spotify Web API integration via spotipy
- Vanilla JavaScript frontend
- CSS Grid and Flexbox for responsive layout

#### Features Highlights
- ✅ Multiple recommendation algorithms
- ✅ Real-time audio feature analysis
- ✅ Mood-based music discovery
- ✅ AI-powered playlist generation
- ✅ Beautiful, intuitive UI
- ✅ Persistent user data
- ✅ Comprehensive test coverage
- ✅ Sample data for testing without API
- ✅ Easy setup and deployment

#### Known Limitations
- Single user session (no multi-user authentication)
- Requires Spotify Developer credentials for real data
- Limited to Spotify catalog
- No real-time collaborative features
- Basic playlist export functionality

---

## Future Releases

### [1.1.0] - Planned

#### Planned Features
- User authentication and multi-user support
- Enhanced visualization dashboard
- Export playlists directly to Spotify
- Social features (share recommendations)
- Mobile app version
- Artist and genre recommendations
- Advanced filtering options

### [1.2.0] - Planned

#### Planned Features
- Deep learning recommendation models
- Real-time collaborative playlist editing
- Integration with Apple Music and YouTube Music
- Advanced analytics and insights
- Improved performance and caching
- Docker deployment support

### [2.0.0] - Future

#### Potential Features
- Voice-based music discovery
- Live listening parties
- Music quiz and games
- Community playlists
- AI DJ mode
- Cross-platform sync

---

## Release Notes Format

### Added
New features and functionality

### Changed
Changes to existing functionality

### Deprecated
Features that will be removed in future versions

### Removed
Features that have been removed

### Fixed
Bug fixes

### Security
Security improvements and vulnerability fixes

---

[1.0.0]: https://github.com/adbeka/music-recommender/releases/tag/v1.0.0
