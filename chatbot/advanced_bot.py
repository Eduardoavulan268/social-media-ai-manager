# chatbot/advanced_bot.py
import openai
import asyncio
import logging
from typing import Dict, Any, List, Optional
import json
import time

class AdvancedChatBot:
    def __init__(self, openai_api_key: str):
        openai.api_key = openai_api_key
        self.conversation_history = {}
        self.intents = self._load_intents()
        self.entities = self._load_entities()
        
    def _load_intents(self) -> Dict[str, Any]:
        """Load predefined intents for conversation handling"""
        return {
            "greeting": {
                "keywords": ["hola", "buenos días", "buenas tardes", "saludos"],
                "responses": [
                    "¡Hola! ¿En qué puedo ayudarte hoy?",
                    "¡Buenos días! Estoy aquí para resolver tus dudas.",
                    "¡Hola! ¿Tienes alguna pregunta sobre nuestros productos?"
                ]
            },
            "product_inquiry": {
                "keywords": ["producto", "suplemento", "precio", "costo", "información"],
                "responses": [
                    "Te puedo ayudar con información sobre nuestros productos. ¿Qué te interesa específicamente?",
                    "Tenemos varios productos disponibles. ¿Buscas algo en particular?",
                    "¿Te gustaría conocer más detalles sobre algún producto específico?"
                ]
            },
            "health_concern": {
                "keywords": ["diabetes", "salud", "problema", "síntoma", "tratamiento"],
                "responses": [
                    "Entiendo tu preocupación por la salud. Te recomiendo consultar con un profesional médico.",
                    "Es importante que cualquier decisión sobre salud la consultes con tu médico.",
                    "Puedo compartir información general, pero siempre consulta con un especialista."
                ]
            },
            "purchase_intent": {
                "keywords": ["comprar", "adquirir", "pedido", "orden", "descuento"],
                "responses": [
                    "¡Perfecto! Te ayudo con tu compra. ¿Qué producto te interesa?",
                    "Excelente decisión. ¿Te gustaría conocer nuestras ofertas actuales?",
                    "Te puedo guiar en el proceso de compra. ¿Tienes alguna pregunta específica?"
                ]
            }
        }
    
    def _load_entities(self) -> Dict[str, List[str]]:
        """Load entities for information extraction"""
        return {
            "products": ["suplemento", "vitamina", "proteína", "omega", "magnesio", "calcio"],
            "health_conditions": ["diabetes", "hipertensión", "colesterol", "artritis", "insomnio"],
            "time_expressions": ["hoy", "mañana", "esta semana", "el próximo mes"],
            "quantities": ["uno", "dos", "tres", "varios", "muchos", "pocos"]
        }
    
    async def process_message(self, 
                            user_id: str, 
                            message: str, 
                            platform: str,
                            context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process incoming message and generate appropriate response"""
        
        # Initialize conversation history if new user
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = {
                "messages": [],
                "context": {},
                "platform": platform,
                "created_at": time.time()
            }
        
        # Add user message to history
        self.conversation_history[user_id]["messages"].append({
            "role": "user",
            "content": message,
            "timestamp": time.time()
        })
        
        # Analyze message
        analysis = await self._analyze_message(message, context or {})
        
        # Generate response
        response = await self._generate_response(user_id, message, analysis, platform)
        
        # Add bot response to history
        self.conversation_history[user_id]["messages"].append({
            "role": "assistant",
            "content": response["text"],
            "timestamp": time.time(),
            "analysis": analysis
        })
        
        return response
    
    async def _analyze_message(self, message: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze message for intent, entities, and sentiment"""
        
        # Intent classification
        intent = self._classify_intent(message)
        
        # Entity extraction
        entities = self._extract_entities(message)
        
        # Sentiment analysis (simplified)
        sentiment = self._analyze_sentiment(message)
        
        # Urgency detection
        urgency = self._detect_urgency(message)
        
        return {
            "intent": intent,
            "entities": entities,
            "sentiment": sentiment,
            "urgency": urgency,
            "requires_human": self._requires_human_handoff(intent, urgency, sentiment)
        }
    
    def _classify_intent(self, message: str) -> Dict[str, Any]:
        """Classify the intent of the message"""
        message_lower = message.lower()
        
        for intent_name, intent_data in self.intents.items():
            for keyword in intent_data["keywords"]:
                if keyword in message_lower:
                    return {
                        "name": intent_name,
                        "confidence": 0.8,
                        "matched_keyword": keyword
                    }
        
        return {"name": "unknown", "confidence": 0.3, "matched_keyword": None}
    
    def _extract_entities(self, message: str) -> Dict[str, List[str]]:
        """Extract entities from the message"""
        message_lower = message.lower()
        extracted = {}
        
        for entity_type, entity_list in self.entities.items():
            found_entities = [entity for entity in entity_list if entity in message_lower]
            if found_entities:
                extracted[entity_type] = found_entities
        
        return extracted
    
    def _analyze_sentiment(self, message: str) -> Dict[str, Any]:
        """Analyze sentiment of the message"""
        message_lower = message.lower()
        
        positive_words = ["excelente", "genial", "perfecto", "gracias", "bueno", "me gusta"]
        negative_words = ["malo", "terrible", "problema", "error", "no funciona", "decepcionado"]
        
        positive_count = sum(1 for word in positive_words if word in message_lower)
        negative_count = sum(1 for word in negative_words if word in message_lower)
        
        if positive_count > negative_count:
            return {"polarity": "positive", "score": 0.7}
        elif negative_count > positive_count:
            return {"polarity": "negative", "score": -0.7}
        else:
            return {"polarity": "neutral", "score": 0.0}
    
    def _detect_urgency(self, message: str) -> Dict[str, Any]:
        """Detect urgency in the message"""
        message_lower = message.lower()
        
        urgent_indicators = ["urgente", "rápido", "ya", "ahora", "inmediatamente", "emergencia"]
        urgency_score = sum(1 for indicator in urgent_indicators if indicator in message_lower)
        
        # Check for multiple question marks or exclamation marks
        if "???" in message or "!!!" in message:
            urgency_score += 1
        
        return {
            "level": "high" if urgency_score >= 2 else "medium" if urgency_score == 1 else "low",
            "score": min(urgency_score / 3, 1.0)
        }
    
    def _requires_human_handoff(self, intent: Dict[str, Any], urgency: Dict[str, Any], sentiment: Dict[str, Any]) -> bool:
        """Determine if conversation should be handed off to human agent"""
        
        # High urgency messages
        if urgency["level"] == "high":
            return True
        
        # Very negative sentiment
        if sentiment["polarity"] == "negative" and sentiment["score"] < -0.5:
            return True
        
        # Complex health concerns
        if intent["name"] == "health_concern" and intent["confidence"] > 0.7:
            return True
        
        # High-value purchase intents
        if intent["name"] == "purchase_intent" and intent["confidence"] > 0.8:
            return True
        
        return False
    
    async def _generate_response(self, 
                               user_id: str, 
                               message: str, 
                               analysis: Dict[str, Any], 
                               platform: str) -> Dict[str, Any]:
        """Generate appropriate response based on analysis"""
        
        # Check if human handoff is required
        if analysis["requires_human"]:
            return {
                "text": "Te voy a conectar con uno de nuestros especialistas que podrá ayudarte mejor. Un momento por favor.",
                "action": "handoff_to_human",
                "priority": "high"
            }
        
        # Get conversation context
        conversation_context = self._get_conversation_context(user_id)
        
        # Generate AI response
        try:
            prompt = self._build_prompt(message, analysis, conversation_context, platform)
            
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.7
            )
            
            ai_response = response.choices[0].message.content.strip()
            
            return {
                "text": ai_response,
                "action": "continue_conversation",
                "priority": "normal",
                "suggestions": self._get_response_suggestions(analysis)
            }
            
        except Exception as e:
            logging.error(f"Error generating AI response: {e}")
            return self._get_fallback_response(analysis)
    
    def _get_conversation_context(self, user_id: str) -> str:
        """Get relevant conversation context"""
        if user_id not in self.conversation_history:
            return "Primera conversación con el usuario."
        
        recent_messages = self.conversation_history[user_id]["messages"][-4:]  # Last 4 messages
        context_summary = "Conversación reciente:\n"
        
        for msg in recent_messages:
            role = "Usuario" if msg["role"] == "user" else "Bot"
            context_summary += f"{role}: {msg['content']}\n"
        
        return context_summary
    
    def _build_prompt(self, 
                     message: str, 
                     analysis: Dict[str, Any], 
                     context: str, 
                     platform: str) -> str:
        """Build prompt for AI response generation"""
        
        return f"""
        Eres un asistente virtual especializado en productos de salud y suplementos.
        
        Contexto de la conversación:
        {context}
        
        Mensaje actual del usuario: "{message}"
        
        Análisis del mensaje:
        - Intención detectada: {analysis['intent']['name']}
        - Sentimiento: {analysis['sentiment']['polarity']}
        - Urgencia: {analysis['urgency']['level']}
        - Entidades encontradas: {analysis['entities']}
        
        Plataforma: {platform}
        
        Instrucciones:
        1. Responde de manera natural y empática
        2. Adapta el tono a la plataforma ({platform})
        3. Si es sobre salud, recuerda mencionar consultar con un médico
        4. Si muestra interés de compra, ofrece ayuda específica
        5. Mantén la respuesta concisa (máximo 100 palabras)
        6. Sé profesional pero cercano
        
        Genera una respuesta apropiada:
        """
    
    def _get_response_suggestions(self, analysis: Dict[str, Any]) -> List[str]:
        """Get suggested follow-up actions"""
        suggestions = []
        
        if analysis["intent"]["name"] == "product_inquiry":
            suggestions.extend([
                "Enviar catálogo de productos",
                "Programar consulta personalizada",
                "Ofrecer descuento de primera compra"
            ])
        elif analysis["intent"]["name"] == "purchase_intent":
            suggestions.extend([
                "Procesar pedido",
                "Explicar métodos de pago",
                "Confirmar dirección de envío"
            ])
        elif analysis["intent"]["name"] == "health_concern":
            suggestions.extend([
                "Recomendar consulta médica",
                "Compartir información educativa",
                "Conectar con especialista"
            ])
        
        return suggestions
    
    def _get_fallback_response(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Provide fallback response when AI generation fails"""
        intent_name = analysis["intent"]["name"]
        
        if intent_name in self.intents:
            fallback_text = self.intents[intent_name]["responses"][0]
        else:
            fallback_text = "Gracias por tu mensaje. ¿Podrías darme más detalles sobre lo que necesitas?"
        
        return {
            "text": fallback_text,
            "action": "continue_conversation",
            "priority": "normal"
        }
    
    def get_conversation_summary(self, user_id: str) -> Dict[str, Any]:
        """Get summary of conversation with user"""
        if user_id not in self.conversation_history:
            return {"status": "no_conversation"}
        
        history = self.conversation_history[user_id]
        messages = history["messages"]
        
        return {
            "status": "active",
            "message_count": len(messages),
            "platform": history["platform"],
            "duration": time.time() - history["created_at"],
            "last_intent": messages[-1].get("analysis", {}).get("intent", {}).get("name", "unknown") if messages else "unknown",
            "sentiment_trend": self._analyze_sentiment_trend(messages)
        }
    
    def _analyze_sentiment_trend(self, messages: List[Dict[str, Any]]) -> str:
        """Analyze sentiment trend in conversation"""
        user_messages = [msg for msg in messages if msg["role"] == "user"]
        
        if len(user_messages) < 2:
            return "insufficient_data"
        
        recent_sentiment = user_messages[-1].get("analysis", {}).get("sentiment", {}).get("score", 0)
        earlier_sentiment = user_messages[0].get("analysis", {}).get("sentiment", {}).get("score", 0)
        
        if recent_sentiment > earlier_sentiment + 0.2:
            return "improving"
        elif recent_sentiment < earlier_sentiment - 0.2:
            return "declining"
        else:
            return "stable"

# Example usage
if __name__ == "__main__":
    import asyncio
    
    async def test_bot():
        bot = AdvancedChatBot("your-openai-api-key")
        
        # Test conversation
        response1 = await bot.process_message(
            user_id="user123",
            message="Hola, tengo diabetes y busco un suplemento",
            platform="whatsapp"
        )
        print(f"Response 1: {response1}")
        
        response2 = await bot.process_message(
            user_id="user123",
            message="¿Cuánto cuesta y dónde puedo comprarlo?",
            platform="whatsapp"
        )
        print(f"Response 2: {response2}")
        
        # Get conversation summary
        summary = bot.get_conversation_summary("user123")
        print(f"Conversation summary: {summary}")
    
    # Run test
    # asyncio.run(test_bot())

