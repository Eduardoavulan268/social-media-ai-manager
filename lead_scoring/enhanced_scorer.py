# lead_scoring/enhanced_scorer.py
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import logging
from typing import Dict, Any, List
import json

class EnhancedLeadScorer:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_names = [
            'comment_intent_score',
            'engagement_frequency',
            'platform_activity',
            'time_since_first_interaction',
            'sentiment_score',
            'keyword_relevance',
            'community_influence',
            'interaction_depth'
        ]
        
    def extract_features(self, lead_data: Dict[str, Any]) -> np.array:
        """Extract features from lead data for scoring"""
        features = []
        
        # Comment intent score (0-1)
        intent_score = self._calculate_intent_score(lead_data.get('comment', ''))
        features.append(intent_score)
        
        # Engagement frequency (interactions per week)
        engagement_freq = lead_data.get('interaction_count', 1) / max(lead_data.get('weeks_active', 1), 1)
        features.append(min(engagement_freq, 10))  # Cap at 10
        
        # Platform activity score (0-1)
        platform_score = self._get_platform_activity_score(lead_data.get('platform', 'unknown'))
        features.append(platform_score)
        
        # Time since first interaction (days, normalized)
        days_active = lead_data.get('days_since_first_interaction', 1)
        features.append(min(days_active / 30, 5))  # Normalize to months, cap at 5
        
        # Sentiment score (-1 to 1, normalized to 0-1)
        sentiment = lead_data.get('sentiment_score', 0)
        features.append((sentiment + 1) / 2)
        
        # Keyword relevance score (0-1)
        keyword_score = self._calculate_keyword_relevance(lead_data.get('comment', ''))
        features.append(keyword_score)
        
        # Community influence (0-1)
        influence_score = self._calculate_community_influence(lead_data)
        features.append(influence_score)
        
        # Interaction depth (0-1)
        depth_score = self._calculate_interaction_depth(lead_data)
        features.append(depth_score)
        
        return np.array(features).reshape(1, -1)
    
    def _calculate_intent_score(self, comment: str) -> float:
        """Calculate purchase intent score from comment"""
        comment_lower = comment.lower()
        
        # High intent keywords
        high_intent_keywords = ["comprar", "precio", "cuánto cuesta", "dónde compro", "descuento", "oferta", "necesito"]
        high_intent_score = sum(1 for keyword in high_intent_keywords if keyword in comment_lower)
        
        # Medium intent keywords
        medium_intent_keywords = ["información", "detalles", "cómo funciona", "me interesa", "recomiendas"]
        medium_intent_score = sum(0.5 for keyword in medium_intent_keywords if keyword in comment_lower)
        
        # Question indicators
        question_indicators = ["?", "cómo", "qué", "cuál", "dónde", "cuándo"]
        question_score = sum(0.3 for indicator in question_indicators if indicator in comment_lower)
        
        total_score = high_intent_score + medium_intent_score + question_score
        return min(total_score / 3, 1.0)  # Normalize to 0-1
    
    def _get_platform_activity_score(self, platform: str) -> float:
        """Get activity score based on platform"""
        platform_scores = {
            'facebook': 0.8,
            'telegram': 0.7,
            'reddit': 0.6,
            'forum': 0.9,
            'qna': 0.85
        }
        return platform_scores.get(platform.lower(), 0.5)
    
    def _calculate_keyword_relevance(self, comment: str) -> float:
        """Calculate relevance based on health/product keywords"""
        comment_lower = comment.lower()
        
        health_keywords = ["salud", "diabetes", "nutrición", "suplemento", "vitamina", "medicina", "tratamiento"]
        product_keywords = ["producto", "marca", "calidad", "efectivo", "funciona", "resultado"]
        
        health_score = sum(0.4 for keyword in health_keywords if keyword in comment_lower)
        product_score = sum(0.3 for keyword in product_keywords if keyword in comment_lower)
        
        return min((health_score + product_score) / 2, 1.0)
    
    def _calculate_community_influence(self, lead_data: Dict[str, Any]) -> float:
        """Calculate influence within the community"""
        # This would be based on likes, replies to their comments, etc.
        likes_received = lead_data.get('likes_received', 0)
        replies_received = lead_data.get('replies_received', 0)
        
        influence_score = (likes_received * 0.1 + replies_received * 0.2) / 10
        return min(influence_score, 1.0)
    
    def _calculate_interaction_depth(self, lead_data: Dict[str, Any]) -> float:
        """Calculate depth of interaction"""
        comment_length = len(lead_data.get('comment', ''))
        has_follow_up = lead_data.get('has_follow_up_questions', False)
        shares_personal_info = lead_data.get('shares_personal_info', False)
        
        depth_score = 0
        depth_score += min(comment_length / 100, 0.5)  # Longer comments = more engaged
        depth_score += 0.3 if has_follow_up else 0
        depth_score += 0.2 if shares_personal_info else 0
        
        return min(depth_score, 1.0)
    
    def score_lead(self, lead_data: Dict[str, Any]) -> Dict[str, Any]:
        """Score a lead and return detailed results"""
        features = self.extract_features(lead_data)
        
        if self.is_trained:
            # Use trained model
            scaled_features = self.scaler.transform(features)
            probability = self.model.predict_proba(scaled_features)[0]
            score = probability[1] if len(probability) > 1 else probability[0]
        else:
            # Use rule-based scoring as fallback
            score = self._rule_based_score(features[0])
        
        # Classify lead quality
        if score >= 0.8:
            quality = "hot"
        elif score >= 0.6:
            quality = "warm"
        elif score >= 0.4:
            quality = "cold"
        else:
            quality = "unqualified"
        
        return {
            'score': float(score),
            'quality': quality,
            'confidence': 0.85 if self.is_trained else 0.6,
            'features': dict(zip(self.feature_names, features[0])),
            'recommendations': self._get_recommendations(score, lead_data)
        }
    
    def _rule_based_score(self, features: np.array) -> float:
        """Fallback rule-based scoring when model is not trained"""
        weights = np.array([0.25, 0.15, 0.1, 0.05, 0.15, 0.2, 0.05, 0.05])
        return np.dot(features, weights)
    
    def _get_recommendations(self, score: float, lead_data: Dict[str, Any]) -> List[str]:
        """Get recommendations based on score"""
        recommendations = []
        
        if score >= 0.8:
            recommendations.append("Contactar inmediatamente por mensaje privado")
            recommendations.append("Ofrecer descuento o promoción especial")
            recommendations.append("Programar llamada de seguimiento")
        elif score >= 0.6:
            recommendations.append("Enviar información detallada del producto")
            recommendations.append("Invitar a webinar o demo")
            recommendations.append("Seguimiento en 2-3 días")
        elif score >= 0.4:
            recommendations.append("Compartir contenido educativo")
            recommendations.append("Añadir a secuencia de nurturing")
            recommendations.append("Seguimiento semanal")
        else:
            recommendations.append("Contenido general de valor")
            recommendations.append("Seguimiento mensual")
        
        return recommendations
    
    def train_model(self, training_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Train the scoring model with historical data"""
        if len(training_data) < 10:
            logging.warning("Insufficient training data. Using rule-based scoring.")
            return {"status": "insufficient_data", "samples": len(training_data)}
        
        try:
            # Extract features and labels
            X = []
            y = []
            
            for lead in training_data:
                features = self.extract_features(lead)
                X.append(features[0])
                # Assuming 'converted' field indicates if lead converted
                y.append(1 if lead.get('converted', False) else 0)
            
            X = np.array(X)
            y = np.array(y)
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train model
            self.model.fit(X_scaled, y)
            self.is_trained = True
            
            # Calculate accuracy
            accuracy = self.model.score(X_scaled, y)
            
            return {
                "status": "success",
                "accuracy": accuracy,
                "samples": len(training_data),
                "feature_importance": dict(zip(self.feature_names, self.model.feature_importances_))
            }
            
        except Exception as e:
            logging.error(f"Error training model: {e}")
            return {"status": "error", "message": str(e)}
    
    def save_model(self, filepath: str):
        """Save the trained model"""
        if self.is_trained:
            model_data = {
                'model': self.model,
                'scaler': self.scaler,
                'feature_names': self.feature_names,
                'is_trained': self.is_trained
            }
            joblib.dump(model_data, filepath)
            logging.info(f"Model saved to {filepath}")
    
    def load_model(self, filepath: str):
        """Load a trained model"""
        try:
            model_data = joblib.load(filepath)
            self.model = model_data['model']
            self.scaler = model_data['scaler']
            self.feature_names = model_data['feature_names']
            self.is_trained = model_data['is_trained']
            logging.info(f"Model loaded from {filepath}")
        except Exception as e:
            logging.error(f"Error loading model: {e}")

# Example usage
if __name__ == "__main__":
    scorer = EnhancedLeadScorer()
    
    # Sample lead data
    sample_lead = {
        'comment': '¿Cuánto cuesta este suplemento para diabetes? Me interesa mucho',
        'interaction_count': 3,
        'weeks_active': 2,
        'platform': 'facebook',
        'days_since_first_interaction': 14,
        'sentiment_score': 0.7,
        'likes_received': 5,
        'replies_received': 2,
        'has_follow_up_questions': True,
        'shares_personal_info': False
    }
    
    result = scorer.score_lead(sample_lead)
    print(f"Lead scoring result: {json.dumps(result, indent=2)}")

