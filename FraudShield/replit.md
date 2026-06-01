# Fraud Detection API

## Overview

This is a comprehensive fraud detection system designed to analyze mobile and desktop applications for potential security risks using machine learning. The system provides both a REST API and a Streamlit web interface to evaluate apps from Google Play Store and Apple App Store. It combines web scraping, natural language processing, and machine learning to assess fraud probability and identify risk factors in applications.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The system uses **Streamlit** as the primary web interface, providing an interactive dashboard for app analysis. The frontend runs alongside a FastAPI server in a background thread, offering both programmatic API access and user-friendly web interaction. The interface includes multiple pages for app analysis, API documentation, and system status monitoring.

### Backend Architecture
The core backend is built with **FastAPI**, providing RESTful endpoints for fraud detection analysis. The system follows a modular architecture with distinct components:

- **FraudDetector**: Main orchestration class that coordinates between scraping, machine learning, and risk analysis
- **AppStoreScraper**: Handles web scraping from Google Play Store and Apple App Store
- **FraudDetectionModel**: Implements machine learning-based fraud detection using Random Forest classifier
- **RiskAnalyzer**: Performs rule-based risk assessment and sentiment analysis

The architecture supports analysis by both app name/platform and direct app store URLs, with comprehensive error handling and logging throughout the pipeline.

### Machine Learning Pipeline
The system uses **scikit-learn** with a Random Forest classifier for fraud prediction. The model is trained on synthetic data that simulates real-world app characteristics including ratings, review counts, developer reputation, and content analysis. Feature engineering includes sentiment analysis using **TextBlob** for review processing and various risk scoring mechanisms.

### Data Processing
The system processes app metadata through multiple analytical layers:
- Web scraping extracts structured data from app stores
- Natural language processing analyzes app descriptions and reviews
- Statistical analysis evaluates rating distributions and developer patterns
- Risk scoring combines multiple factors into actionable insights

## External Dependencies

### Core Libraries
- **FastAPI**: REST API framework for backend services
- **Streamlit**: Web interface and dashboard framework
- **scikit-learn**: Machine learning algorithms and preprocessing
- **BeautifulSoup**: HTML parsing for web scraping
- **TextBlob**: Natural language processing and sentiment analysis
- **Pandas/NumPy**: Data manipulation and numerical computing
- **Requests**: HTTP client for web scraping operations

### App Store Integration
- **Google Play Store**: Web scraping integration for Android app analysis
- **Apple App Store**: Web scraping integration for iOS app analysis

The system does not currently use persistent data storage, operating primarily in-memory with cached model states. All app data is retrieved in real-time through web scraping rather than maintaining a local database.