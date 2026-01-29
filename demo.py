#!/usr/bin/env python3
"""
Demo script to test the music recommender functionality
"""
from recommender import MusicRecommender
from spotify_client import SpotifyClient
import os
from config import Config


def demo_basic_functionality():
    """Demonstrate basic recommender functionality without Spotify"""
    print("=" * 60)
    print("Music Recommender - Basic Demo")
    print("=" * 60)
    
    # Initialize recommender
    recommender = MusicRecommender()
    
    # Simulate some user preferences
    print("\n📝 Adding sample user preferences...")
    
    # User 1 preferences
    recommender.add_user_preference('user1', 'track1', 0.9)
    recommender.add_user_preference('user1', 'track2', 0.8)
    recommender.add_user_preference('user1', 'track3', 0.2)
    recommender.add_user_preference('user1', 'track4', 0.9)
    
    # User 2 preferences (similar to user1)
    recommender.add_user_preference('user2', 'track1', 0.85)
    recommender.add_user_preference('user2', 'track2', 0.9)
    recommender.add_user_preference('user2', 'track5', 0.95)  # New track
    recommender.add_user_preference('user2', 'track6', 0.8)   # New track
    
    print(f"✓ Added preferences for 2 users")
    
    # Add some track features
    print("\n🎵 Adding audio features for tracks...")
    recommender.set_track_features('track1', {
        'danceability': 0.8, 'energy': 0.7, 'valence': 0.9,
        'acousticness': 0.2, 'instrumentalness': 0.1, 'tempo': 0.7
    })
    recommender.set_track_features('track2', {
        'danceability': 0.75, 'energy': 0.8, 'valence': 0.85,
        'acousticness': 0.15, 'instrumentalness': 0.05, 'tempo': 0.75
    })
    recommender.set_track_features('track3', {
        'danceability': 0.3, 'energy': 0.4, 'valence': 0.3,
        'acousticness': 0.8, 'instrumentalness': 0.7, 'tempo': 0.4
    })
    recommender.set_track_features('track4', {
        'danceability': 0.85, 'energy': 0.75, 'valence': 0.95,
        'acousticness': 0.1, 'instrumentalness': 0.0, 'tempo': 0.8
    })
    recommender.set_track_features('track5', {
        'danceability': 0.82, 'energy': 0.72, 'valence': 0.88,
        'acousticness': 0.18, 'instrumentalness': 0.08, 'tempo': 0.72
    })
    recommender.set_track_features('track6', {
        'danceability': 0.78, 'energy': 0.68, 'valence': 0.82,
        'acousticness': 0.22, 'instrumentalness': 0.12, 'tempo': 0.68
    })
    
    print("✓ Added features for 6 tracks")
    
    # Test collaborative filtering
    print("\n" + "=" * 60)
    print("🤝 Testing Collaborative Filtering")
    print("=" * 60)
    cf_recs = recommender.collaborative_filtering('user1', n_recommendations=3)
    if cf_recs:
        print(f"\nRecommendations for user1 (based on similar users):")
        for track_id, score in cf_recs:
            print(f"  • {track_id}: {score:.3f}")
    else:
        print("No recommendations available (need more user data)")
    
    # Test content-based filtering
    print("\n" + "=" * 60)
    print("🎼 Testing Content-Based Filtering")
    print("=" * 60)
    cb_recs = recommender.content_based_filtering('user1', n_recommendations=3)
    if cb_recs:
        print(f"\nRecommendations for user1 (based on audio features):")
        for track_id, score in cb_recs:
            print(f"  • {track_id}: {score:.3f}")
    else:
        print("No recommendations available")
    
    # Test hybrid recommendations
    print("\n" + "=" * 60)
    print("🎯 Testing Hybrid Recommendations")
    print("=" * 60)
    hybrid_recs = recommender.hybrid_recommendations('user1', n_recommendations=3)
    if hybrid_recs:
        print(f"\nHybrid recommendations for user1:")
        for track_id, score in hybrid_recs:
            print(f"  • {track_id}: {score:.3f}")
    else:
        print("No recommendations available")
    
    # Test mood-based recommendations
    print("\n" + "=" * 60)
    print("😊 Testing Mood-Based Recommendations")
    print("=" * 60)
    moods = ['happy', 'sad', 'energetic', 'calm']
    for mood in moods:
        mood_tracks = recommender.mood_based_recommendations(mood, n_recommendations=2)
        print(f"\n{mood.capitalize()} mood tracks:")
        if mood_tracks:
            for track_id in mood_tracks:
                print(f"  • {track_id}")
        else:
            print(f"  No tracks found for {mood} mood")
    
    # Test playlist generation
    print("\n" + "=" * 60)
    print("🎹 Testing Playlist Generation")
    print("=" * 60)
    seed_tracks = ['track1', 'track2']
    playlist = recommender.generate_playlist(seed_tracks, playlist_length=5)
    print(f"\nGenerated playlist from seeds {seed_tracks}:")
    for i, track_id in enumerate(playlist, 1):
        print(f"  {i}. {track_id}")
    
    print("\n" + "=" * 60)
    print("✅ Demo completed successfully!")
    print("=" * 60)


def demo_spotify_integration():
    """Demonstrate Spotify API integration (requires credentials)"""
    print("\n" + "=" * 60)
    print("🎵 Spotify API Integration Demo")
    print("=" * 60)
    
    if not Config.SPOTIFY_CLIENT_ID or not Config.SPOTIFY_CLIENT_SECRET:
        print("\n⚠️  Spotify credentials not configured!")
        print("Please set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in .env")
        print("See README.md for instructions on getting Spotify API credentials")
        return
    
    try:
        spotify = SpotifyClient(use_auth=False)
        print("✓ Spotify client initialized")
        
        # Test search
        print("\n🔍 Searching for 'Daft Punk'...")
        tracks = spotify.search_tracks('Daft Punk', limit=3)
        
        if tracks:
            print(f"\nFound {len(tracks)} tracks:")
            for track in tracks:
                print(f"\n  Track: {track['name']}")
                print(f"  Artists: {', '.join(track['artists'])}")
                print(f"  Album: {track['album']}")
                
                # Get audio features
                features = spotify.get_track_features(track['id'])
                if features:
                    print(f"  Features:")
                    print(f"    - Danceability: {features['danceability']:.2f}")
                    print(f"    - Energy: {features['energy']:.2f}")
                    print(f"    - Valence: {features['valence']:.2f}")
        
        # Get available genres
        print("\n🎼 Available genres (first 10):")
        genres = spotify.get_available_genres()
        for genre in genres[:10]:
            print(f"  • {genre}")
        
        print("\n✅ Spotify integration working!")
        
    except Exception as e:
        print(f"\n❌ Error testing Spotify integration: {e}")
        print("Make sure your Spotify API credentials are correct in .env")


if __name__ == '__main__':
    # Run basic demo
    demo_basic_functionality()
    
    # Run Spotify demo if credentials available
    demo_spotify_integration()
    
    print("\n💡 To start the web interface, run:")
    print("   python app.py")
    print("\nThen open http://localhost:5000 in your browser")
