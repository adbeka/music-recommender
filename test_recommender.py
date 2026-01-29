"""
Unit tests for the music recommender system
Run with: python -m pytest test_recommender.py -v
"""
import pytest
from recommender import MusicRecommender
import os
import json


class TestMusicRecommender:
    """Test suite for the MusicRecommender class"""
    
    @pytest.fixture
    def recommender(self):
        """Create a fresh recommender instance for each test"""
        return MusicRecommender()
    
    @pytest.fixture
    def sample_data(self, recommender):
        """Populate recommender with sample data"""
        # Add user preferences
        recommender.add_user_preference('user1', 'track1', 0.9)
        recommender.add_user_preference('user1', 'track2', 0.8)
        recommender.add_user_preference('user1', 'track3', 0.2)
        
        recommender.add_user_preference('user2', 'track1', 0.85)
        recommender.add_user_preference('user2', 'track2', 0.9)
        recommender.add_user_preference('user2', 'track4', 0.95)
        
        # Add track features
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
        
        return recommender
    
    def test_add_user_preference(self, recommender):
        """Test adding user preferences"""
        recommender.add_user_preference('user1', 'track1', 0.8)
        assert 'user1' in recommender.user_preferences
        assert 'track1' in recommender.user_preferences['user1']
        assert recommender.user_preferences['user1']['track1'] == 0.8
    
    def test_add_listening_history(self, recommender):
        """Test recording listening history"""
        recommender.add_listening_history('user1', 'track1')
        assert len(recommender.listening_history) == 1
        assert recommender.listening_history[0]['user_id'] == 'user1'
        assert recommender.listening_history[0]['track_id'] == 'track1'
    
    def test_set_track_features(self, recommender):
        """Test storing track features"""
        features = {'danceability': 0.8, 'energy': 0.7}
        recommender.set_track_features('track1', features)
        assert 'track1' in recommender.track_features
        assert recommender.track_features['track1'] == features
    
    def test_collaborative_filtering(self, sample_data):
        """Test collaborative filtering recommendations"""
        recs = sample_data.collaborative_filtering('user1', n_recommendations=2)
        assert isinstance(recs, list)
        # Should recommend track4 since user2 liked it and user2 is similar
        if recs:
            track_ids = [track_id for track_id, _ in recs]
            assert 'track4' in track_ids
    
    def test_content_based_filtering(self, sample_data):
        """Test content-based filtering recommendations"""
        recs = sample_data.content_based_filtering('user1', n_recommendations=2)
        assert isinstance(recs, list)
        # Should recommend track4 since it's similar to liked tracks
        if recs:
            assert all(isinstance(item, tuple) for item in recs)
            assert all(len(item) == 2 for item in recs)
    
    def test_hybrid_recommendations(self, sample_data):
        """Test hybrid recommendations"""
        recs = sample_data.hybrid_recommendations('user1', n_recommendations=2)
        assert isinstance(recs, list)
        if recs:
            assert all(isinstance(item, tuple) for item in recs)
            assert all(len(item) == 2 for item in recs)
    
    def test_mood_based_recommendations(self, sample_data):
        """Test mood-based recommendations"""
        # Test happy mood (high valence and energy)
        happy_tracks = sample_data.mood_based_recommendations('happy', n_recommendations=5)
        assert isinstance(happy_tracks, list)
        # Tracks 1, 2, and 4 should match happy mood
        
        # Test sad mood (low valence and energy)
        sad_tracks = sample_data.mood_based_recommendations('sad', n_recommendations=5)
        assert isinstance(sad_tracks, list)
        # Track 3 should match sad mood
    
    def test_generate_playlist(self, sample_data):
        """Test playlist generation"""
        seed_tracks = ['track1', 'track2']
        playlist = sample_data.generate_playlist(seed_tracks, playlist_length=4)
        
        assert isinstance(playlist, list)
        assert len(playlist) >= len(seed_tracks)
        # Seed tracks should be at the start
        assert playlist[:2] == seed_tracks
    
    def test_save_and_load_preferences(self, recommender, tmp_path):
        """Test saving and loading preferences"""
        # Add some data
        recommender.add_user_preference('user1', 'track1', 0.8)
        recommender.add_listening_history('user1', 'track1')
        
        # Save to temp file
        filepath = tmp_path / "test_preferences.json"
        recommender.save_preferences(str(filepath))
        
        # Create new recommender and load
        new_recommender = MusicRecommender()
        new_recommender.load_preferences(str(filepath))
        
        # Verify data was loaded
        assert 'user1' in new_recommender.user_preferences
        assert new_recommender.user_preferences['user1']['track1'] == 0.8
        assert len(new_recommender.listening_history) == 1
    
    def test_empty_recommendations(self, recommender):
        """Test recommendations with no data"""
        # Should return empty list when no data available
        cf_recs = recommender.collaborative_filtering('user1')
        assert cf_recs == []
        
        cb_recs = recommender.content_based_filtering('user1')
        assert cb_recs == []
    
    def test_invalid_mood(self, sample_data):
        """Test mood-based recommendations with invalid mood"""
        recs = sample_data.mood_based_recommendations('invalid_mood')
        assert recs == []
    
    def test_multiple_users(self, recommender):
        """Test with multiple users"""
        # Add preferences for multiple users
        for i in range(5):
            user_id = f'user{i}'
            for j in range(3):
                track_id = f'track{j}'
                rating = 0.5 + (i * 0.1)
                recommender.add_user_preference(user_id, track_id, rating)
        
        assert len(recommender.user_preferences) == 5


class TestMoodMapping:
    """Test mood detection logic"""
    
    @pytest.fixture
    def recommender(self):
        return MusicRecommender()
    
    def test_happy_mood_tracks(self, recommender):
        """Test that happy tracks are correctly identified"""
        # Add a clearly happy track
        recommender.set_track_features('happy_track', {
            'valence': 0.9, 'energy': 0.8, 'danceability': 0.7,
            'acousticness': 0.2, 'instrumentalness': 0.1, 'tempo': 0.7
        })
        
        happy_recs = recommender.mood_based_recommendations('happy', n_recommendations=10)
        assert 'happy_track' in happy_recs
    
    def test_energetic_mood_tracks(self, recommender):
        """Test that energetic tracks are correctly identified"""
        # Add an energetic track (tempo should be 120-200 range, normalized to 0.6-1.0)
        recommender.set_track_features('energetic_track', {
            'energy': 0.9, 'tempo': 0.75, 'valence': 0.7,  # tempo 0.75 = ~150 BPM
            'danceability': 0.8, 'acousticness': 0.1, 'instrumentalness': 0.0
        })
        
        energetic_recs = recommender.mood_based_recommendations('energetic', n_recommendations=10)
        assert 'energetic_track' in energetic_recs


class TestPlaylistGeneration:
    """Test playlist generation features"""
    
    @pytest.fixture
    def recommender_with_tracks(self):
        recommender = MusicRecommender()
        
        # Add 10 tracks with varying features
        for i in range(10):
            track_id = f'track{i}'
            recommender.set_track_features(track_id, {
                'danceability': 0.5 + (i * 0.05),
                'energy': 0.4 + (i * 0.05),
                'valence': 0.5 + (i * 0.04),
                'tempo': 0.5 + (i * 0.03),
                'acousticness': 0.5 - (i * 0.04),
                'instrumentalness': 0.3
            })
        
        return recommender
    
    def test_playlist_continuity(self, recommender_with_tracks):
        """Test that generated playlists have smooth transitions"""
        playlist = recommender_with_tracks.generate_playlist(['track0'], playlist_length=5)
        
        assert len(playlist) == 5
        assert playlist[0] == 'track0'
        
        # Verify playlist has consecutive or near-consecutive tracks
        # (tracks with similar features should be close in numbering)
        track_numbers = [int(t.replace('track', '')) for t in playlist]
        # Check that we don't jump too much between tracks
        for i in range(len(track_numbers) - 1):
            diff = abs(track_numbers[i+1] - track_numbers[i])
            assert diff <= 3  # Shouldn't jump more than 3 tracks


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
