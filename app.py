"""
Flask web application for the music recommender
"""
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from config import Config
from recommender import MusicRecommender
from spotify_client import SpotifyClient
import os

app = Flask(__name__)
app.config.from_object(Config)

# Initialize recommender
recommender = MusicRecommender()

# Load existing preferences if available
if os.path.exists(Config.USER_PREFERENCES_FILE):
    recommender.load_preferences(Config.USER_PREFERENCES_FILE)

# Initialize Spotify client (without auth for basic features)
spotify_client = None
try:
    spotify_client = SpotifyClient(use_auth=False)
except Exception as e:
    print(f"Warning: Could not initialize Spotify client: {e}")


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/search')
def search():
    """Search for tracks"""
    query = request.args.get('q', '')
    
    if not query or not spotify_client:
        return jsonify({'tracks': []})
        
    try:
        tracks = spotify_client.search_tracks(query, limit=20)
        return jsonify({'tracks': tracks})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/track/<track_id>')
def track_details(track_id):
    """Get detailed track information"""
    if not spotify_client:
        return jsonify({'error': 'Spotify client not available'}), 500
        
    try:
        track_info = spotify_client.get_track_info(track_id)
        track_features = spotify_client.get_track_features(track_id)
        
        return jsonify({
            'track': track_info,
            'features': track_features
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/rate', methods=['POST'])
def rate_track():
    """Rate a track"""
    data = request.json
    user_id = session.get('user_id', 'default_user')
    track_id = data.get('track_id')
    rating = data.get('rating', 0.5)
    
    if not track_id:
        return jsonify({'error': 'Track ID required'}), 400
        
    # Add rating to recommender
    recommender.add_user_preference(user_id, track_id, rating)
    recommender.add_listening_history(user_id, track_id)
    
    # Get and cache track features and metadata if we haven't already
    if spotify_client:
        if track_id not in recommender.track_features:
            features = spotify_client.get_track_features(track_id)
            if features:
                recommender.set_track_features(track_id, features)
        
        if track_id not in recommender.track_metadata:
            track_info = spotify_client.get_track_info(track_id)
            if track_info:
                metadata = {
                    'artist': track_info.get('artist', 'Unknown'),
                    'genres': track_info.get('genres', [])
                }
                recommender.set_track_metadata(track_id, metadata)
    
    # Save preferences
    recommender.save_preferences(Config.USER_PREFERENCES_FILE)
    
    return jsonify({'success': True})


@app.route('/recommend/<method>')
def recommend(method):
    """Get recommendations using specified method"""
    user_id = session.get('user_id', 'default_user')
    n = request.args.get('n', Config.DEFAULT_RECOMMENDATIONS_COUNT, type=int)
    
    try:
        if method == 'collaborative':
            recommendations = recommender.collaborative_filtering(user_id, n)
        elif method == 'content':
            recommendations = recommender.content_based_filtering(user_id, n)
        elif method == 'hybrid':
            recommendations = recommender.hybrid_recommendations(user_id, n)
        else:
            return jsonify({'error': 'Invalid method'}), 400
            
        # Fetch track details from Spotify
        tracks = []
        if spotify_client:
            for track_id, score in recommendations:
                track_info = spotify_client.get_track_info(track_id)
                if track_info:
                    track_info['recommendation_score'] = float(score)
                    tracks.append(track_info)
                    
        return jsonify({'tracks': tracks, 'method': method})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/recommend/mood/<mood>')
def recommend_by_mood(mood):
    """Get mood-based recommendations"""
    n = request.args.get('n', Config.DEFAULT_RECOMMENDATIONS_COUNT, type=int)
    
    try:
        track_ids = recommender.mood_based_recommendations(mood, n)
        
        # Fetch track details
        tracks = []
        if spotify_client:
            for track_id in track_ids:
                track_info = spotify_client.get_track_info(track_id)
                if track_info:
                    tracks.append(track_info)
                    
        return jsonify({'tracks': tracks, 'mood': mood})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/playlist/generate', methods=['POST'])
def generate_playlist():
    """Generate a playlist from seed tracks"""
    data = request.json
    seed_tracks = data.get('seed_tracks', [])
    length = data.get('length', 20)
    
    if not seed_tracks:
        return jsonify({'error': 'Seed tracks required'}), 400
        
    try:
        # Ensure we have features for seed tracks
        if spotify_client:
            for track_id in seed_tracks:
                if track_id not in recommender.track_features:
                    features = spotify_client.get_track_features(track_id)
                    if features:
                        recommender.set_track_features(track_id, features)
                        
        # Generate playlist
        playlist_track_ids = recommender.generate_playlist(seed_tracks, length)
        
        # Fetch track details
        tracks = []
        if spotify_client:
            for track_id in playlist_track_ids:
                track_info = spotify_client.get_track_info(track_id)
                if track_info:
                    tracks.append(track_info)
                    
        return jsonify({'tracks': tracks})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/spotify/recommendations', methods=['POST'])
def spotify_recommendations():
    """Get recommendations from Spotify API"""
    if not spotify_client:
        return jsonify({'error': 'Spotify client not available'}), 500
        
    data = request.json
    seed_tracks = data.get('seed_tracks', [])
    seed_artists = data.get('seed_artists', [])
    seed_genres = data.get('seed_genres', [])
    
    try:
        tracks = spotify_client.get_recommendations_from_seeds(
            seed_tracks=seed_tracks,
            seed_artists=seed_artists,
            seed_genres=seed_genres,
            limit=20
        )
        return jsonify({'tracks': tracks})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/genres')
def get_genres():
    """Get available genres for recommendations"""
    if not spotify_client:
        return jsonify({'genres': []})
        
    try:
        genres = spotify_client.get_available_genres()
        return jsonify({'genres': genres})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/user/preferences')
def user_preferences():
    """Get user's preferences and listening history"""
    user_id = session.get('user_id', 'default_user')
    
    preferences = recommender.user_preferences.get(user_id, {})
    history = [h for h in recommender.listening_history if h['user_id'] == user_id]
    
    # Fetch track details
    liked_tracks = []
    if spotify_client:
        for track_id, rating in sorted(preferences.items(), key=lambda x: x[1], reverse=True)[:20]:
            track_info = spotify_client.get_track_info(track_id)
            if track_info:
                track_info['rating'] = rating
                liked_tracks.append(track_info)
                
    return jsonify({
        'preferences': liked_tracks,
        'history_count': len(history)
    })


@app.route('/cache/tracks', methods=['POST'])
def cache_track_features():
    """Cache features for multiple tracks"""
    if not spotify_client:
        return jsonify({'error': 'Spotify client not available'}), 500
        
    data = request.json
    track_ids = data.get('track_ids', [])
    
    cached_count = 0
    for track_id in track_ids:
        if track_id not in recommender.track_features:
            features = spotify_client.get_track_features(track_id)
            if features:
                recommender.set_track_features(track_id, features)
                cached_count += 1
                
    return jsonify({'cached': cached_count})


@app.route('/recently-played')
def recently_played():
    """Get recently played tracks"""
    user_id = session.get('user_id', 'default_user')
    n = request.args.get('n', 20, type=int)
    
    track_ids = recommender.get_recently_played(user_id, n)
    
    # Fetch track details
    tracks = []
    if spotify_client:
        for track_id in track_ids:
            track_info = spotify_client.get_track_info(track_id)
            if track_info:
                tracks.append(track_info)
                
    return jsonify({'tracks': tracks})


@app.route('/similar/<track_id>')
def similar_tracks(track_id):
    """Find tracks similar to the given track"""
    n = request.args.get('n', 10, type=int)
    
    try:
        similar = recommender.find_similar_tracks(track_id, n)
        
        # Fetch track details
        tracks = []
        if spotify_client:
            for tid, score in similar:
                track_info = spotify_client.get_track_info(tid)
                if track_info:
                    track_info['similarity_score'] = float(score)
                    tracks.append(track_info)
                    
        return jsonify({'tracks': tracks, 'source_track_id': track_id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/filter', methods=['POST'])
def filter_tracks():
    """Filter tracks by audio feature ranges"""
    data = request.json
    filters = data.get('filters', {})
    n = data.get('n', 50)
    
    try:
        # Convert filter format: {'danceability_min': 0.6, 'danceability_max': 1.0} 
        # to {'danceability': (0.6, 1.0)}
        formatted_filters = {}
        processed_features = set()
        
        for key, value in filters.items():
            if '_min' in key:
                feature = key.replace('_min', '')
                if feature not in processed_features:
                    min_val = filters.get(f'{feature}_min', 0)
                    max_val = filters.get(f'{feature}_max', 1)
                    formatted_filters[feature] = (min_val, max_val)
                    processed_features.add(feature)
                    
        track_ids = recommender.filter_by_audio_features(formatted_filters, n)
        
        # Fetch track details
        tracks = []
        if spotify_client:
            for track_id in track_ids:
                track_info = spotify_client.get_track_info(track_id)
                if track_info:
                    tracks.append(track_info)
                    
        return jsonify({'tracks': tracks, 'filters': formatted_filters})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/statistics')
def user_statistics():
    """Get detailed user listening statistics"""
    user_id = session.get('user_id', 'default_user')
    
    try:
        stats = recommender.get_listening_statistics(user_id)
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/queue/<track_id>')
def smart_queue(track_id):
    """Generate a smart queue based on current track"""
    length = request.args.get('length', 10, type=int)
    
    try:
        queue_track_ids = recommender.create_smart_queue(track_id, length)
        
        # Fetch track details
        tracks = []
        if spotify_client:
            for tid in queue_track_ids:
                track_info = spotify_client.get_track_info(tid)
                if track_info:
                    tracks.append(track_info)
                    
        return jsonify({'queue': tracks, 'source_track_id': track_id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/compare', methods=['POST'])
def compare_tracks():
    """Compare audio features between two tracks"""
    data = request.json
    track_id1 = data.get('track_id1')
    track_id2 = data.get('track_id2')
    
    if not track_id1 or not track_id2:
        return jsonify({'error': 'Two track IDs required'}), 400
        
    try:
        comparison = recommender.compare_tracks(track_id1, track_id2)
        
        # Add track info
        if spotify_client and comparison:
            track1_info = spotify_client.get_track_info(track_id1)
            track2_info = spotify_client.get_track_info(track_id2)
            comparison['track1_info'] = track1_info
            comparison['track2_info'] = track2_info
            
        return jsonify(comparison)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/export', methods=['GET'])
def export_data():
    """Export all user data"""
    try:
        data = recommender.export_data()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/import', methods=['POST'])
def import_data():
    """Import user data"""
    try:
        data = request.json
        recommender.import_data(data)
        recommender.save_preferences(Config.USER_PREFERENCES_FILE)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    # Ensure data directory exists
    os.makedirs(Config.DATA_DIR, exist_ok=True)
    
    # Run the app
    app.run(debug=Config.DEBUG, host='0.0.0.0', port=5000)
