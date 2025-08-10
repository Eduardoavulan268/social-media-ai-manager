# main_simple.py - Versión simplificada para pruebas
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import logging
import os
from datetime import datetime
import random

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Social Media AI Manager",
    description="Sistema avanzado de gestión de redes sociales con IA",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class SearchRequest(BaseModel):
    keywords: List[str]
    platforms: List[str] = ["facebook", "forum", "qna"]
    min_members: int = 5000

class LeadData(BaseModel):
    name: str
    comment: str
    platform: str
    group: str
    interaction_count: int = 1
    weeks_active: int = 1
    days_since_first_interaction: int = 1
    sentiment_score: float = 0.0
    likes_received: int = 0
    replies_received: int = 0
    has_follow_up_questions: bool = False
    shares_personal_info: bool = False

class ContentRequest(BaseModel):
    lead_data: LeadData
    community_tone: str = "neutral"
    platform: str
    content_type: str = "text"

class ChatMessage(BaseModel):
    user_id: str
    message: str
    platform: str
    context: Optional[Dict[str, Any]] = None

# Mock data generators
def generate_mock_groups(keywords: List[str], platform: str) -> List[Dict[str, Any]]:
    """Generate mock group data for testing"""
    groups = []
    for i, keyword in enumerate(keywords):
        for j in range(3):  # 3 groups per keyword
            groups.append({
                'id': f'mock_{platform}_{i}_{j}',
                'name': f'Grupo {keyword.title()} {platform.title()} #{j+1}',
                'members': random.randint(5000, 50000),
                'engagement_rate': random.uniform(0.05, 0.25),
                'description': f'Comunidad dedicada a {keyword} en {platform}',
                'platform': platform,
                'score': random.randint(60, 95)
            })
    return sorted(groups, key=lambda x: x['score'], reverse=True)

def generate_mock_content(lead_data: Dict[str, Any], platform: str) -> Dict[str, Any]:
    """Generate mock content for testing"""
    templates = {
        'facebook': f"¡Hola {lead_data['name']}! Me alegra tu interés en {lead_data['comment'][:20]}... Te envío más información por DM 😊",
        'telegram': f"Hola {lead_data['name']}, vi tu mensaje sobre {lead_data['comment'][:20]}... ¿Te interesa saber más?",
        'reddit': f"Hey {lead_data['name']}, regarding your comment about {lead_data['comment'][:20]}... I can help with that."
    }
    
    return {
        'text': templates.get(platform, templates['facebook']),
        'image_url': None,
        'platform': platform,
        'tone': 'friendly',
        'personalization_score': 0.8
    }

def generate_mock_scoring(lead_data: Dict[str, Any]) -> Dict[str, Any]:
    """Generate mock lead scoring for testing"""
    # Simple scoring based on comment keywords
    comment_lower = lead_data['comment'].lower()
    
    score = 0.5  # Base score
    if any(word in comment_lower for word in ['comprar', 'precio', 'cuánto']):
        score += 0.3
    if any(word in comment_lower for word in ['información', 'detalles']):
        score += 0.2
    if lead_data['interaction_count'] > 2:
        score += 0.1
    
    score = min(score, 1.0)
    
    if score >= 0.8:
        quality = "hot"
    elif score >= 0.6:
        quality = "warm"
    elif score >= 0.4:
        quality = "cold"
    else:
        quality = "unqualified"
    
    return {
        'score': score,
        'quality': quality,
        'confidence': 0.75,
        'recommendations': [
            "Contactar por mensaje privado" if score >= 0.8 else "Enviar información adicional",
            "Seguimiento en 24-48 horas" if score >= 0.6 else "Seguimiento semanal"
        ]
    }

# API Endpoints
@app.get("/")
async def root():
    return {
        "message": "Social Media AI Manager API v2.0 (Simplified)",
        "status": "running",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "components": {
            "api": "active",
            "mock_data": "active"
        }
    }

@app.post("/search/audiences")
async def search_audiences(request: SearchRequest):
    """Search for relevant audiences across multiple platforms (mock data)"""
    try:
        results = {}
        
        for platform in request.platforms:
            platform_results = generate_mock_groups(request.keywords, platform)
            results[platform] = platform_results
        
        return {
            "status": "success",
            "results": results,
            "total_found": sum(len(platform_results) for platform_results in results.values()),
            "note": "Using mock data for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error searching audiences: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze/community-tone")
async def analyze_community_tone(texts: List[str]):
    """Analyze the tone of a community (mock analysis)"""
    try:
        # Mock tone analysis
        positive_words = ['excelente', 'genial', 'bueno', 'perfecto']
        negative_words = ['malo', 'terrible', 'problema']
        
        positive_count = sum(1 for text in texts for word in positive_words if word in text.lower())
        negative_count = sum(1 for text in texts for word in negative_words if word in text.lower())
        
        if positive_count > negative_count:
            tone = 'positive'
        elif negative_count > positive_count:
            tone = 'negative'
        else:
            tone = 'neutral'
        
        return {
            "status": "success",
            "tone_analysis": {
                "tone": tone,
                "confidence": 0.7
            },
            "key_topics": ["salud", "nutrición", "suplementos"],
            "sample_count": len(texts),
            "note": "Using mock analysis for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error analyzing community tone: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate/content")
async def generate_content(request: ContentRequest):
    """Generate personalized content for a lead (mock generation)"""
    try:
        lead_dict = request.lead_data.dict()
        content = generate_mock_content(lead_dict, request.platform)
        
        return {
            "status": "success",
            "content": content,
            "note": "Using mock content generation for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error generating content: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/score/lead")
async def score_lead(lead_data: LeadData):
    """Score a lead using mock algorithms"""
    try:
        lead_dict = lead_data.dict()
        scoring_result = generate_mock_scoring(lead_dict)
        
        return {
            "status": "success",
            "scoring_result": scoring_result,
            "note": "Using mock scoring for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error scoring lead: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat/message")
async def process_chat_message(message: ChatMessage):
    """Process a chat message and generate response (mock)"""
    try:
        # Mock response generation
        responses = [
            f"Hola! Gracias por tu mensaje: '{message.message}'. ¿En qué puedo ayudarte?",
            f"Entiendo tu consulta sobre '{message.message[:30]}...'. Te puedo ayudar con eso.",
            f"Perfecto! Veo que estás interesado en '{message.message[:20]}...'. Te contacto por privado."
        ]
        
        response_text = random.choice(responses)
        
        return {
            "status": "success",
            "response": {
                "text": response_text,
                "action": "continue_conversation",
                "priority": "normal"
            },
            "note": "Using mock chatbot for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/chat/conversation/{user_id}")
async def get_conversation_summary(user_id: str):
    """Get conversation summary for a user (mock)"""
    try:
        return {
            "status": "success",
            "summary": {
                "status": "active",
                "message_count": random.randint(1, 10),
                "platform": "whatsapp",
                "duration": random.randint(300, 3600),
                "last_intent": "product_inquiry",
                "sentiment_trend": "positive"
            },
            "note": "Using mock conversation data for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error getting conversation summary: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analytics/dashboard")
async def get_dashboard_data():
    """Get dashboard analytics data (mock)"""
    try:
        return {
            "status": "success",
            "data": {
                "total_leads": random.randint(1000, 2000),
                "hot_leads": random.randint(50, 150),
                "conversion_rate": round(random.uniform(0.08, 0.15), 3),
                "active_campaigns": random.randint(10, 20),
                "platforms_monitored": 3,
                "communities_tracked": random.randint(30, 60),
                "messages_processed_today": random.randint(100, 300),
                "ai_responses_sent": random.randint(80, 200)
            },
            "note": "Using mock analytics data for demonstration"
        }
    
    except Exception as e:
        logger.error(f"Error getting dashboard data: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

