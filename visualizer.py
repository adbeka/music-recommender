"""
Visualization module for analyzing music preferences and listening patterns
"""
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Dict, List
import io
import base64


class MusicVisualizer:
    """Create visualizations for music data analysis"""
    
    def __init__(self):
        # Set style
        sns.set_style("darkgrid")
        plt.rcParams['figure.facecolor'] = '#282828'
        plt.rcParams['axes.facecolor'] = '#282828'
        plt.rcParams['text.color'] = 'white'
        plt.rcParams['axes.labelcolor'] = 'white'
        plt.rcParams['xtick.color'] = 'white'
        plt.rcParams['ytick.color'] = 'white'
        plt.rcParams['axes.edgecolor'] = 'white'
        
    def plot_to_base64(self, fig):
        """Convert matplotlib figure to base64 string"""
        buffer = io.BytesIO()
        fig.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        plt.close(fig)
        return f"data:image/png;base64,{image_base64}"
        
    def create_feature_radar(self, features: Dict[str, float]) -> str:
        """
        Create a radar chart showing audio features
        
        Args:
            features: Dictionary of audio features
            
        Returns:
            Base64 encoded image
        """
        feature_names = ['Danceability', 'Energy', 'Valence', 'Acousticness', 'Instrumentalness']
        values = [features.get(f.lower(), 0) for f in feature_names]
        
        # Number of variables
        num_vars = len(feature_names)
        
        # Compute angle for each axis
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        values += values[:1]
        angles += angles[:1]
        
        # Create plot
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))
        ax.plot(angles, values, 'o-', linewidth=2, color='#1DB954')
        ax.fill(angles, values, alpha=0.25, color='#1DB954')
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(feature_names)
        ax.set_ylim(0, 1)
        ax.set_title('Audio Features Profile', pad=20, fontsize=14, fontweight='bold')
        ax.grid(True)
        
        return self.plot_to_base64(fig)
        
    def create_listening_history_chart(self, history: List[Dict]) -> str:
        """
        Create a timeline chart of listening history
        
        Args:
            history: List of listening events
            
        Returns:
            Base64 encoded image
        """
        if not history:
            return None
            
        df = pd.DataFrame(history)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['date'] = df['timestamp'].dt.date
        
        # Count listens per day
        daily_counts = df.groupby('date').size()
        
        fig, ax = plt.subplots(figsize=(12, 5))
        daily_counts.plot(kind='bar', ax=ax, color='#1DB954')
        ax.set_title('Listening Activity Over Time', fontsize=14, fontweight='bold')
        ax.set_xlabel('Date')
        ax.set_ylabel('Number of Tracks')
        plt.xticks(rotation=45)
        
        return self.plot_to_base64(fig)
        
    def create_preference_distribution(self, preferences: Dict[str, float]) -> str:
        """
        Create a histogram showing rating distribution
        
        Args:
            preferences: Dictionary of track IDs to ratings
            
        Returns:
            Base64 encoded image
        """
        if not preferences:
            return None
            
        ratings = list(preferences.values())
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(ratings, bins=20, color='#1DB954', edgecolor='white', alpha=0.7)
        ax.set_title('Rating Distribution', fontsize=14, fontweight='bold')
        ax.set_xlabel('Rating')
        ax.set_ylabel('Number of Tracks')
        ax.axvline(np.mean(ratings), color='red', linestyle='--', label=f'Mean: {np.mean(ratings):.2f}')
        ax.legend()
        
        return self.plot_to_base64(fig)
        
    def create_feature_comparison(self, liked_features: List[Dict], 
                                  disliked_features: List[Dict]) -> str:
        """
        Compare audio features between liked and disliked songs
        
        Args:
            liked_features: List of feature dictionaries for liked songs
            disliked_features: List of feature dictionaries for disliked songs
            
        Returns:
            Base64 encoded image
        """
        if not liked_features or not disliked_features:
            return None
            
        feature_names = ['danceability', 'energy', 'valence', 'acousticness', 'instrumentalness']
        
        liked_means = [np.mean([f.get(name, 0) for f in liked_features]) for name in feature_names]
        disliked_means = [np.mean([f.get(name, 0) for f in disliked_features]) for name in feature_names]
        
        x = np.arange(len(feature_names))
        width = 0.35
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.bar(x - width/2, liked_means, width, label='Liked', color='#1DB954')
        ax.bar(x + width/2, disliked_means, width, label='Disliked', color='#E22134')
        
        ax.set_xlabel('Audio Features')
        ax.set_ylabel('Average Value')
        ax.set_title('Audio Feature Comparison: Liked vs Disliked', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels([name.capitalize() for name in feature_names])
        ax.legend()
        ax.set_ylim(0, 1)
        
        return self.plot_to_base64(fig)
        
    def create_mood_distribution(self, track_features: Dict[str, Dict]) -> str:
        """
        Create a scatter plot showing mood distribution (valence vs energy)
        
        Args:
            track_features: Dictionary of track IDs to feature dictionaries
            
        Returns:
            Base64 encoded image
        """
        if not track_features:
            return None
            
        valences = []
        energies = []
        
        for features in track_features.values():
            valences.append(features.get('valence', 0))
            energies.append(features.get('energy', 0))
            
        fig, ax = plt.subplots(figsize=(10, 8))
        scatter = ax.scatter(valences, energies, c='#1DB954', alpha=0.6, s=50)
        
        # Add quadrant labels
        ax.axhline(0.5, color='white', linestyle='--', alpha=0.3)
        ax.axvline(0.5, color='white', linestyle='--', alpha=0.3)
        
        ax.text(0.75, 0.75, 'Happy & Energetic', fontsize=10, alpha=0.7)
        ax.text(0.25, 0.75, 'Sad & Energetic', fontsize=10, alpha=0.7)
        ax.text(0.75, 0.25, 'Happy & Calm', fontsize=10, alpha=0.7)
        ax.text(0.25, 0.25, 'Sad & Calm', fontsize=10, alpha=0.7)
        
        ax.set_xlabel('Valence (Happiness)', fontsize=12)
        ax.set_ylabel('Energy', fontsize=12)
        ax.set_title('Mood Distribution of Your Music', fontsize=14, fontweight='bold')
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        
        return self.plot_to_base64(fig)
        
    def create_recommendation_confidence(self, recommendations: List[tuple]) -> str:
        """
        Create a bar chart showing recommendation confidence scores
        
        Args:
            recommendations: List of (track_id, score) tuples
            
        Returns:
            Base64 encoded image
        """
        if not recommendations:
            return None
            
        track_ids = [f"Track {i+1}" for i in range(len(recommendations))]
        scores = [score for _, score in recommendations]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        bars = ax.barh(track_ids, scores, color='#1DB954')
        
        # Color gradient based on score
        for i, bar in enumerate(bars):
            bar.set_alpha(0.5 + 0.5 * (scores[i] / max(scores)))
            
        ax.set_xlabel('Confidence Score')
        ax.set_ylabel('Recommended Tracks')
        ax.set_title('Recommendation Confidence', fontsize=14, fontweight='bold')
        ax.invert_yaxis()
        
        return self.plot_to_base64(fig)
        
    def create_genre_analysis(self, genres: Dict[str, int]) -> str:
        """
        Create a pie chart showing genre distribution
        
        Args:
            genres: Dictionary of genre names to counts
            
        Returns:
            Base64 encoded image
        """
        if not genres:
            return None
            
        # Get top 8 genres
        sorted_genres = sorted(genres.items(), key=lambda x: x[1], reverse=True)[:8]
        labels = [g[0] for g in sorted_genres]
        sizes = [g[1] for g in sorted_genres]
        
        # Create color palette
        colors = plt.cm.Greens(np.linspace(0.4, 0.9, len(labels)))
        
        fig, ax = plt.subplots(figsize=(10, 8))
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                           colors=colors, startangle=90)
        
        # Make text white
        for text in texts:
            text.set_color('white')
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            
        ax.set_title('Music Genre Distribution', fontsize=14, fontweight='bold', pad=20)
        
        return self.plot_to_base64(fig)
