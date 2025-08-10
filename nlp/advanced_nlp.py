# nlp/advanced_nlp.py
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
import logging
from typing import List, Dict, Any

class AdvancedNLPProcessor:
    def __init__(self):
        # Initialize sentiment analysis pipeline
        self.sentiment_analyzer = pipeline("sentiment-analysis", 
                                          model="nlptown/bert-base-multilingual-uncased-sentiment")
        
        # Initialize intent classification (using a general model, would need fine-tuning for specific domain)
        self.intent_classifier = pipeline("text-classification", 
                                         model="microsoft/DialoGPT-medium")
        
        logging.info("Advanced NLP processor initialized")

    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """Analyze sentiment of text"""
        try:
            result = self.sentiment_analyzer(text)
            return {
                'sentiment': result[0]['label'],
                'confidence': result[0]['score']
            }
        except Exception as e:
            logging.error(f"Error analyzing sentiment: {e}")
            return {'sentiment': 'NEUTRAL', 'confidence': 0.5}

    def classify_intent(self, text: str) -> Dict[str, Any]:
        """Classify user intent from text"""
        # This is a simplified version. In practice, you'd want to fine-tune a model
        # for your specific domain and intents
        
        # Simple keyword-based classification for demonstration
        text_lower = text.lower()
        
        high_intent_keywords = ["comprar", "precio", "cuánto cuesta", "dónde compro", "descuento", "oferta"]
        medium_intent_keywords = ["información", "detalles", "cómo funciona", "me interesa"]
        
        if any(keyword in text_lower for keyword in high_intent_keywords):
            return {'intent': 'high_purchase_intent', 'confidence': 0.8}
        elif any(keyword in text_lower for keyword in medium_intent_keywords):
            return {'intent': 'medium_purchase_intent', 'confidence': 0.6}
        else:
            return {'intent': 'low_purchase_intent', 'confidence': 0.4}

    def analyze_community_tone(self, texts: List[str]) -> Dict[str, Any]:
        """Analyze the overall tone of a community based on multiple texts"""
        sentiments = []
        for text in texts:
            sentiment_result = self.analyze_sentiment(text)
            sentiments.append(sentiment_result)
        
        # Calculate overall tone
        positive_count = sum(1 for s in sentiments if s['sentiment'] in ['POSITIVE', '4 stars', '5 stars'])
        negative_count = sum(1 for s in sentiments if s['sentiment'] in ['NEGATIVE', '1 star', '2 stars'])
        neutral_count = len(sentiments) - positive_count - negative_count
        
        total = len(sentiments)
        if total == 0:
            return {'tone': 'neutral', 'confidence': 0.5}
        
        positive_ratio = positive_count / total
        negative_ratio = negative_count / total
        
        if positive_ratio > 0.6:
            return {'tone': 'positive', 'confidence': positive_ratio}
        elif negative_ratio > 0.6:
            return {'tone': 'negative', 'confidence': negative_ratio}
        else:
            return {'tone': 'neutral', 'confidence': max(positive_ratio, negative_ratio)}

    def extract_key_topics(self, texts: List[str]) -> List[str]:
        """Extract key topics from a collection of texts"""
        # This is a simplified version. In practice, you might use topic modeling
        # techniques like LDA or more advanced methods
        
        from collections import Counter
        import re
        
        # Simple keyword extraction
        all_words = []
        for text in texts:
            # Remove punctuation and convert to lowercase
            words = re.findall(r'\b\w+\b', text.lower())
            # Filter out common stop words (simplified list)
            stop_words = {'el', 'la', 'de', 'que', 'y', 'a', 'en', 'un', 'es', 'se', 'no', 'te', 'lo', 'le', 'da', 'su', 'por', 'son', 'con', 'para', 'al', 'del', 'los', 'las', 'una', 'como', 'pero', 'sus', 'le', 'ya', 'o', 'porque', 'cuando', 'muy', 'sin', 'sobre', 'también', 'me', 'hasta', 'donde', 'quien', 'desde', 'todos', 'durante', 'todo', 'ella', 'ser', 'son', 'dos', 'también', 'fue', 'había', 'era', 'muy', 'años', 'hasta', 'desde', 'está', 'mi', 'si', 'bien', 'puede', 'están', 'cada', 'las', 'este', 'debe', 'sin', 'más'}
            filtered_words = [word for word in words if word not in stop_words and len(word) > 3]
            all_words.extend(filtered_words)
        
        # Get most common words
        word_counts = Counter(all_words)
        return [word for word, count in word_counts.most_common(10)]

# Example usage
if __name__ == "__main__":
    nlp_processor = AdvancedNLPProcessor()
    
    # Test sentiment analysis
    test_text = "Me encanta este producto, funciona muy bien"
    sentiment = nlp_processor.analyze_sentiment(test_text)
    print(f"Sentiment: {sentiment}")
    
    # Test intent classification
    intent = nlp_processor.classify_intent("¿Cuánto cuesta este suplemento?")
    print(f"Intent: {intent}")
    
    # Test community tone analysis
    community_texts = [
        "Este producto es excelente",
        "No me gustó para nada",
        "Está bien, cumple su función"
    ]
    tone = nlp_processor.analyze_community_tone(community_texts)
    print(f"Community tone: {tone}")

