"""
Demo script showcasing the new features added to the Music Recommender
"""
import requests
import json
from pprint import pprint

BASE_URL = 'http://localhost:5000'

def print_section(title):
    """Print a section header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def demo_recently_played():
    """Demo: Get recently played tracks"""
    print_section("Recently Played Tracks")
    
    response = requests.get(f'{BASE_URL}/recently-played?n=5')
    if response.status_code == 200:
        data = response.json()
        tracks = data.get('tracks', [])
        
        if tracks:
            print(f"Your last {len(tracks)} played tracks:")
            for i, track in enumerate(tracks, 1):
                print(f"{i}. {track.get('name')} by {track.get('artist')}")
        else:
            print("No recently played tracks found.")
    else:
        print(f"Error: {response.status_code}")


def demo_similar_tracks(track_id):
    """Demo: Find similar tracks"""
    print_section("Similar Tracks Discovery")
    
    response = requests.get(f'{BASE_URL}/similar/{track_id}?n=5')
    if response.status_code == 200:
        data = response.json()
        tracks = data.get('tracks', [])
        
        if tracks:
            print(f"Tracks similar to {data.get('source_track_id')}:")
            for i, track in enumerate(tracks, 1):
                score = track.get('similarity_score', 0)
                print(f"{i}. {track.get('name')} by {track.get('artist')} (similarity: {score:.3f})")
        else:
            print("No similar tracks found.")
    else:
        print(f"Error: {response.status_code}")


def demo_filter_by_features():
    """Demo: Filter tracks by audio features"""
    print_section("Audio Feature Filtering")
    
    # Find high-energy dance tracks
    filters = {
        'filters': {
            'danceability_min': 0.7,
            'danceability_max': 1.0,
            'energy_min': 0.7,
            'energy_max': 1.0
        },
        'n': 10
    }
    
    response = requests.post(f'{BASE_URL}/filter', json=filters)
    if response.status_code == 200:
        data = response.json()
        tracks = data.get('tracks', [])
        
        print("High-energy dance tracks (danceability > 0.7, energy > 0.7):")
        for i, track in enumerate(tracks, 1):
            print(f"{i}. {track.get('name')} by {track.get('artist')}")
    else:
        print(f"Error: {response.status_code}")


def demo_listening_statistics():
    """Demo: Get listening statistics"""
    print_section("Listening Statistics Dashboard")
    
    response = requests.get(f'{BASE_URL}/statistics')
    if response.status_code == 200:
        stats = response.json()
        
        print("Your Music Profile:")
        print(f"  Total Tracks Rated: {stats.get('total_tracks', 0)}")
        print(f"  Total Listens: {stats.get('total_listens', 0)}")
        print(f"  Loved Tracks: {stats.get('loved_tracks', 0)}")
        print(f"  Liked Tracks: {stats.get('liked_tracks', 0)}")
        print(f"  Disliked Tracks: {stats.get('disliked_tracks', 0)}")
        print(f"  Diversity Score: {stats.get('diversity_score', 0)}")
        
        print("\n  Top 5 Artists:")
        for artist, count in stats.get('favorite_artists', []):
            print(f"    - {artist}: {count} tracks")
            
        print("\n  Top 5 Genres:")
        for genre, count in stats.get('favorite_genres', []):
            print(f"    - {genre}: {count} tracks")
    else:
        print(f"Error: {response.status_code}")


def demo_smart_queue(track_id):
    """Demo: Create smart queue"""
    print_section("Smart Queue Generation")
    
    response = requests.get(f'{BASE_URL}/queue/{track_id}?length=5')
    if response.status_code == 200:
        data = response.json()
        queue = data.get('queue', [])
        
        if queue:
            print(f"Smart queue based on track {data.get('source_track_id')}:")
            print("Up next:")
            for i, track in enumerate(queue, 1):
                print(f"  {i}. {track.get('name')} by {track.get('artist')}")
        else:
            print("Could not generate queue.")
    else:
        print(f"Error: {response.status_code}")


def demo_track_comparison(track_id1, track_id2):
    """Demo: Compare two tracks"""
    print_section("Track Comparison")
    
    comparison_data = {
        'track_id1': track_id1,
        'track_id2': track_id2
    }
    
    response = requests.post(f'{BASE_URL}/compare', json=comparison_data)
    if response.status_code == 200:
        data = response.json()
        
        track1 = data.get('track1_info', {})
        track2 = data.get('track2_info', {})
        
        print(f"Comparing:")
        print(f"  Track 1: {track1.get('name')} by {track1.get('artist')}")
        print(f"  Track 2: {track2.get('name')} by {track2.get('artist')}")
        print(f"\nSimilarity Score: {data.get('similarity_score', 0):.3f}")
        
        print("\nFeature Differences:")
        differences = data.get('differences', {})
        for feature, diff in differences.items():
            direction = "higher" if diff > 0 else "lower"
            print(f"  {feature}: Track 1 is {abs(diff):.3f} {direction}")
    else:
        print(f"Error: {response.status_code}")


def demo_export_import():
    """Demo: Export and import data"""
    print_section("Export/Import User Data")
    
    # Export data
    response = requests.get(f'{BASE_URL}/export')
    if response.status_code == 200:
        data = response.json()
        
        # Save to file
        with open('backup.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        print("✓ Data exported to backup.json")
        print(f"  User Preferences: {len(data.get('user_preferences', {}))} users")
        print(f"  Listening History: {len(data.get('listening_history', []))} events")
        print(f"  Track Features: {len(data.get('track_features', {}))} tracks")
        print(f"  Export Date: {data.get('export_date', 'Unknown')}")
        
        # Simulate import (in practice, you'd do this on another device/session)
        print("\n✓ You can import this data using POST /import")
    else:
        print(f"Error exporting data: {response.status_code}")


def search_and_get_track_id(query):
    """Helper: Search for a track and return its ID"""
    response = requests.get(f'{BASE_URL}/search?q={query}')
    if response.status_code == 200:
        tracks = response.json().get('tracks', [])
        if tracks:
            return tracks[0].get('id')
    return None


def main():
    """Run all demos"""
    print("\n" + "=" * 60)
    print("  Music Recommender - New Features Demo")
    print("=" * 60)
    print("\nMake sure the Flask app is running on http://localhost:5000")
    print("Press Enter to continue...")
    input()
    
    # Demo 1: Recently Played
    demo_recently_played()
    
    # Demo 2: Listening Statistics
    demo_listening_statistics()
    
    # Demo 3: Export/Import
    demo_export_import()
    
    # For the following demos, we need some track IDs
    print("\n\nTo demo other features, we need some track IDs.")
    print("Enter a song name to search (or press Enter to skip): ", end="")
    query = input().strip()
    
    if query:
        track_id = search_and_get_track_id(query)
        if track_id:
            print(f"\nFound track ID: {track_id}")
            
            # Demo 4: Similar Tracks
            demo_similar_tracks(track_id)
            
            # Demo 5: Smart Queue
            demo_smart_queue(track_id)
            
            # For comparison, we need another track
            print("\nEnter another song name for comparison (or press Enter to skip): ", end="")
            query2 = input().strip()
            if query2:
                track_id2 = search_and_get_track_id(query2)
                if track_id2:
                    # Demo 6: Track Comparison
                    demo_track_comparison(track_id, track_id2)
        else:
            print("Could not find that track.")
    
    # Demo 7: Audio Feature Filtering
    demo_filter_by_features()
    
    print("\n" + "=" * 60)
    print("  Demo Complete!")
    print("=" * 60)
    print("\nExplore more features through the web interface at http://localhost:5000")


if __name__ == '__main__':
    main()
