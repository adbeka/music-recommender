# Contributing to Music Recommender

Thank you for your interest in contributing to the Music Recommender project! 🎵

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear, descriptive title
- Steps to reproduce the bug
- Expected behavior vs actual behavior
- Your environment (OS, Python version, etc.)
- Any relevant logs or screenshots

### Suggesting Features

We welcome feature suggestions! Please create an issue with:
- A clear description of the feature
- Why it would be useful
- Potential implementation approach (optional)

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/adbeka/music-recommender.git
   cd music-recommender
   ```

2. **Create a new branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clean, readable code
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation as needed

4. **Test your changes**
   ```bash
   # Run tests
   python -m pytest test_recommender.py -v
   
   # Test the app
   python app.py
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: your feature description"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Describe your changes clearly

## Development Setup

1. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your Spotify credentials
   ```

4. **Generate sample data (optional)**
   ```bash
   python generate_sample_data.py
   ```

5. **Run tests**
   ```bash
   python -m pytest test_recommender.py -v
   ```

## Code Style Guidelines

### Python Code
- Follow PEP 8 style guide
- Use meaningful variable names
- Write docstrings for functions and classes
- Keep functions focused and small
- Use type hints where appropriate

Example:
```python
def calculate_similarity(features1: Dict[str, float], 
                        features2: Dict[str, float]) -> float:
    """
    Calculate cosine similarity between two feature vectors.
    
    Args:
        features1: First feature dictionary
        features2: Second feature dictionary
        
    Returns:
        Similarity score between 0 and 1
    """
    # Implementation here
    pass
```

### JavaScript Code
- Use const/let instead of var
- Use meaningful variable names
- Add comments for complex logic
- Follow existing code structure

### CSS
- Use CSS variables for colors
- Keep selectors specific but not overly nested
- Group related styles together
- Add comments for major sections

## Project Structure

```
music-recommender/
├── app.py                    # Main Flask application
├── recommender.py            # Core recommendation algorithms
├── spotify_client.py         # Spotify API integration
├── visualizer.py            # Data visualization
├── config.py                # Configuration
├── test_recommender.py      # Unit tests
├── demo.py                  # Demo script
├── generate_sample_data.py  # Sample data generator
├── static/
│   ├── css/style.css       # Styles
│   └── js/app.js           # Frontend JavaScript
└── templates/
    └── index.html          # Main template
```

## Areas for Contribution

### 🎯 High Priority
- [ ] Add user authentication and multi-user support
- [ ] Implement more advanced ML algorithms (matrix factorization, neural networks)
- [ ] Add export to Spotify playlist functionality
- [ ] Create mobile-responsive design improvements
- [ ] Add comprehensive error handling

### 🌟 New Features
- [ ] Artist-based recommendations
- [ ] Genre exploration tools
- [ ] Social features (share recommendations, collaborative playlists)
- [ ] Integration with other music services (Apple Music, YouTube Music)
- [ ] Real-time listening party features
- [ ] Advanced analytics dashboard

### 🐛 Known Issues
- [ ] Improve recommendation accuracy with sparse data
- [ ] Optimize playlist generation for larger catalogs
- [ ] Better handling of API rate limits
- [ ] Cache management for track features

### 📚 Documentation
- [ ] Add video tutorials
- [ ] Create API documentation
- [ ] Write deployment guide
- [ ] Add more code examples

### 🧪 Testing
- [ ] Increase test coverage
- [ ] Add integration tests
- [ ] Performance benchmarks
- [ ] Load testing

## Testing Guidelines

### Writing Tests
- Test one thing at a time
- Use descriptive test names
- Include both positive and negative test cases
- Mock external dependencies (Spotify API)

Example:
```python
def test_collaborative_filtering_with_similar_users(self, sample_data):
    """Test that CF recommends tracks liked by similar users"""
    recs = sample_data.collaborative_filtering('user1', n_recommendations=5)
    
    assert len(recs) > 0
    assert all(isinstance(r, tuple) for r in recs)
    # Add more specific assertions
```

### Running Tests
```bash
# Run all tests
python -m pytest test_recommender.py -v

# Run specific test
python -m pytest test_recommender.py::TestMusicRecommender::test_name -v

# Run with coverage
python -m pytest test_recommender.py --cov=recommender --cov-report=html
```

## Git Commit Messages

Use clear, descriptive commit messages:

- **Add**: New feature or file
  - `Add: mood-based recommendation endpoint`
- **Fix**: Bug fix
  - `Fix: resolve division by zero in similarity calculation`
- **Update**: Modify existing feature
  - `Update: improve playlist generation algorithm`
- **Refactor**: Code restructuring
  - `Refactor: simplify recommendation logic`
- **Docs**: Documentation changes
  - `Docs: add API endpoint examples`
- **Test**: Add or modify tests
  - `Test: add unit tests for hybrid recommendations`
- **Style**: Code style/formatting
  - `Style: format code with black`

## Questions?

Feel free to:
- Open an issue for discussion
- Join our community chat (if available)
- Email the maintainers

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

Thank you for contributing! 🎉
