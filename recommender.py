"""
Core recommendation engine with multiple algorithms
"""
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import normalize
from typing import List, Dict, Tuple, Optional
import json
from datetime import datetime


class MusicRecommender:
    """Main recommendation engine supporting multiple algorithms"""
    
    def __init__(self):
        self.user_preferences = {}
        self.track_features = {}
        self.listening_history = []
        
    def add_user_preference(self, user_id: str, track_id: str, rating: float):
        """Add or update user preference for a track"""
        if user_id not in self.user_preferences:
            self.user_preferences[user_id] = {}
        self.user_preferences[user_id][track_id] = rating
        
    def add_listening_history(self, user_id: str, track_id: str, timestamp: Optional[str] = None):
        """Record a listening event"""
        if timestamp is None:
            timestamp = datetime.now().isoformat()
        self.listening_history.append({
            'user_id': user_id,
            'track_id': track_id,
            'timestamp': timestamp
        })
        
    def set_track_features(self, track_id: str, features: Dict):
        """Store audio features for a track"""
        self.track_features[track_id] = features
        
    def collaborative_filtering(self, user_id: str, n_recommendations: int = 10) -> List[Tuple[str, float]]:
        """
        Recommend tracks based on similar users' preferences
        Uses user-user collaborative filtering
        """
        if user_id not in self.user_preferences or not self.user_preferences[user_id]:
            return []
            
        # Build user-item matrix
        all_users = list(self.user_preferences.keys())
        all_tracks = set()
        for prefs in self.user_preferences.values():
            all_tracks.update(prefs.keys())
        all_tracks = list(all_tracks)
        
        if len(all_users) < 2:
            return []
        
        # Create rating matrix
        user_item_matrix = np.zeros((len(all_users), len(all_tracks)))
        user_idx_map = {u: i for i, u in enumerate(all_users)}
        track_idx_map = {t: i for i, t in enumerate(all_tracks)}
        
        for uid, prefs in self.user_preferences.items():
            for tid, rating in prefs.items():
                user_item_matrix[user_idx_map[uid], track_idx_map[tid]] = rating
                
        # Calculate user similarity
        user_similarity = cosine_similarity(user_item_matrix)
        target_user_idx = user_idx_map[user_id]
        
        # Find similar users
        similarities = user_similarity[target_user_idx]
        
        # Get recommendations based on similar users
        recommendations = {}
        target_tracks = set(self.user_preferences[user_id].keys())
        
        for other_idx, similarity in enumerate(similarities):
            if other_idx == target_user_idx or similarity <= 0:
                continue
                
            other_user = all_users[other_idx]
            for track_id, rating in self.user_preferences[other_user].items():
                if track_id not in target_tracks:
                    if track_id not in recommendations:
                        recommendations[track_id] = 0
                    recommendations[track_id] += similarity * rating
                    
        # Sort and return top recommendations
        sorted_recs = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        return sorted_recs[:n_recommendations]
        
    def content_based_filtering(self, user_id: str, n_recommendations: int = 10) -> List[Tuple[str, float]]:
        """
        Recommend tracks based on audio features similarity
        """
        if user_id not in self.user_preferences or not self.user_preferences[user_id]:
            return []
            
        # Get user's liked tracks
        liked_tracks = [tid for tid, rating in self.user_preferences[user_id].items() if rating >= 0.7]
        
        if not liked_tracks:
            return []
            
        # Calculate average feature vector of liked tracks
        feature_keys = ['danceability', 'energy', 'valence', 'acousticness', 'instrumentalness', 'tempo']
        liked_features = []
        
        for track_id in liked_tracks:
            if track_id in self.track_features:
                features = self.track_features[track_id]
                feature_vector = [features.get(key, 0) for key in feature_keys]
                liked_features.append(feature_vector)
                
        if not liked_features:
            return []
            
        avg_liked_features = np.mean(liked_features, axis=0).reshape(1, -1)
        
        # Compare with all other tracks
        recommendations = {}
        for track_id, features in self.track_features.items():
            if track_id not in self.user_preferences[user_id]:
                feature_vector = np.array([features.get(key, 0) for key in feature_keys]).reshape(1, -1)
                similarity = cosine_similarity(avg_liked_features, feature_vector)[0][0]
                recommendations[track_id] = similarity
                
        # Sort and return top recommendations
        sorted_recs = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        return sorted_recs[:n_recommendations]
        
    def mood_based_recommendations(self, mood: str, n_recommendations: int = 10) -> List[str]:
        """
        Recommend tracks based on mood
        Moods: happy, sad, energetic, calm, party, focus
        """
        mood_features = {
            'happy': {'valence': (0.6, 1.0), 'energy': (0.5, 1.0)},
            'sad': {'valence': (0.0, 0.4), 'energy': (0.0, 0.5)},
            'energetic': {'energy': (0.7, 1.0), 'tempo': (0.6, 1.0)},  # normalized tempo
            'calm': {'energy': (0.0, 0.4), 'acousticness': (0.5, 1.0)},
            'party': {'danceability': (0.7, 1.0), 'energy': (0.6, 1.0)},
            'focus': {'instrumentalness': (0.5, 1.0), 'energy': (0.3, 0.7)}
        }
        
        if mood not in mood_features:
            return []
            
        criteria = mood_features[mood]
        matching_tracks = []
        
        for track_id, features in self.track_features.items():
            matches = True
            for feature, (min_val, max_val) in criteria.items():
                if feature not in features or not (min_val <= features[feature] <= max_val):
                    matches = False
                    break
            if matches:
                # Calculate score based on how well it matches
                score = sum(features.get(f, 0) for f in criteria.keys())
                matching_tracks.append((track_id, score))
                
        # Sort by score and return top recommendations
        matching_tracks.sort(key=lambda x: x[1], reverse=True)
        return [track_id for track_id, _ in matching_tracks[:n_recommendations]]
        
    def hybrid_recommendations(self, user_id: str, n_recommendations: int = 10, 
                              cf_weight: float = 0.5, cb_weight: float = 0.5) -> List[Tuple[str, float]]:
        """
        Hybrid approach combining collaborative and content-based filtering
        """
        cf_recs = dict(self.collaborative_filtering(user_id, n_recommendations * 2))
        cb_recs = dict(self.content_based_filtering(user_id, n_recommendations * 2))
        
        # Combine recommendations
        all_tracks = set(cf_recs.keys()) | set(cb_recs.keys())
        hybrid_scores = {}
        
        for track_id in all_tracks:
            cf_score = cf_recs.get(track_id, 0)
            cb_score = cb_recs.get(track_id, 0)
            hybrid_scores[track_id] = cf_weight * cf_score + cb_weight * cb_score
            
        # Sort and return top recommendations
        sorted_recs = sorted(hybrid_scores.items(), key=lambda x: x[1], reverse=True)
        return sorted_recs[:n_recommendations]
        
    def generate_playlist(self, seed_tracks: List[str], playlist_length: int = 20) -> List[str]:
        """
        Generate a coherent playlist starting from seed tracks
        Uses audio feature similarity to create smooth transitions
        """
        if not seed_tracks or not self.track_features:
            return []
            
        playlist = seed_tracks.copy()
        available_tracks = [tid for tid in self.track_features.keys() if tid not in playlist]
        
        feature_keys = ['danceability', 'energy', 'valence', 'tempo']
        
        while len(playlist) < playlist_length and available_tracks:
            # Get features of last track in playlist
            last_track = playlist[-1]
            if last_track not in self.track_features:
                break
                
            last_features = np.array([
                self.track_features[last_track].get(key, 0) for key in feature_keys
            ]).reshape(1, -1)
            
            # Find most similar available track
            best_track = None
            best_similarity = -1
            
            for track_id in available_tracks:
                if track_id in self.track_features:
                    features = np.array([
                        self.track_features[track_id].get(key, 0) for key in feature_keys
                    ]).reshape(1, -1)
                    similarity = cosine_similarity(last_features, features)[0][0]
                    
                    if similarity > best_similarity:
                        best_similarity = similarity
                        best_track = track_id
                        
            if best_track:
                playlist.append(best_track)
                available_tracks.remove(best_track)
            else:
                break
                
        return playlist
        
    def save_preferences(self, filepath: str):
        """Save user preferences to file"""
        data = {
            'user_preferences': self.user_preferences,
            'listening_history': self.listening_history
        }
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
            
    def load_preferences(self, filepath: str):
        """Load user preferences from file"""
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                self.user_preferences = data.get('user_preferences', {})
                self.listening_history = data.get('listening_history', [])
        except FileNotFoundError:
            pass
