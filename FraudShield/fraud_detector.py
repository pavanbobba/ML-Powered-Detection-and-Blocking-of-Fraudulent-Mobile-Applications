import os
from typing import Dict, List, Any, Tuple
from scraper import AppStoreScraper
from ml_models import FraudDetectionModel
from utils import RiskAnalyzer
import traceback

class FraudDetector:
    def __init__(self):
        self.scraper = AppStoreScraper()
        self.ml_model = FraudDetectionModel()
        self.risk_analyzer = RiskAnalyzer()
    
    def analyze_by_name(self, app_name: str, platform: str = "android") -> Dict[str, Any]:
        """
        Analyze an app by its name and platform
        """
        try:
            # Get app metadata
            app_metadata = self.scraper.get_app_metadata_by_name(app_name, platform)
            
            # Perform fraud analysis
            return self._perform_analysis(app_metadata)
            
        except Exception as e:
            print(f"Error in analyze_by_name: {str(e)}")
            print(traceback.format_exc())
            raise Exception(f"Failed to analyze app '{app_name}': {str(e)}")
    
    def analyze_by_url(self, app_url: str) -> Dict[str, Any]:
        """
        Analyze an app by its app store URL
        """
        try:
            # Get app metadata
            app_metadata = self.scraper.get_app_metadata_by_url(app_url)
            
            # Perform fraud analysis
            return self._perform_analysis(app_metadata)
            
        except Exception as e:
            print(f"Error in analyze_by_url: {str(e)}")
            print(traceback.format_exc())
            raise Exception(f"Failed to analyze app URL '{app_url}': {str(e)}")
    
    def _perform_analysis(self, app_metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform comprehensive fraud analysis on app metadata
        """
        try:
            # ML-based fraud prediction
            fraud_probability, confidence_score, feature_importance = self.ml_model.predict_fraud_probability(app_metadata)
            
            # Risk factor analysis
            risk_factors = self.risk_analyzer.analyze_risk_factors(app_metadata)
            
            # Generate reasoning
            reasoning = self._generate_reasoning(app_metadata, risk_factors, fraud_probability)
            
            # Compile results
            result = {
                'app_metadata': app_metadata,
                'fraud_probability': float(fraud_probability),
                'confidence_score': float(confidence_score),
                'risk_factors': risk_factors,
                'feature_importance': feature_importance,
                'reasoning': reasoning,
                'analysis_timestamp': self._get_timestamp(),
                'risk_level': self._get_risk_level(fraud_probability),
                'installation_blocked': fraud_probability >= 0.7
            }
            
            return result
            
        except Exception as e:
            print(f"Error in _perform_analysis: {str(e)}")
            print(traceback.format_exc())
            raise Exception(f"Analysis failed: {str(e)}")
    
    def _generate_reasoning(self, app_metadata: Dict[str, Any], risk_factors: Dict[str, float], fraud_probability: float) -> List[str]:
        """
        Generate human-readable reasoning for the fraud assessment
        """
        reasoning = []
        
        # App rating analysis
        rating = app_metadata.get('rating', 0)
        if rating >= 4.5:
            reasoning.append("High app rating indicates good user satisfaction")
        elif rating >= 3.5:
            reasoning.append("Moderate app rating suggests average user experience")
        elif rating > 0:
            reasoning.append("Low app rating may indicate poor quality or user dissatisfaction")
        else:
            reasoning.append("No rating available - insufficient user feedback")
        
        # Review count analysis
        review_count = app_metadata.get('review_count', 0)
        if review_count >= 10000:
            reasoning.append("Large number of reviews indicates established app with significant user base")
        elif review_count >= 1000:
            reasoning.append("Moderate number of reviews suggests decent app adoption")
        elif review_count >= 100:
            reasoning.append("Limited reviews available for comprehensive assessment")
        else:
            reasoning.append("Very few or no reviews available - potential red flag")
        
        # Developer analysis
        developer = app_metadata.get('developer', 'Unknown')
        if developer != 'Unknown' and len(developer) > 5:
            reasoning.append("Developer information available for reputation verification")
        else:
            reasoning.append("Limited developer information available")
        
        # Risk factor analysis
        reputation_risk = risk_factors.get('reputation_risk', 0)
        if reputation_risk > 0.7:
            reasoning.append("High reputation risk detected based on ratings and reviews")
        elif reputation_risk > 0.4:
            reasoning.append("Moderate reputation concerns identified")
        else:
            reasoning.append("Good reputation indicators found")
        
        developer_risk = risk_factors.get('developer_risk', 0)
        if developer_risk > 0.6:
            reasoning.append("Developer risk factors identified - limited track record")
        elif developer_risk > 0.3:
            reasoning.append("Some developer concerns noted")
        else:
            reasoning.append("Developer appears to have good track record")
        
        # Platform analysis
        platform = app_metadata.get('platform', 'unknown')
        if platform in ['android', 'ios']:
            reasoning.append(f"App available on {platform.title()} platform with standard distribution")
        
        # Overall assessment
        if fraud_probability >= 0.8:
            reasoning.append("HIGH RISK: Multiple fraud indicators detected - exercise extreme caution")
        elif fraud_probability >= 0.6:
            reasoning.append("MEDIUM-HIGH RISK: Several concerning factors identified")
        elif fraud_probability >= 0.4:
            reasoning.append("MEDIUM RISK: Some potential risk factors present")
        elif fraud_probability >= 0.2:
            reasoning.append("LOW-MEDIUM RISK: Minor concerns but generally acceptable")
        else:
            reasoning.append("LOW RISK: App appears legitimate with good indicators")
        
        # Add specific warnings
        if app_metadata.get('scraping_error'):
            reasoning.append("Warning: Limited data available due to scraping restrictions")
        
        return reasoning
    
    def _get_risk_level(self, fraud_probability: float) -> str:
        """
        Convert fraud probability to risk level
        """
        if fraud_probability >= 0.8:
            return "CRITICAL"
        elif fraud_probability >= 0.6:
            return "HIGH"
        elif fraud_probability >= 0.4:
            return "MEDIUM"
        elif fraud_probability >= 0.2:
            return "LOW"
        else:
            return "MINIMAL"
    
    def _get_timestamp(self) -> str:
        """
        Get current timestamp for analysis
        """
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        Get information about the ML model
        """
        return {
            'model_type': 'Random Forest Classifier',
            'features_count': len(self.ml_model.feature_names),
            'feature_names': self.ml_model.feature_names,
            'is_trained': self.ml_model.is_trained,
            'accuracy': getattr(self.ml_model, 'accuracy', 0),
            'precision': getattr(self.ml_model, 'precision', 0),
            'recall': getattr(self.ml_model, 'recall', 0)
        }
    
    def batch_analyze(self, app_list: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """
        Analyze multiple apps in batch
        app_list: List of dicts with 'name' and 'platform' or 'url' keys
        """
        results = []
        
        for app_info in app_list:
            try:
                if 'url' in app_info:
                    result = self.analyze_by_url(app_info['url'])
                else:
                    result = self.analyze_by_name(
                        app_info['name'], 
                        app_info.get('platform', 'android')
                    )
                results.append(result)
            except Exception as e:
                results.append({
                    'error': str(e),
                    'app_info': app_info
                })
        
        return results
