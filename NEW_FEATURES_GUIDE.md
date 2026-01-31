# New Features Quick Reference Guide

This guide provides quick examples and use cases for all the new features added in version 1.1.0.

## 📋 Table of Contents

1. [Recently Played Tracking](#recently-played-tracking)
2. [Similar Tracks Discovery](#similar-tracks-discovery)
3. [Audio Feature Filtering](#audio-feature-filtering)
4. [Listening Statistics](#listening-statistics)
5. [Smart Queue](#smart-queue)
6. [Track Comparison](#track-comparison)
7. [Export/Import Data](#exportimport-data)

---

## Recently Played Tracking

### What it does
Automatically tracks your last 50 played songs and allows you to retrieve them.

### API Usage
```bash
GET /recently-played?n=20
```

### Example Response
```json
{
  "tracks": [
    {
      "id": "abc123",
      "name": "Song Name",
      "artist": "Artist Name",
      ...
    }
  ]
}
```

### Use Cases
- View your listening history
- Revisit recently discovered tracks
- Track your music exploration patterns

---

## Similar Tracks Discovery

### What it does
Finds tracks that sound similar to any given track based on audio features like danceability, energy, valence, etc.

### API Usage
```bash
GET /similar/<track_id>?n=10
```

### Example Response
```json
{
  "tracks": [
    {
      "id": "def456",
      "name": "Similar Song",
      "artist": "Similar Artist",
      "similarity_score": 0.923
    }
  ],
  "source_track_id": "abc123"
}
```

### Use Cases
- Create radio stations based on a single track
- Find more songs like your favorite track
- Discover new artists with similar sound

---

## Audio Feature Filtering

### What it does
Filter tracks based on specific audio feature criteria. Perfect for finding tracks that match your exact mood or activity.

### API Usage
```bash
POST /filter
Content-Type: application/json

{
  "filters": {
    "danceability_min": 0.7,
    "danceability_max": 1.0,
    "energy_min": 0.6,
    "energy_max": 1.0
  },
  "n": 50
}
```

### Available Features to Filter
- `danceability` (0.0 - 1.0)
- `energy` (0.0 - 1.0)
- `valence` (0.0 - 1.0) - happiness/positivity
- `acousticness` (0.0 - 1.0)
- `instrumentalness` (0.0 - 1.0)
- `tempo` (0.0 - 1.0) - normalized tempo

### Example Use Cases

**Workout Playlist**
```json
{
  "filters": {
    "energy_min": 0.7,
    "energy_max": 1.0,
    "tempo_min": 0.6,
    "tempo_max": 1.0
  }
}
```

**Study/Focus Music**
```json
{
  "filters": {
    "instrumentalness_min": 0.5,
    "instrumentalness_max": 1.0,
    "energy_min": 0.3,
    "energy_max": 0.7
  }
}
```

**Chill Evening**
```json
{
  "filters": {
    "energy_min": 0.0,
    "energy_max": 0.4,
    "acousticness_min": 0.5,
    "acousticness_max": 1.0
  }
}
```

---

## Listening Statistics

### What it does
Provides comprehensive analytics about your music taste and listening habits.

### API Usage
```bash
GET /statistics
```

### Example Response
```json
{
  "total_tracks": 156,
  "total_listens": 423,
  "loved_tracks": 45,
  "liked_tracks": 89,
  "disliked_tracks": 22,
  "diversity_score": 12.34,
  "favorite_artists": [
    ["Artist Name", 12],
    ["Another Artist", 8]
  ],
  "favorite_genres": [
    ["indie rock", 23],
    ["electronic", 19]
  ]
}
```

### Metrics Explained
- **Total Tracks**: Number of unique tracks you've rated
- **Total Listens**: Total number of listening events
- **Loved Tracks**: Tracks with rating ≥ 0.8
- **Liked Tracks**: Tracks with rating 0.5-0.8
- **Disliked Tracks**: Tracks with rating < 0.5
- **Diversity Score**: Variance in audio features (higher = more diverse taste)
- **Favorite Artists/Genres**: Top 5 based on liked tracks

### Use Cases
- Understand your music preferences
- Track how your taste evolves over time
- Share your music profile with friends
- Discover patterns in your listening habits

---

## Smart Queue

### What it does
Automatically creates a queue of similar tracks based on what's currently playing, while avoiding recently played songs for variety.

### API Usage
```bash
GET /queue/<track_id>?length=10
```

### Example Response
```json
{
  "queue": [
    {
      "id": "xyz789",
      "name": "Next Track",
      "artist": "Artist Name"
    }
  ],
  "source_track_id": "abc123"
}
```

### Use Cases
- Auto-DJ feature for continuous playback
- Keep the vibe going without manual selection
- Party mode with automated music flow
- Background music for work/study

---

## Track Comparison

### What it does
Compare audio features between two tracks side-by-side, showing their similarities and differences.

### API Usage
```bash
POST /compare
Content-Type: application/json

{
  "track_id1": "abc123",
  "track_id2": "def456"
}
```

### Example Response
```json
{
  "track1_info": {
    "name": "Track 1",
    "artist": "Artist 1"
  },
  "track2_info": {
    "name": "Track 2",
    "artist": "Artist 2"
  },
  "track1_features": {
    "danceability": 0.8,
    "energy": 0.7,
    "valence": 0.6
  },
  "track2_features": {
    "danceability": 0.7,
    "energy": 0.8,
    "valence": 0.5
  },
  "differences": {
    "danceability": 0.1,
    "energy": -0.1,
    "valence": 0.1
  },
  "similarity_score": 0.956
}
```

### Use Cases
- Understand why two tracks sound similar or different
- Learn about audio features through comparison
- Verify recommendation quality
- Create perfectly matched song pairs for DJ sets

---

## Export/Import Data

### What it does
Backup all your preferences, listening history, and cached track data. Restore it later or transfer to another device.

### Export API Usage
```bash
GET /export
```

### Export Response
```json
{
  "user_preferences": {...},
  "listening_history": [...],
  "track_features": {...},
  "track_metadata": {...},
  "recently_played": [...],
  "export_date": "2026-01-31T10:30:00"
}
```

### Import API Usage
```bash
POST /import
Content-Type: application/json

{
  "user_preferences": {...},
  "listening_history": [...],
  ...
}
```

### Use Cases
- Backup your data before system changes
- Transfer profile between devices
- Share your music profile with friends
- Recover from data loss
- Migrate to a new installation

### Best Practices
1. Export regularly (weekly/monthly)
2. Keep backups in multiple locations
3. Include timestamp in backup filename: `backup_2026-01-31.json`
4. Verify import success by checking statistics endpoint

---

## Integration Examples

### Python Example
```python
import requests

BASE_URL = 'http://localhost:5000'

# Get statistics
stats = requests.get(f'{BASE_URL}/statistics').json()
print(f"Total tracks: {stats['total_tracks']}")

# Find similar tracks
similar = requests.get(f'{BASE_URL}/similar/track_id_here?n=5').json()
for track in similar['tracks']:
    print(f"{track['name']} - {track['similarity_score']}")

# Filter for workout music
workout_filters = {
    'filters': {
        'energy_min': 0.7,
        'energy_max': 1.0,
        'tempo_min': 0.6,
        'tempo_max': 1.0
    },
    'n': 20
}
workout_tracks = requests.post(f'{BASE_URL}/filter', json=workout_filters).json()
```

### JavaScript Example
```javascript
// Get recently played
fetch('/recently-played?n=10')
  .then(response => response.json())
  .then(data => {
    data.tracks.forEach(track => {
      console.log(`${track.name} by ${track.artist}`);
    });
  });

// Create smart queue
fetch(`/queue/${currentTrackId}?length=10`)
  .then(response => response.json())
  .then(data => {
    // Add tracks to playback queue
    data.queue.forEach(track => addToQueue(track));
  });
```

---

## Tips & Tricks

### 1. Combining Features
Combine similar tracks discovery with smart queue for ultimate auto-DJ:
```python
# Get similar tracks
similar = get_similar_tracks(current_track_id)

# Create queue from first similar track
queue = create_smart_queue(similar[0]['id'])
```

### 2. Creating Themed Playlists
Use feature filtering + mood recommendations:
```python
# Get high-energy tracks
energetic = filter_by_features({'energy_min': 0.7, 'energy_max': 1.0})

# Get happy mood recommendations
happy = get_mood_recommendations('happy')

# Combine for high-energy happy playlist
playlist = energetic + happy
```

### 3. Track Analysis Workflow
1. Find a track you love
2. Get similar tracks
3. Compare with your current favorites
4. Add to smart queue for continuous discovery

### 4. Data Management Routine
1. Export data weekly
2. Review statistics monthly
3. Import to share with friends
4. Compare statistics over time

---

## Troubleshooting

### No Similar Tracks Found
- Make sure tracks have been rated and features cached
- Try increasing the number of tracks: `?n=20`
- Check that the source track has audio features available

### Empty Statistics
- Rate some tracks first using `/rate` endpoint
- Ensure track metadata is being cached
- Check that preferences file is being saved

### Filter Returns No Results
- Broaden your filter ranges
- Check available tracks have audio features
- Try filtering one feature at a time first

### Export File Too Large
- Consider periodic exports instead of single large export
- Compress JSON file for storage
- Clean up old listening history if needed

---

## What's Next?

Upcoming features in development:
- Visual similarity explorer
- Playlist auto-balancing
- Social sharing capabilities
- Advanced analytics dashboard
- Machine learning-based taste profiling

---

For more information, see the main [README.md](README.md) or [CHANGELOG.md](CHANGELOG.md).
