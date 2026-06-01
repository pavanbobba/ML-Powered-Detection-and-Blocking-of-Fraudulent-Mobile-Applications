# Fraud Detection Dataset Documentation

## Overview
The fraud detection system uses a **synthetically generated dataset** of 1,000 app samples for training the machine learning model. This dataset simulates real-world app characteristics to identify potentially fraudulent applications.

## Dataset Statistics
- **Total samples**: 1,000
- **Fraudulent apps**: 288 (28.8%)
- **Legitimate apps**: 712 (71.2%)
- **Features**: 12 numerical features
- **File size**: 174 KB (CSV format)

## Feature Descriptions

| Feature | Description | Range/Type | Fraud Indicators |
|---------|-------------|------------|------------------|
| `app_rating` | App store rating (1-5 stars) | 1.0 - 5.0 | Very low (<2) or suspiciously high (>4.9) |
| `review_count` | Total number of user reviews | 1 - 100,000+ | Very few reviews combined with high ratings |
| `developer_apps_count` | Number of apps by same developer | 1 - 50+ | New developers (1-3 apps) have higher risk |
| `app_size_mb` | App size in megabytes | 0.5 - 500 MB | Extremely small (<2MB) or large (>200MB) |
| `days_since_last_update` | Days since last app update | 0 - 600+ | Apps not updated recently (>200 days) |
| `review_sentiment_score` | Sentiment analysis of reviews | -1.0 to 1.0 | Artificially positive (>0.8) or very negative (<-0.3) |
| `developer_reputation_score` | Developer's overall reputation | 0.0 - 1.0 | Low reputation (<0.4) indicates risk |
| `category_risk_score` | Risk level of app category | 0.0 - 0.8 | Finance/Banking (0.4), Social (0.25), Games (0.15) |
| `permission_count` | Number of permissions requested | 1 - 30+ | Too few (<5) or excessive (>20) permissions |
| `downloads_count` | Estimated download count | 1 - 10M+ | Low downloads relative to reviews |
| `rating_distribution_variance` | Variance in rating distribution | 0.1 - 1.5 | High variance (>0.8) suggests fake ratings |
| `review_length_avg` | Average length of reviews | 10 - 200 chars | Very short (<50) or very long (>150) reviews |

## Target Variable
- `is_fraud`: Binary classification (0 = Legitimate, 1 = Fraudulent)

## Fraud Detection Logic

### Legitimate Apps (70% of data)
- **Ratings**: Normally distributed around 4.2 ± 0.8
- **Reviews**: Log-normal distribution with many reviews
- **Developer**: Established developers with multiple apps
- **Updates**: Regularly updated (< 60 days average)
- **Sentiment**: Moderately positive (0.3 ± 0.2)

### Fraudulent Apps (30% of data)
- **Ratings**: Bimodal - either very low (1-2.5) or suspiciously high (4.8-5.0)
- **Reviews**: Few reviews or artificial review patterns
- **Developer**: New developers (1-3 apps only)
- **Updates**: Infrequently updated (> 200 days)
- **Sentiment**: Either artificially positive (> 0.8) or very negative (< -0.3)
- **Size**: Unusually small (< 2MB) or large (> 200MB)
- **Permissions**: Abnormal permission requests (too few or too many)

## Data Generation Method

The dataset is created using statistical distributions to simulate realistic app characteristics:

1. **Category Assignment**: Apps assigned to categories with different base risk scores
2. **Correlated Features**: Rating, reviews, and downloads are correlated realistically
3. **Fraud Indicators**: Multiple suspicious patterns combined for fraud classification
4. **Noise Addition**: Random variation added to prevent overfitting

## Model Performance
- **Accuracy**: 100% (on synthetic data)
- **Precision**: 100% 
- **Recall**: 100%

*Note: High performance is expected on synthetic data. Real-world performance would likely be lower.*

## Usage
This dataset can be used to:
- Train fraud detection models
- Experiment with different ML algorithms
- Validate fraud detection approaches
- Understand app risk factors

## Limitations
- **Synthetic Data**: Not based on real app store data
- **Simplified Patterns**: Real fraud patterns may be more complex
- **Perfect Separation**: Features may be too clearly separated
- **Missing Features**: Real-world factors like user behavior patterns not included