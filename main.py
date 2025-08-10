# main.py
from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import asyncio
import logging
import os
from datetime import datetime

# Import our custom modules
from scrapers.facebook_scraper import FacebookGroupScraper
from scrapers.qna_scraper import QNAScraper
from scrapers.forum_scraper import ForumScraper
from nlp.advanced_nlp import AdvancedNLPProcessor
from content_generation.enhanced_generator import EnhancedContentGenerator
from lead_scoring.enhanced_scorer import EnhancedLeadScorer
from chatbot.advanced_bot import AdvancedChatBot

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
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
facebook_scraper = FacebookGroupScraper(os.getenv("FACEBOOK_ACCESS_TOKEN"))
qna_scraper = QNAScraper()
forum_scraper = ForumScraper()
nlp_processor = AdvancedNLPProcessor()
content_generator = EnhancedContentGenerator(os.getenv("OPENAI_API_KEY"))
lead_scorer = EnhancedLeadScorer()
chatbot = AdvancedChatBot(os.getenv("OPENAI_API_KEY"))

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

# API Endpoints

@app.get("/")
async def root():
    return {
        "message": "Social Media AI Manager API v2.0",
        "status": "running",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "components": {
            "nlp_processor": "active",
            "content_generator": "active",
            "lead_scorer": "active",
            "chatbot": "active"
        }
    }

@app.post("/search/audiences")
async def search_audiences(request: SearchRequest):
    """Search for relevant audiences across multiple platforms"""
    try:
        results = {}
        
        if "facebook" in request.platforms:
            facebook_groups = await facebook_scraper.search_groups(
                request.keywords, 
                request.min_members
            )
            results["facebook"] = facebook_groups
        
        if "forum" in request.platforms:
            forum_posts = forum_scraper.search_forum_posts(request.keywords)
            results["forum"] = forum_posts
        
        if "qna" in request.platforms:
            qna_questions = qna_scraper.search_questions(request.keywords)
            results["qna"] = qna_questions
        
        return {
            "status": "success",
            "results": results,
            "total_found": sum(len(platform_results) for platform_results in results.values())
        }
    
    except Exception as e:
        logger.error(f"Error searching audiences: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze/community-tone")
async def analyze_community_tone(texts: List[str]):
    """Analyze the tone of a community based on sample texts"""
    try:
        tone_analysis = nlp_processor.analyze_community_tone(texts)
        key_topics = nlp_processor.extract_key_topics(texts)
        
        return {
            "status": "success",
            "tone_analysis": tone_analysis,
            "key_topics": key_topics,
            "sample_count": len(texts)
        }
    
    except Exception as e:
        logger.error(f"Error analyzing community tone: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate/content")
async def generate_content(request: ContentRequest):
    """Generate personalized content for a lead"""
    try:
        lead_dict = request.lead_data.dict()
        
        content = content_generator.generate_personalized_content(
            lead_data=lead_dict,
            community_tone=request.community_tone,
            platform=request.platform,
            content_type=request.content_type
        )
        
        return {
            "status": "success",
            "content": content
        }
    
    except Exception as e:
        logger.error(f"Error generating content: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/score/lead")
async def score_lead(lead_data: LeadData):
    """Score a lead using advanced ML algorithms"""
    try:
        lead_dict = lead_data.dict()
        scoring_result = lead_scorer.score_lead(lead_dict)
        
        return {
            "status": "success",
            "scoring_result": scoring_result
        }
    
    except Exception as e:
        logger.error(f"Error scoring lead: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat/message")
async def process_chat_message(message: ChatMessage):
    """Process a chat message and generate response"""
    try:
        response = await chatbot.process_message(
            user_id=message.user_id,
            message=message.message,
            platform=message.platform,
            context=message.context
        )
        
        return {
            "status": "success",
            "response": response
        }
    
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/chat/conversation/{user_id}")
async def get_conversation_summary(user_id: str):
    """Get conversation summary for a user"""
    try:
        summary = chatbot.get_conversation_summary(user_id)
        
        return {
            "status": "success",
            "summary": summary
        }
    
    except Exception as e:
        logger.error(f"Error getting conversation summary: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/train/lead-scorer")
async def train_lead_scorer(training_data: List[Dict[str, Any]]):
    """Train the lead scoring model with historical data"""
    try:
        training_result = lead_scorer.train_model(training_data)
        
        return {
            "status": "success",
            "training_result": training_result
        }
    
    except Exception as e:
        logger.error(f"Error training lead scorer: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analytics/dashboard")
async def get_dashboard_data():
    """Get dashboard analytics data"""
    try:
        # This would typically fetch from database
        # For now, return mock data
        return {
            "status": "success",
            "data": {
                "total_leads": 1250,
                "hot_leads": 89,
                "conversion_rate": 0.12,
                "active_campaigns": 15,
                "platforms_monitored": 3,
                "communities_tracked": 45,
                "messages_processed_today": 234,
                "ai_responses_sent": 156
            }
        }
    
    except Exception as e:
        logger.error(f"Error getting dashboard data: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Background tasks
@app.post("/tasks/scrape-audiences")
async def start_audience_scraping(background_tasks: BackgroundTasks, keywords: List[str]):
    """Start background audience scraping task"""
    background_tasks.add_task(scrape_audiences_background, keywords)
    return {"status": "task_started", "message": "Audience scraping started in background"}

async def scrape_audiences_background(keywords: List[str]):
    """Background task for audience scraping"""
    try:
        logger.info(f"Starting background scraping for keywords: {keywords}")
        
        # This would typically save results to database
        facebook_results = await facebook_scraper.search_groups(keywords, 5000)
        forum_results = forum_scraper.search_forum_posts(keywords)
        qna_results = qna_scraper.search_questions(keywords)
        
        logger.info(f"Background scraping completed. Found {len(facebook_results)} Facebook groups, {len(forum_results)} forum posts, {len(qna_results)} Q&A questions")
        
    except Exception as e:
        logger.error(f"Error in background scraping: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

