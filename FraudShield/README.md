# Fraud Detection API

A comprehensive fraud detection system that analyzes mobile and desktop applications using machine learning to identify potential security risks.

## Features

- **Web Interface**: User-friendly Streamlit dashboard
- **REST API**: FastAPI backend with JSON endpoints
- **Machine Learning**: Random Forest classifier for fraud detection
- **App Analysis**: Works with app names and store URLs
- **Risk Assessment**: Multi-factor fraud scoring with detailed reasoning

## Installation

1. Install Python 3.11+
2. Install dependencies:
   ```bash
   pip install streamlit fastapi uvicorn pandas numpy scikit-learn textblob beautifulsoup4 requests pydantic
   ```

## Usage

### Web Interface
```bash
streamlit run app.py --server.port 5000
```
Access the web interface at http://localhost:5000

### API Server
```bash
python api.py
```
API will be available at http://localhost:8000

## API Endpoints

- `POST /analyze/name` - Analyze app by name and platform
- `POST /analyze/url` - Analyze app by store URL
- `GET /health` - Health check

## Example API Usage

```python
import requests

# Analyze by name
response = requests.post("http://localhost:8000/analyze/name", 
    json={"app_name": "WhatsApp", "platform": "android"})

# Analyze by URL
response = requests.post("http://localhost:8000/analyze/url",
    json={"app_url": "https://play.google.com/store/apps/details?id=com.whatsapp"})
```

## Environment Variables

- `OPENAI_API_KEY` - Required for enhanced AI analysis features

## Project Structure

- `app.py` - Streamlit web interface
- `api.py` - FastAPI REST API server
- `fraud_detector.py` - Main fraud detection logic
- `ml_models.py` - Machine learning models
- `scraper.py` - App store scraping functionality
- `utils.py` - Utility functions and risk analysis
- `.streamlit/config.toml` - Streamlit configuration