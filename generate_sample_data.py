"""
Utility to generate sample data for testing the recommender
without needing Spotify API credentials
"""
import json
import random
from datetime import datetime, timedelta
from recommender import MusicRecommender
from config import Config
import os


# Sample track data
SAMPLE_TRACKS = [
    {
        'id': 'sample_001',
        'name': 'Summer Vibes',
        'artists': ['DJ Sunshine'],
        'features': {
            'danceability': 0.85, 'energy': 0.80, 'valence': 0.90,
            'acousticness': 0.15, 'instrumentalness': 0.05, 'tempo': 0.75
        }
    },
    {
        'id': 'sample_002',
        'name': 'Midnight Blues',
        'artists': ['The Sad Band'],
        'features': {
            'danceability': 0.30, 'energy': 0.35, 'valence': 0.25,
            'acousticness': 0.80, 'instrumentalness': 0.60, 'tempo': 0.35
        }
    },
    {
        'id': 'sample_003',
        'name': 'Workout Pump',
        'artists': ['Energy Beats'],
        'features': {
            'danceability': 0.80, 'energy': 0.95, 'valence': 0.70,
            'acousticness': 0.10, 'instrumentalness': 0.20, 'tempo': 0.90
        }
    },
    {
        'id': 'sample_004',
        'name': 'Peaceful Morning',
        'artists': ['Calm Melodies'],
        'features': {
            'danceability': 0.25, 'energy': 0.30, 'valence': 0.60,
            'acousticness': 0.85, 'instrumentalness': 0.70, 'tempo': 0.30
        }
    },
    {
        'id': 'sample_005',
        'name': 'Party All Night',
        'artists': ['DJ Thunder'],
        'features': {
            'danceability': 0.90, 'energy': 0.85, 'valence': 0.85,
            'acousticness': 0.05, 'instrumentalness': 0.10, 'tempo': 0.85
        }
    },
    {
        'id': 'sample_006',
        'name': 'Focus Flow',
        'artists': ['Instrumental Collective'],
        'features': {
            'danceability': 0.40, 'energy': 0.50, 'valence': 0.55,
            'acousticness': 0.50, 'instrumentalness': 0.90, 'tempo': 0.50
        }
    },
    {
        'id': 'sample_007',
        'name': 'Happy Together',
        'artists': ['Joy Squad'],
        'features': {
            'danceability': 0.75, 'energy': 0.70, 'valence': 0.95,
            'acousticness': 0.20, 'instrumentalness': 0.15, 'tempo': 0.70
        }
    },
    {
        'id': 'sample_008',
        'name': 'Rainy Day',
        'artists': ['Melancholic Tunes'],
        'features': {
            'danceability': 0.35, 'energy': 0.40, 'valence': 0.30,
            'acousticness': 0.75, 'instrumentalness': 0.55, 'tempo': 0.40
        }
    },
    {
        'id': 'sample_009',
        'name': 'Electric Dreams',
        'artists': ['Synth Wave'],
        'features': {
            'danceability': 0.70, 'energy': 0.75, 'valence': 0.80,
            'acousticness': 0.10, 'instrumentalness': 0.50, 'tempo': 0.65
        }
    },
    {
        'id': 'sample_010',
        'name': 'Acoustic Sunset',
        'artists': ['Guitar Heroes'],
        'features': {
            'danceability': 0.45, 'energy': 0.45, 'valence': 0.70,
            'acousticness': 0.90, 'instrumentalness': 0.40, 'tempo': 0.45
        }
    },
    {
        'id': 'sample_011',
        'name': 'Bass Drop',
        'artists': ['Electronic Masters'],
        'features': {
            'danceability': 0.88, 'energy': 0.92, 'valence': 0.75,
            'acousticness': 0.05, 'instrumentalness': 0.30, 'tempo': 0.88
        }
    },
    {
        'id': 'sample_012',
        'name': 'Chill Lounge',
        'artists': ['Relax Mode'],
        'features': {
            'danceability': 0.50, 'energy': 0.35, 'valence': 0.65,
            'acousticness': 0.60, 'instrumentalness': 0.45, 'tempo': 0.40
        }
    },
    {
        'id': 'sample_013',
        'name': 'Rock Anthem',
        'artists': ['Power Chords'],
        'features': {
            'danceability': 0.55, 'energy': 0.90, 'valence': 0.70,
            'acousticness': 0.15, 'instrumentalness': 0.20, 'tempo': 0.80
        }
    },
    {
        'id': 'sample_014',
        'name': 'Jazz Night',
        'artists': ['Smooth Jazz Quartet'],
        'features': {
            'danceability': 0.40, 'energy': 0.50, 'valence': 0.60,
            'acousticness': 0.70, 'instrumentalness': 0.80, 'tempo': 0.50
        }
    },
    {
        'id': 'sample_015',
        'name': 'Pop Sensation',
        'artists': ['Chart Toppers'],
        'features': {
            'danceability': 0.80, 'energy': 0.75, 'valence': 0.85,
            'acousticness': 0.20, 'instrumentalness': 0.05, 'tempo': 0.75
        }
    }
]


def generate_sample_data():
    """Generate sample user data for testing"""
    print("🎵 Generating sample data for Music Recommender")
    print("=" * 60)
    
    recommender = MusicRecommender()
    
    # Add track features
    print("\n📝 Adding track features...")
    for track in SAMPLE_TRACKS:
        recommender.set_track_features(track['id'], track['features'])
    print(f"✓ Added features for {len(SAMPLE_TRACKS)} tracks")
    
    # Generate user preferences
    print("\n👥 Generating user preferences...")
    num_users = 5
    
    for user_id in range(1, num_users + 1):
        user = f"demo_user_{user_id}"
        
        # Each user rates 8-12 random tracks
        num_ratings = random.randint(8, 12)
        rated_tracks = random.sample(SAMPLE_TRACKS, num_ratings)
        
        for track in rated_tracks:
            # Generate rating based on track features and user preference
            base_rating = random.uniform(0.3, 1.0)
            
            # Some users prefer energetic music
            if user_id in [1, 3]:
                if track['features']['energy'] > 0.7:
                    base_rating = min(1.0, base_rating + 0.2)
                    
            # Some prefer calm music
            if user_id in [2, 4]:
                if track['features']['energy'] < 0.5:
                    base_rating = min(1.0, base_rating + 0.2)
                    
            rating = round(base_rating, 2)
            recommender.add_user_preference(user, track['id'], rating)
            
        print(f"  • {user}: {num_ratings} ratings")
    
    # Generate listening history
    print("\n📊 Generating listening history...")
    start_date = datetime.now() - timedelta(days=30)
    
    for user_id in range(1, num_users + 1):
        user = f"demo_user_{user_id}"
        
        # Generate 20-40 listening events
        num_listens = random.randint(20, 40)
        
        for _ in range(num_listens):
            track = random.choice(SAMPLE_TRACKS)
            timestamp = start_date + timedelta(
                days=random.randint(0, 30),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            recommender.add_listening_history(user, track['id'], timestamp.isoformat())
    
    total_history = len(recommender.listening_history)
    print(f"✓ Generated {total_history} listening events")
    
    # Save to file
    print("\n💾 Saving data...")
    os.makedirs(Config.DATA_DIR, exist_ok=True)
    recommender.save_preferences(Config.USER_PREFERENCES_FILE)
    print(f"✓ Saved to {Config.USER_PREFERENCES_FILE}")
    
    # Also save track metadata
    track_metadata_file = os.path.join(Config.DATA_DIR, 'sample_tracks.json')
    with open(track_metadata_file, 'w') as f:
        json.dump(SAMPLE_TRACKS, f, indent=2)
    print(f"✓ Saved track metadata to {track_metadata_file}")
    
    # Print summary
    print("\n" + "=" * 60)
    print("✅ Sample data generation complete!")
    print("=" * 60)
    print(f"\nSummary:")
    print(f"  • {len(SAMPLE_TRACKS)} sample tracks")
    print(f"  • {num_users} demo users")
    print(f"  • {sum(len(prefs) for prefs in recommender.user_preferences.values())} total ratings")
    print(f"  • {total_history} listening events")
    
    print(f"\nYou can now run the app with sample data:")
    print(f"  python app.py")
    print(f"\nOr test the recommender:")
    print(f"  python demo.py")
    
    # Test recommendations
    print("\n" + "=" * 60)
    print("🎯 Testing recommendations with sample data")
    print("=" * 60)
    
    test_user = "demo_user_1"
    print(f"\nGetting recommendations for {test_user}...")
    
    # Collaborative filtering
    cf_recs = recommender.collaborative_filtering(test_user, n_recommendations=3)
    if cf_recs:
        print(f"\n✓ Collaborative Filtering:")
        for track_id, score in cf_recs:
            track = next((t for t in SAMPLE_TRACKS if t['id'] == track_id), None)
            if track:
                print(f"  • {track['name']} by {', '.join(track['artists'])} (score: {score:.3f})")
    
    # Content-based
    cb_recs = recommender.content_based_filtering(test_user, n_recommendations=3)
    if cb_recs:
        print(f"\n✓ Content-Based Filtering:")
        for track_id, score in cb_recs:
            track = next((t for t in SAMPLE_TRACKS if t['id'] == track_id), None)
            if track:
                print(f"  • {track['name']} by {', '.join(track['artists'])} (score: {score:.3f})")
    
    # Mood-based
    print(f"\n✓ Mood-Based Recommendations:")
    for mood in ['happy', 'energetic', 'calm']:
        mood_tracks = recommender.mood_based_recommendations(mood, n_recommendations=2)
        if mood_tracks:
            print(f"  {mood.capitalize()}:")
            for track_id in mood_tracks:
                track = next((t for t in SAMPLE_TRACKS if t['id'] == track_id), None)
                if track:
                    print(f"    - {track['name']}")
    
    print("\n✨ All systems ready!")


if __name__ == '__main__':
    generate_sample_data()
