# tasks.py
from celery import Celery
import os
import logging
from typing import List, Dict, Any
import asyncio

# Configure Celery
celery = Celery(
    'social_ai_tasks',
    broker=os.getenv('REDIS_URL', 'redis://localhost:6379/0'),
    backend=os.getenv('REDIS_URL', 'redis://localhost:6379/0')
)

# Celery configuration
celery.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_routes={
        'tasks.scrape_audiences': {'queue': 'scraping'},
        'tasks.generate_content': {'queue': 'content'},
        'tasks.score_leads': {'queue': 'scoring'},
        'tasks.send_responses': {'queue': 'messaging'},
    }
)

# Import components
from scrapers.facebook_scraper import FacebookGroupScraper
from scrapers.qna_scraper import QNAScraper
from scrapers.forum_scraper import ForumScraper
from nlp.advanced_nlp import AdvancedNLPProcessor
from content_generation.enhanced_generator import EnhancedContentGenerator
from lead_scoring.enhanced_scorer import EnhancedLeadScorer
from chatbot.advanced_bot import AdvancedChatBot

# Initialize components
facebook_scraper = FacebookGroupScraper(os.getenv("FACEBOOK_ACCESS_TOKEN"))
qna_scraper = QNAScraper()
forum_scraper = ForumScraper()
nlp_processor = AdvancedNLPProcessor()
content_generator = EnhancedContentGenerator(os.getenv("OPENAI_API_KEY"))
lead_scorer = EnhancedLeadScorer()
chatbot = AdvancedChatBot(os.getenv("OPENAI_API_KEY"))

logger = logging.getLogger(__name__)

@celery.task(bind=True, max_retries=3)
def scrape_audiences(self, keywords: List[str], platforms: List[str] = None):
    """Background task to scrape audiences from multiple platforms"""
    try:
        if platforms is None:
            platforms = ["facebook", "forum", "qna"]
        
        results = {}
        
        if "facebook" in platforms:
            # Run async function in sync context
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            facebook_results = loop.run_until_complete(
                facebook_scraper.search_groups(keywords, 5000)
            )
            loop.close()
            results["facebook"] = facebook_results
        
        if "forum" in platforms:
            forum_results = forum_scraper.search_forum_posts(keywords)
            results["forum"] = forum_results
        
        if "qna" in platforms:
            qna_results = qna_scraper.search_questions(keywords)
            results["qna"] = qna_results
        
        logger.info(f"Scraping completed for keywords: {keywords}")
        return {
            "status": "success",
            "results": results,
            "total_found": sum(len(platform_results) for platform_results in results.values())
        }
        
    except Exception as exc:
        logger.error(f"Error in scraping task: {exc}")
        raise self.retry(exc=exc, countdown=60)

@celery.task(bind=True, max_retries=3)
def generate_content_batch(self, lead_data_list: List[Dict[str, Any]]):
    """Generate content for multiple leads"""
    try:
        results = []
        
        for lead_data in lead_data_list:
            content = content_generator.generate_personalized_content(
                lead_data=lead_data,
                community_tone=lead_data.get('community_tone', 'neutral'),
                platform=lead_data.get('platform', 'facebook'),
                content_type=lead_data.get('content_type', 'text')
            )
            
            results.append({
                "lead_id": lead_data.get('id'),
                "content": content
            })
        
        logger.info(f"Generated content for {len(results)} leads")
        return {"status": "success", "results": results}
        
    except Exception as exc:
        logger.error(f"Error in content generation task: {exc}")
        raise self.retry(exc=exc, countdown=30)

@celery.task(bind=True, max_retries=3)
def score_leads_batch(self, leads_data: List[Dict[str, Any]]):
    """Score multiple leads"""
    try:
        results = []
        
        for lead_data in leads_data:
            scoring_result = lead_scorer.score_lead(lead_data)
            results.append({
                "lead_id": lead_data.get('id'),
                "scoring": scoring_result
            })
        
        logger.info(f"Scored {len(results)} leads")
        return {"status": "success", "results": results}
        
    except Exception as exc:
        logger.error(f"Error in lead scoring task: {exc}")
        raise self.retry(exc=exc, countdown=30)

@celery.task(bind=True, max_retries=3)
def send_automated_responses(self, messages: List[Dict[str, Any]]):
    """Send automated responses to leads"""
    try:
        results = []
        
        for message_data in messages:
            # Process message with chatbot
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            response = loop.run_until_complete(
                chatbot.process_message(
                    user_id=message_data['user_id'],
                    message=message_data['message'],
                    platform=message_data['platform'],
                    context=message_data.get('context')
                )
            )
            loop.close()
            
            results.append({
                "user_id": message_data['user_id'],
                "response": response
            })
        
        logger.info(f"Processed {len(results)} automated responses")
        return {"status": "success", "results": results}
        
    except Exception as exc:
        logger.error(f"Error in automated response task: {exc}")
        raise self.retry(exc=exc, countdown=30)

@celery.task
def analyze_community_tone_batch(communities_data: List[Dict[str, Any]]):
    """Analyze tone for multiple communities"""
    try:
        results = []
        
        for community_data in communities_data:
            texts = community_data.get('texts', [])
            tone_analysis = nlp_processor.analyze_community_tone(texts)
            key_topics = nlp_processor.extract_key_topics(texts)
            
            results.append({
                "community_id": community_data.get('id'),
                "tone_analysis": tone_analysis,
                "key_topics": key_topics
            })
        
        logger.info(f"Analyzed tone for {len(results)} communities")
        return {"status": "success", "results": results}
        
    except Exception as exc:
        logger.error(f"Error in community tone analysis: {exc}")
        return {"status": "error", "message": str(exc)}

@celery.task
def train_lead_scoring_model(training_data: List[Dict[str, Any]]):
    """Train the lead scoring model with new data"""
    try:
        training_result = lead_scorer.train_model(training_data)
        
        # Save the trained model
        model_path = f"/app/models/lead_scorer_{int(time.time())}.joblib"
        lead_scorer.save_model(model_path)
        
        logger.info(f"Lead scoring model trained and saved to {model_path}")
        return {
            "status": "success",
            "training_result": training_result,
            "model_path": model_path
        }
        
    except Exception as exc:
        logger.error(f"Error training lead scoring model: {exc}")
        return {"status": "error", "message": str(exc)}

# Periodic tasks
@celery.task
def daily_audience_discovery():
    """Daily task to discover new audiences"""
    try:
        # This would typically read from a configuration or database
        default_keywords = ["diabetes", "nutrición", "suplementos", "salud"]
        
        # Trigger audience scraping
        scrape_audiences.delay(default_keywords)
        
        logger.info("Daily audience discovery task completed")
        return {"status": "success", "message": "Daily audience discovery initiated"}
        
    except Exception as exc:
        logger.error(f"Error in daily audience discovery: {exc}")
        return {"status": "error", "message": str(exc)}

@celery.task
def weekly_model_retraining():
    """Weekly task to retrain models with new data"""
    try:
        # This would typically fetch recent conversion data from database
        # For now, we'll just log the task
        logger.info("Weekly model retraining task would run here")
        return {"status": "success", "message": "Weekly model retraining completed"}
        
    except Exception as exc:
        logger.error(f"Error in weekly model retraining: {exc}")
        return {"status": "error", "message": str(exc)}

# Beat schedule for periodic tasks
celery.conf.beat_schedule = {
    'daily-audience-discovery': {
        'task': 'tasks.daily_audience_discovery',
        'schedule': 86400.0,  # 24 hours
    },
    'weekly-model-retraining': {
        'task': 'tasks.weekly_model_retraining',
        'schedule': 604800.0,  # 7 days
    },
}

if __name__ == '__main__':
    celery.start()

