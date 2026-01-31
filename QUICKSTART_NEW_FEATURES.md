# 🚀 Quick Start: New Features in v1.1.0

Get started with the new features in just 5 minutes!

## Prerequisites
- Music Recommender v1.1.0 running on `http://localhost:5000`
- Some tracks already rated (or run `python generate_sample_data.py`)

## 1️⃣ View Your Music Profile (30 seconds)

```bash
curl http://localhost:5000/statistics
```

See your:
- Total tracks and listens
- Favorite artists and genres
- Musical diversity score
- Rating distribution

## 2️⃣ Find Similar Tracks (1 minute)

```python
import requests

# Search for a track
tracks = requests.get('http://localhost:5000/search?q=bohemian').json()['tracks']
track_id = tracks[0]['id']

# Find similar tracks
similar = requests.get(f'http://localhost:5000/similar/{track_id}?n=5').json()

for track in similar['tracks']:
    print(f"🎵 {track['name']} - Similarity: {track['similarity_score']:.3f}")
```

## 3️⃣ Filter by Mood (30 seconds)

Find high-energy workout tracks:

```bash
curl -X POST http://localhost:5000/filter \
  -H "Content-Type: application/json" \
  -d '{
    "filters": {
      "energy_min": 0.7,
      "energy_max": 1.0,
      "tempo_min": 0.6,
      "tempo_max": 1.0
    },
    "n": 10
  }'
```

## 4️⃣ Create Smart Queue (1 minute)

Auto-generate a queue of similar tracks:

```python
import requests

# Get your recently played tracks
recent = requests.get('http://localhost:5000/recently-played?n=1').json()
current_track = recent['tracks'][0]['id']

# Create smart queue
queue = requests.get(f'http://localhost:5000/queue/{current_track}?length=10').json()

print(f"🎵 Up next based on {recent['tracks'][0]['name']}:")
for i, track in enumerate(queue['queue'], 1):
    print(f"{i}. {track['name']} by {track['artist']}")
```

## 5️⃣ Compare Tracks (1 minute)

Compare two tracks side-by-side:

```python
import requests

tracks = requests.get('http://localhost:5000/search?q=happy').json()['tracks']
track1_id = tracks[0]['id']
track2_id = tracks[1]['id']

comparison = requests.post('http://localhost:5000/compare', json={
    'track_id1': track1_id,
    'track_id2': track2_id
}).json()

print(f"Comparing:")
print(f"  Track 1: {comparison['track1_info']['name']}")
print(f"  Track 2: {comparison['track2_info']['name']}")
print(f"\n🎯 Similarity Score: {comparison['similarity_score']:.3f}")
```

## 6️⃣ Backup Your Data (30 seconds)

```python
import requests
import json

# Export all your data
backup = requests.get('http://localhost:5000/export').json()

# Save to file
with open('my_music_backup.json', 'w') as f:
    json.dump(backup, f, indent=2)

print(f"✅ Backed up {len(backup['user_preferences'])} users")
print(f"✅ Backed up {len(backup['listening_history'])} listening events")
print(f"✅ Backed up {len(backup['track_features'])} track features")
```

## 7️⃣ Interactive Demo

Run the included demo script:

```bash
python demo_new_features.py
```

This will walk you through all the new features interactively!

## 📚 Learn More

- **Full Feature Guide**: [NEW_FEATURES_GUIDE.md](NEW_FEATURES_GUIDE.md)
- **API Documentation**: [README.md](README.md#-api-endpoints)
- **Changelog**: [CHANGELOG.md](CHANGELOG.md)

## 🎯 Common Use Cases

### Create a Workout Playlist
```python
# 1. Filter for high-energy tracks
workout = requests.post('http://localhost:5000/filter', json={
    'filters': {'energy_min': 0.7, 'energy_max': 1.0, 'tempo_min': 0.6, 'tempo_max': 1.0},
    'n': 20
}).json()

# 2. Generate playlist with smooth transitions
playlist = requests.post('http://localhost:5000/playlist/generate', json={
    'seed_tracks': [workout['tracks'][0]['id']],
    'length': 15
}).json()
```

### Discover New Music
```python
# 1. Find similar tracks to your favorite
favorite_track_id = "your_favorite_track_id"
similar = requests.get(f'http://localhost:5000/similar/{favorite_track_id}?n=10').json()

# 2. Create queue from the most similar
queue = requests.get(f'http://localhost:5000/queue/{similar["tracks"][0]["id"]}?length=10').json()
```

### Analyze Your Taste
```python
# Get your statistics
stats = requests.get('http://localhost:5000/statistics').json()

print(f"Your Music Profile:")
print(f"  Total Tracks: {stats['total_tracks']}")
print(f"  Diversity: {stats['diversity_score']}")
print(f"  Top Artist: {stats['favorite_artists'][0][0]}")
print(f"  Top Genre: {stats['favorite_genres'][0][0]}")
```

## 💡 Pro Tips

1. **Better Similar Tracks**: Rate more tracks to improve similarity matching
2. **Smarter Queue**: The smart queue automatically avoids recently played tracks
3. **Regular Backups**: Export your data weekly to avoid losing your music profile
4. **Explore Filters**: Combine multiple audio features for precise discovery
5. **Compare Often**: Use track comparison to understand why tracks are recommended

## ⚡ Quick Commands

```bash
# View stats
curl http://localhost:5000/statistics

# Recently played
curl http://localhost:5000/recently-played?n=10

# Export data
curl http://localhost:5000/export > backup.json

# Run tests
python -m pytest test_recommender.py -v

# Run demo
python demo_new_features.py
```

---

That's it! You're now ready to explore all the new features. Happy listening! 🎵
