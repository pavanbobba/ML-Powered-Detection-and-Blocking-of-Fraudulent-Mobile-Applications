import re
from typing import Dict, List, Any
from textblob import TextBlob
import numpy as np

class RiskAnalyzer:
    def __init__(self):
        self.suspicious_keywords = [
            'hack', 'crack', 'mod', 'cheat', 'unlimited', 'free coins',
            'generator', 'bypass', 'jailbreak', 'root', 'exploit'
        ]
        
        self.high_risk_categories = [
            'Finance', 'Banking', 'Shopping', 'Dating', 'Social'
        ]
    
    def analyze_risk_factors(self, app_metadata: Dict[str, Any]) -> Dict[str, float]:
        """
        Analyze various risk factors for the app
        """
        risk_factors = {}
        
        # Reputation risk
        risk_factors['reputation_risk'] = self._calculate_reputation_risk(app_metadata)
        
        # Developer risk
        risk_factors['developer_risk'] = self._calculate_developer_risk(app_metadata)
        
        # Review sentiment risk
        risk_factors['review_sentiment_risk'] = self._calculate_sentiment_risk(app_metadata)
        
        # Content risk
        risk_factors['content_risk'] = self._calculate_content_risk(app_metadata)
        
        # Category risk
        risk_factors['category_risk'] = self._calculate_category_risk(app_metadata)
        
        # Metadata completeness risk
        risk_factors['metadata_risk'] = self._calculate_metadata_risk(app_metadata)
        
        return risk_factors
    
    def _calculate_reputation_risk(self, app_metadata: Dict[str, Any]) -> float:
        """
        Calculate reputation risk based on ratings and reviews
        """
        rating = app_metadata.get('rating', 0)
        review_count = app_metadata.get('review_count', 0)
        
        risk_score = 0.0
        
        # Rating-based risk
        if rating == 0:
            risk_score += 0.5  # No rating is suspicious
        elif rating < 2.0:
            risk_score += 0.8  # Very low rating
        elif rating < 3.0:
            risk_score += 0.4  # Low rating
        elif rating > 4.9:
            risk_score += 0.3  # Suspiciously high rating
        
        # Review count-based risk
        if review_count == 0:
            risk_score += 0.4  # No reviews
        elif review_count < 10:
            risk_score += 0.3  # Very few reviews
        elif review_count < 100:
            risk_score += 0.1  # Limited reviews
        
        # Rating-review mismatch
        if rating > 4.5 and review_count < 50:
            risk_score += 0.4  # High rating with few reviews is suspicious
        
        return min(1.0, risk_score)
    
    def _calculate_developer_risk(self, app_metadata: Dict[str, Any]) -> float:
        """
        Calculate developer-related risk
        """
        developer = app_metadata.get('developer', 'Unknown')
        
        risk_score = 0.0
        
        # Unknown developer
        if developer == 'Unknown' or not developer:
            risk_score += 0.6
        
        # Developer name analysis
        if developer != 'Unknown':
            # Very short names might be suspicious
            if len(developer) < 3:
                risk_score += 0.4
            
            # Names with excessive numbers or special characters
            if len(re.findall(r'[0-9]', developer)) > len(developer) // 3:
                risk_score += 0.3
            
            # All caps or all lowercase (might indicate low effort)
            if developer.isupper() or developer.islower():
                risk_score += 0.2
            
            # Check for suspicious keywords in developer name
            for keyword in self.suspicious_keywords:
                if keyword.lower() in developer.lower():
                    risk_score += 0.5
                    break
        
        return min(1.0, risk_score)
    
    def _calculate_sentiment_risk(self, app_metadata: Dict[str, Any]) -> float:
        """
        Calculate risk based on description sentiment
        """
        description = app_metadata.get('description', '')
        
        if not description:
            return 0.3  # Neutral risk for missing description
        
        try:
            # Analyze sentiment
            blob = TextBlob(description)
            sentiment = float(blob.sentiment.polarity)  # type: ignore
            
            # Very positive or very negative sentiment can be suspicious
            if sentiment > 0.8:
                return 0.4  # Overly positive might be fake
            elif sentiment < -0.5:
                return 0.6  # Very negative is concerning
            elif sentiment < -0.2:
                return 0.3  # Somewhat negative
            else:
                return 0.1  # Normal sentiment
                
        except Exception:
            return 0.3  # Default risk if sentiment analysis fails
    
    def _calculate_content_risk(self, app_metadata: Dict[str, Any]) -> float:
        """
        Calculate risk based on app content (name, description)
        """
        app_name = app_metadata.get('name', '').lower()
        description = app_metadata.get('description', '').lower()
        
        risk_score = 0.0
        
        # Check for suspicious keywords
        content_text = f"{app_name} {description}"
        
        for keyword in self.suspicious_keywords:
            if keyword in content_text:
                risk_score += 0.3
        
        # Check for excessive promotional language
        promotional_words = ['amazing', 'incredible', 'ultimate', 'best ever', 'revolutionary']
        promo_count = sum(1 for word in promotional_words if word in content_text)
        
        if promo_count >= 3:
            risk_score += 0.3
        elif promo_count >= 2:
            risk_score += 0.2
        
        # Check for poor grammar/spelling (simple heuristic)
        if description:
            words = description.split()
            if len(words) > 10:
                # Count potential spelling errors (words with excessive repetition)
                repeated_chars = sum(1 for word in words if len(set(word)) < len(word) // 2 and len(word) > 3)
                if repeated_chars > len(words) // 10:
                    risk_score += 0.2
        
        return min(1.0, risk_score)
    
    def _calculate_category_risk(self, app_metadata: Dict[str, Any]) -> float:
        """
        Calculate risk based on app category
        """
        category = app_metadata.get('category', 'Unknown')
        
        # High-risk categories (financial, personal data)
        if category in self.high_risk_categories:
            return 0.4
        
        # Medium-risk categories
        medium_risk = ['Tools', 'Utilities', 'Communication']
        if category in medium_risk:
            return 0.2
        
        # Low-risk categories
        low_risk = ['Games', 'Education', 'Books', 'Music', 'Health']
        if category in low_risk:
            return 0.1
        
        # Unknown category
        return 0.3
    
    def _calculate_metadata_risk(self, app_metadata: Dict[str, Any]) -> float:
        """
        Calculate risk based on completeness and quality of metadata
        """
        risk_score = 0.0
        
        # Check for missing critical information
        critical_fields = ['name', 'developer', 'rating', 'review_count']
        missing_fields = sum(1 for field in critical_fields 
                           if not app_metadata.get(field) or app_metadata.get(field) == 'Unknown')
        
        risk_score += missing_fields * 0.15
        
        # Check for scraping errors
        if app_metadata.get('scraping_error'):
            risk_score += 0.2
        
        # Check for suspicious version information
        version = app_metadata.get('version', '')
        if version and version != 'Unknown':
            # Very high version numbers might be suspicious
            version_numbers = re.findall(r'\d+', version)
            if version_numbers and int(version_numbers[0]) > 100:
                risk_score += 0.1
        
        # Check for suspicious app size
        size_str = app_metadata.get('size', '')
        if size_str and size_str != 'Unknown':
            try:
                # Extract size in MB for analysis
                if 'MB' in size_str:
                    size_mb = float(re.findall(r'[\d.]+', size_str)[0])
                    # Very small apps (< 1MB) or very large apps (> 1GB) might be suspicious
                    if size_mb < 1:
                        risk_score += 0.2
                    elif size_mb > 1000:  # > 1GB
                        risk_score += 0.3
            except:
                pass
        
        return min(1.0, risk_score)
    
    def generate_security_recommendations(self, app_metadata: Dict[str, Any], risk_factors: Dict[str, float]) -> List[str]:
        """
        Generate security recommendations based on risk analysis
        """
        recommendations = []
        
        # High reputation risk
        if risk_factors.get('reputation_risk', 0) > 0.6:
            recommendations.append("Verify app authenticity through official sources before installation")
            recommendations.append("Check user reviews carefully for signs of fake or manipulated feedback")
        
        # High developer risk
        if risk_factors.get('developer_risk', 0) > 0.5:
            recommendations.append("Research the developer's background and other published apps")
            recommendations.append("Be cautious with apps from unknown or unverified developers")
        
        # High content risk
        if risk_factors.get('content_risk', 0) > 0.4:
            recommendations.append("Review app permissions carefully before granting access")
            recommendations.append("Avoid apps with suspicious or misleading descriptions")
        
        # Category-specific recommendations
        category = app_metadata.get('category', '')
        if category in self.high_risk_categories:
            recommendations.append("Use extra caution with financial and personal data apps")
            recommendations.append("Enable two-factor authentication if available")
            recommendations.append("Regularly monitor account activity after installation")
        
        # General recommendations
        recommendations.extend([
            "Keep the app updated to the latest version",
            "Monitor app behavior after installation for suspicious activity",
            "Review and limit app permissions to only what's necessary",
            "Consider using app reputation services for additional verification"
        ])
        
        return recommendations
    
    def calculate_overall_risk_score(self, risk_factors: Dict[str, float]) -> float:
        """
        Calculate overall risk score from individual risk factors
        """
        # Weighted average of risk factors
        weights = {
            'reputation_risk': 0.25,
            'developer_risk': 0.20,
            'review_sentiment_risk': 0.15,
            'content_risk': 0.20,
            'category_risk': 0.10,
            'metadata_risk': 0.10
        }
        
        total_score = 0.0
        total_weight = 0.0
        
        for factor, score in risk_factors.items():
            if factor in weights:
                total_score += score * weights[factor]
                total_weight += weights[factor]
        
        if total_weight > 0:
            return total_score / total_weight
        else:
            return 0.5  # Default medium risk
