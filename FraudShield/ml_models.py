import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report
from textblob import TextBlob
import pickle
import os
from typing import Dict, List, Any, Tuple
import re

class FraudDetectionModel:
    def __init__(self):
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            class_weight='balanced'
        )
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.feature_names = [
            'app_rating',
            'review_count',
            'developer_apps_count', 
            'app_size_mb',
            'days_since_last_update',
            'review_sentiment_score',
            'developer_reputation_score',
            'category_risk_score',
            'permission_count',
            'downloads_count',
            'rating_distribution_variance',
            'review_length_avg'
        ]
        self.is_trained = False
        self._train_model()
    
    def _generate_training_data(self, n_samples: int = 1000) -> Tuple[pd.DataFrame, np.ndarray]:
        """
        Generate synthetic training data for the fraud detection model
        """
        np.random.seed(42)
        
        data = []
        labels = []
        
        # Categories and their base risk scores
        categories = {
            'Games': 0.1,
            'Social': 0.2,
            'Finance': 0.3,
            'Tools': 0.15,
            'Shopping': 0.25,
            'Education': 0.05,
            'Health': 0.1,
            'Business': 0.2,
            'Entertainment': 0.15,
            'Productivity': 0.1
        }
        
        for i in range(n_samples):
            # Generate legitimate apps (70% of data)
            is_fraud = np.random.random() < 0.3
            
            if not is_fraud:
                # Legitimate app characteristics
                app_rating = np.random.normal(4.2, 0.8)
                app_rating = np.clip(app_rating, 1.0, 5.0)
                
                review_count = np.random.lognormal(8, 2)
                review_count = max(10, int(review_count))
                
                developer_apps_count = np.random.poisson(5) + 1
                app_size_mb = np.random.lognormal(3, 1)
                days_since_last_update = np.random.exponential(60)
                
                review_sentiment_score = np.random.normal(0.3, 0.2)
                review_sentiment_score = np.clip(review_sentiment_score, -1, 1)
                
                developer_reputation_score = np.random.normal(0.7, 0.2)
                developer_reputation_score = np.clip(developer_reputation_score, 0, 1)
                
                category = np.random.choice(list(categories.keys()))
                category_risk_score = categories[category] + np.random.normal(0, 0.05)
                
                permission_count = np.random.poisson(8)
                downloads_count = review_count * np.random.uniform(50, 200)
                rating_distribution_variance = np.random.uniform(0.1, 0.5)
                review_length_avg = np.random.normal(120, 50)
                
            else:
                # Fraudulent app characteristics
                app_rating = np.random.choice([
                    np.random.uniform(1.0, 2.5),  # Very low ratings
                    np.random.uniform(4.8, 5.0)   # Suspiciously high ratings
                ])
                
                review_count = np.random.choice([
                    np.random.poisson(5),          # Very few reviews
                    np.random.lognormal(6, 1)      # Moderate reviews but suspicious patterns
                ])
                review_count = max(1, int(review_count))
                
                developer_apps_count = np.random.choice([1, 2, 3])  # New or few apps
                app_size_mb = np.random.choice([
                    np.random.uniform(0.5, 2),     # Suspiciously small
                    np.random.uniform(200, 500)    # Suspiciously large
                ])
                
                days_since_last_update = np.random.exponential(200)  # Not updated recently
                
                review_sentiment_score = np.random.choice([
                    np.random.normal(-0.3, 0.2),   # Negative sentiment
                    np.random.normal(0.8, 0.1)     # Artificially positive
                ])
                review_sentiment_score = np.clip(review_sentiment_score, -1, 1)
                
                developer_reputation_score = np.random.uniform(0.1, 0.4)  # Low reputation
                
                category = np.random.choice(list(categories.keys()))
                category_risk_score = categories[category] + np.random.uniform(0.2, 0.5)
                
                permission_count = np.random.choice([
                    np.random.poisson(3),          # Too few permissions
                    np.random.poisson(25)          # Too many permissions
                ])
                
                downloads_count = review_count * np.random.uniform(5, 30)  # Low download to review ratio
                rating_distribution_variance = np.random.uniform(0.8, 1.5)  # High variance
                review_length_avg = np.random.choice([
                    np.random.normal(30, 10),      # Very short reviews
                    np.random.normal(200, 20)      # Very long reviews
                ])
            
            # Ensure non-negative values
            review_count = max(1, review_count)
            developer_apps_count = max(1, developer_apps_count)
            app_size_mb = max(0.1, app_size_mb)
            days_since_last_update = max(0, days_since_last_update)
            permission_count = max(1, permission_count)
            downloads_count = max(1, downloads_count)
            rating_distribution_variance = max(0.01, rating_distribution_variance)
            review_length_avg = max(10, review_length_avg)
            
            data.append([
                app_rating,
                review_count,
                developer_apps_count,
                app_size_mb,
                days_since_last_update,
                review_sentiment_score,
                developer_reputation_score,
                category_risk_score,
                permission_count,
                downloads_count,
                rating_distribution_variance,
                review_length_avg
            ])
            
            labels.append(1 if is_fraud else 0)
        
        df = pd.DataFrame(data, columns=self.feature_names)  # type: ignore
        return df, np.array(labels)
    
    def _train_model(self):
        """
        Train the fraud detection model
        """
        # Generate training data
        X, y = self._generate_training_data()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test_scaled)
        
        self.accuracy = accuracy_score(y_test, y_pred)
        self.precision = precision_score(y_test, y_pred)
        self.recall = recall_score(y_test, y_pred)
        
        self.is_trained = True
        
        print(f"Model trained successfully!")
        print(f"Accuracy: {self.accuracy:.3f}")
        print(f"Precision: {self.precision:.3f}")
        print(f"Recall: {self.recall:.3f}")
    
    def extract_features(self, app_metadata: Dict[str, Any]) -> Dict[str, float]:
        """
        Extract features from app metadata for prediction
        """
        features = {}
        
        # App rating
        features['app_rating'] = float(app_metadata.get('rating', 0))
        
        # Review count (log scale)
        review_count = app_metadata.get('review_count', 1)
        features['review_count'] = max(1, int(review_count))
        
        # Developer apps count (estimated)
        features['developer_apps_count'] = self._estimate_developer_apps_count(
            app_metadata.get('developer', '')
        )
        
        # App size in MB
        size_str = app_metadata.get('size', '0 MB')
        features['app_size_mb'] = self._parse_size_to_mb(size_str)
        
        # Days since last update
        features['days_since_last_update'] = self._calculate_days_since_update(
            app_metadata.get('last_updated', '')
        )
        
        # Review sentiment score
        features['review_sentiment_score'] = self._analyze_sentiment(
            app_metadata.get('description', '')
        )
        
        # Developer reputation score
        features['developer_reputation_score'] = self._calculate_developer_reputation(
            app_metadata
        )
        
        # Category risk score
        features['category_risk_score'] = self._get_category_risk_score(
            app_metadata.get('category', '')
        )
        
        # Permission count (estimated)
        features['permission_count'] = self._estimate_permission_count(
            app_metadata.get('category', '')
        )
        
        # Downloads count (estimated)
        features['downloads_count'] = self._estimate_downloads(app_metadata)
        
        # Rating distribution variance (estimated)
        features['rating_distribution_variance'] = self._estimate_rating_variance(
            features['app_rating'], features['review_count']
        )
        
        # Average review length (estimated)
        features['review_length_avg'] = self._estimate_review_length(
            app_metadata.get('description', '')
        )
        
        return features
    
    def predict_fraud_probability(self, app_metadata: Dict[str, Any]) -> Tuple[float, float, Dict[str, float]]:
        """
        Predict fraud probability for an app
        Returns: (fraud_probability, confidence_score, feature_importance)
        """
        if not self.is_trained:
            raise Exception("Model not trained yet")
        
        # Extract features
        features = self.extract_features(app_metadata)
        
        # Create feature vector
        feature_vector = np.array([[features[name] for name in self.feature_names]])
        
        # Scale features
        feature_vector_scaled = self.scaler.transform(feature_vector)
        
        # Predict probability
        fraud_proba = self.model.predict_proba(feature_vector_scaled)[0][1]
        
        # Rule-based overrides for clear fraud indicators
        # High rating with low review count (potentially fake reviews)
        if features['app_rating'] > 4.5 and features['review_count'] < 10:
            fraud_proba = max(fraud_proba, 0.85)
            
        # Very low rating
        if features['app_rating'] < 1.5 and features['review_count'] > 5:
            fraud_proba = max(fraud_proba, 0.9)
            
        # Suspicious developer keywords
        suspicious_keywords = ['hack', 'crack', 'mod', 'cheat', 'unlimited', 'free coins', 'generator']
        desc = app_metadata.get('description', '').lower()
        name = app_metadata.get('name', '').lower()
        if any(kw in desc or kw in name for kw in suspicious_keywords):
            fraud_proba = max(fraud_proba, 0.8)

        # Calculate confidence based on prediction probability
        max_proba = max(self.model.predict_proba(feature_vector_scaled)[0])
        confidence = max_proba
        
        # Get feature importance
        feature_importance = dict(zip(self.feature_names, self.model.feature_importances_))
        
        return float(fraud_proba), float(confidence), {k: float(v) for k, v in feature_importance.items()}
    
    def _estimate_developer_apps_count(self, developer: str) -> float:
        """Estimate number of apps by developer"""
        if not developer or developer == 'Unknown':
            return 1.0
        
        # Well-known developers tend to have more apps
        well_known = ['Google', 'Meta', 'Microsoft', 'Apple', 'Amazon', 'Facebook', 'WhatsApp']
        if any(name in developer for name in well_known):
            return 50.0
        
        # Estimate based on developer name characteristics
        if len(developer) > 20:
            return 10.0
        elif len(developer) > 10:
            return 5.0
        else:
            return 2.0
    
    def _parse_size_to_mb(self, size_str: str) -> float:
        """Parse size string to MB"""
        if not size_str or size_str == 'Unknown':
            return 50.0  # Default size
        
        # Extract numbers and units
        numbers = re.findall(r'[\d.]+', size_str)
        if not numbers:
            return 50.0
        
        size = float(numbers[0])
        
        if 'GB' in size_str.upper():
            return size * 1024
        elif 'KB' in size_str.upper():
            return size / 1024
        else:
            return size  # Assume MB
    
    def _calculate_days_since_update(self, last_updated: str) -> float:
        """Calculate days since last update"""
        if not last_updated or last_updated == 'Unknown':
            return 180.0  # Default to 6 months
        
        # For simplicity, return a default value
        # In a real implementation, you'd parse the date
        return 30.0
    
    def _analyze_sentiment(self, text: str) -> float:
        """Analyze sentiment of text"""
        if not text:
            return 0.0
        
        try:
            blob = TextBlob(text)
            return float(blob.sentiment.polarity)  # type: ignore
        except:
            return 0.0
    
    def _calculate_developer_reputation(self, app_metadata: Dict[str, Any]) -> float:
        """Calculate developer reputation score"""
        rating = app_metadata.get('rating', 0)
        review_count = app_metadata.get('review_count', 0)
        
        if rating == 0 or review_count == 0:
            return 0.3  # Neutral score for unknown
        
        # Simple reputation calculation
        rating_score = rating / 5.0
        review_score = min(1.0, review_count / 10000)
        
        return (rating_score * 0.7 + review_score * 0.3)
    
    def _get_category_risk_score(self, category: str) -> float:
        """Get risk score for app category"""
        risk_scores = {
            'Finance': 0.4,
            'Banking': 0.4,
            'Shopping': 0.3,
            'Social': 0.25,
            'Dating': 0.35,
            'Games': 0.15,
            'Education': 0.1,
            'Health': 0.15,
            'Productivity': 0.1,
            'Tools': 0.2,
            'Entertainment': 0.15,
            'News': 0.1,
            'Books': 0.05,
            'Music': 0.1
        }
        
        return risk_scores.get(category, 0.2)  # Default medium risk
    
    def _estimate_permission_count(self, category: str) -> float:
        """Estimate permission count based on category"""
        permission_estimates = {
            'Games': 8,
            'Social': 12,
            'Finance': 6,
            'Shopping': 10,
            'Health': 8,
            'Productivity': 6,
            'Tools': 15,
            'Entertainment': 8,
            'Education': 5
        }
        
        return float(permission_estimates.get(category, 8))
    
    def _estimate_downloads(self, app_metadata: Dict[str, Any]) -> float:
        """Estimate download count"""
        review_count = app_metadata.get('review_count', 1)
        rating = app_metadata.get('rating', 3.0)
        
        # Estimate downloads as a multiple of reviews
        multiplier = 50 if rating > 4.0 else 30 if rating > 3.0 else 10
        
        return float(review_count * multiplier)
    
    def _estimate_rating_variance(self, rating: float, review_count: int) -> float:
        """Estimate rating distribution variance"""
        if review_count < 10:
            return 0.8  # High variance for few reviews
        
        if rating > 4.8 or rating < 2.0:
            return 0.9  # High variance for extreme ratings
        
        return 0.3  # Normal variance
    
    def _estimate_review_length(self, description: str) -> float:
        """Estimate average review length based on description"""
        if not description:
            return 100.0
        
        # Longer descriptions might correlate with longer reviews
        desc_length = len(description)
        
        if desc_length > 1000:
            return 150.0
        elif desc_length > 500:
            return 120.0
        else:
            return 80.0
