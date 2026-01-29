"""
Spotify API integration for fetching real music data
"""
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials
from typing import List, Dict, Optional
import json
import os
from config import Config


class SpotifyClient:
    """Wrapper for Spotify API interactions"""
    
    def __init__(self, use_auth: bool = False):
        """
        Initialize Spotify client
        
        Args:
            use_auth: If True, use OAuth for user-specific features
                     If False, use client credentials for general search
        """
        self.use_auth = use_auth
        
        if use_auth:
            self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
                client_id=Config.SPOTIFY_CLIENT_ID,
                client_secret=Config.SPOTIFY_CLIENT_SECRET,
                redirect_uri=Config.SPOTIFY_REDIRECT_URI,
                scope="user-library-read user-top-read playlist-modify-public playlist-modify-private"
            ))
        else:
            self.sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
                client_id=Config.SPOTIFY_CLIENT_ID,
                client_secret=Config.SPOTIFY_CLIENT_SECRET
            ))
            
    def search_tracks(self, query: str, limit: int = 20) -> List[Dict]:
        """
        Search for tracks on Spotify
        
        Args:
            query: Search query string
            limit: Maximum number of results
            
        Returns:
            List of track dictionaries
        """
        results = self.sp.search(q=query, type='track', limit=limit)
        tracks = []
        
        for item in results['tracks']['items']:
            track = {
                'id': item['id'],
                'name': item['name'],
                'artists': [artist['name'] for artist in item['artists']],
                'album': item['album']['name'],
                'duration_ms': item['duration_ms'],
                'preview_url': item['preview_url'],
                'external_url': item['external_urls']['spotify'],
                'image_url': item['album']['images'][0]['url'] if item['album']['images'] else None
            }
            tracks.append(track)
            
        return tracks
        
    def get_track_features(self, track_id: str) -> Optional[Dict]:
        """
        Get audio features for a track
        
        Args:
            track_id: Spotify track ID
            
        Returns:
            Dictionary of audio features
        """
        try:
            features = self.sp.audio_features(track_id)[0]
            if features:
                return {
                    'danceability': features['danceability'],
                    'energy': features['energy'],
                    'valence': features['valence'],
                    'tempo': features['tempo'] / 200.0,  # Normalize tempo
                    'acousticness': features['acousticness'],
                    'instrumentalness': features['instrumentalness'],
                    'loudness': (features['loudness'] + 60) / 60.0,  # Normalize loudness
                    'speechiness': features['speechiness'],
                    'liveness': features['liveness']
                }
        except Exception as e:
            print(f"Error fetching features for {track_id}: {e}")
        return None
        
    def get_track_info(self, track_id: str) -> Optional[Dict]:
        """Get detailed track information"""
        try:
            track = self.sp.track(track_id)
            return {
                'id': track['id'],
                'name': track['name'],
                'artists': [artist['name'] for artist in track['artists']],
                'album': track['album']['name'],
                'duration_ms': track['duration_ms'],
                'preview_url': track['preview_url'],
                'external_url': track['external_urls']['spotify'],
                'image_url': track['album']['images'][0]['url'] if track['album']['images'] else None,
                'popularity': track['popularity']
            }
        except Exception as e:
            print(f"Error fetching track info for {track_id}: {e}")
        return None
        
    def get_recommendations_from_seeds(self, seed_tracks: List[str] = None, 
                                      seed_artists: List[str] = None,
                                      seed_genres: List[str] = None,
                                      limit: int = 20,
                                      **kwargs) -> List[Dict]:
        """
        Get recommendations from Spotify's recommendation engine
        
        Args:
            seed_tracks: List of track IDs
            seed_artists: List of artist IDs
            seed_genres: List of genre names
            limit: Number of recommendations
            **kwargs: Additional target audio features (e.g., target_danceability=0.8)
            
        Returns:
            List of recommended tracks
        """
        try:
            results = self.sp.recommendations(
                seed_tracks=seed_tracks,
                seed_artists=seed_artists,
                seed_genres=seed_genres,
                limit=limit,
                **kwargs
            )
            
            tracks = []
            for item in results['tracks']:
                track = {
                    'id': item['id'],
                    'name': item['name'],
                    'artists': [artist['name'] for artist in item['artists']],
                    'album': item['album']['name'],
                    'preview_url': item['preview_url'],
                    'external_url': item['external_urls']['spotify'],
                    'image_url': item['album']['images'][0]['url'] if item['album']['images'] else None
                }
                tracks.append(track)
                
            return tracks
        except Exception as e:
            print(f"Error getting recommendations: {e}")
            return []
            
    def get_user_top_tracks(self, time_range: str = 'medium_term', limit: int = 20) -> List[Dict]:
        """
        Get user's top tracks (requires authentication)
        
        Args:
            time_range: 'short_term', 'medium_term', or 'long_term'
            limit: Number of tracks to return
            
        Returns:
            List of top tracks
        """
        if not self.use_auth:
            raise Exception("This method requires authentication")
            
        results = self.sp.current_user_top_tracks(time_range=time_range, limit=limit)
        tracks = []
        
        for item in results['items']:
            track = {
                'id': item['id'],
                'name': item['name'],
                'artists': [artist['name'] for artist in item['artists']],
                'album': item['album']['name'],
                'preview_url': item['preview_url'],
                'external_url': item['external_urls']['spotify'],
                'image_url': item['album']['images'][0]['url'] if item['album']['images'] else None
            }
            tracks.append(track)
            
        return tracks
        
    def create_playlist(self, user_id: str, name: str, track_ids: List[str], 
                       description: str = "", public: bool = False) -> Optional[str]:
        """
        Create a Spotify playlist (requires authentication)
        
        Args:
            user_id: Spotify user ID
            name: Playlist name
            track_ids: List of track IDs to add
            description: Playlist description
            public: Whether playlist is public
            
        Returns:
            Playlist ID if successful
        """
        if not self.use_auth:
            raise Exception("This method requires authentication")
            
        try:
            playlist = self.sp.user_playlist_create(
                user_id, 
                name, 
                public=public,
                description=description
            )
            
            # Add tracks in batches of 100
            for i in range(0, len(track_ids), 100):
                batch = track_ids[i:i+100]
                self.sp.playlist_add_items(playlist['id'], batch)
                
            return playlist['id']
        except Exception as e:
            print(f"Error creating playlist: {e}")
            return None
            
    def get_available_genres(self) -> List[str]:
        """Get list of available seed genres"""
        try:
            return self.sp.recommendation_genre_seeds()['genres']
        except Exception as e:
            print(f"Error fetching genres: {e}")
            return []
