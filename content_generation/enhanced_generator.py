# content_generation/enhanced_generator.py
import openai
import requests
import random
from typing import Dict, Any, List
import logging

class EnhancedContentGenerator:
    def __init__(self, openai_api_key: str):
        openai.api_key = openai_api_key
        self.clinical_trials_base_url = "https://clinicaltrials.gov/api/query/full_studies"
        
    def generate_personalized_content(self, 
                                    lead_data: Dict[str, Any], 
                                    community_tone: str,
                                    platform: str,
                                    content_type: str = "text") -> Dict[str, Any]:
        """Generate personalized content based on lead data and community context"""
        
        # Adapt tone based on community analysis
        tone_instructions = self._get_tone_instructions(community_tone, platform)
        
        # Get relevant clinical data if health-related
        clinical_context = ""
        if self._is_health_related(lead_data.get('interests', [])):
            clinical_context = self._get_clinical_context(lead_data.get('interests', []))
        
        prompt = f"""
        Actúa como experto en marketing de contenido y copywriting persuasivo.
        
        Contexto del lead:
        - Nombre: {lead_data.get('name', 'Usuario')}
        - Intereses: {lead_data.get('interests', [])}
        - Historial de interacción: {lead_data.get('interaction_history', 'Primera interacción')}
        - Nivel de intención: {lead_data.get('intent_level', 'medium')}
        - Plataforma: {platform}
        
        Contexto de la comunidad:
        - Tono predominante: {community_tone}
        - Instrucciones de tono: {tone_instructions}
        
        Contexto científico (si aplica):
        {clinical_context}
        
        Instrucciones:
        1. Crea contenido que resuene con el tono de la comunidad
        2. Personaliza para los intereses específicos del lead
        3. Incluye datos científicos si es relevante para salud
        4. Adapta la longitud y formato para {platform}
        5. Incluye un call-to-action apropiado para el nivel de intención
        6. Sé auténtico y evita sonar robótico
        
        Genera el contenido:
        """
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.7
            )
            
            generated_content = response.choices[0].message.content.strip()
            
            # Generate image if requested
            image_url = None
            if content_type == "image" or content_type == "mixed":
                image_url = self._generate_image(lead_data, generated_content)
            
            return {
                'text': generated_content,
                'image_url': image_url,
                'platform': platform,
                'tone': community_tone,
                'personalization_score': self._calculate_personalization_score(lead_data)
            }
            
        except Exception as e:
            logging.error(f"Error generating content: {e}")
            return self._get_fallback_content(lead_data, platform)
    
    def _get_tone_instructions(self, community_tone: str, platform: str) -> str:
        """Get specific tone instructions based on community analysis"""
        tone_map = {
            'positive': 'Usa un tono optimista y entusiasta, enfócate en beneficios positivos',
            'negative': 'Sé empático y comprensivo, enfócate en soluciones a problemas',
            'neutral': 'Mantén un tono profesional e informativo, equilibra beneficios y hechos',
            'technical': 'Usa terminología técnica apropiada, incluye datos y especificaciones',
            'casual': 'Usa un lenguaje informal y cercano, incluye emojis si es apropiado'
        }
        
        platform_adjustments = {
            'facebook': 'Formato amigable para Facebook, considera usar emojis',
            'telegram': 'Formato directo para Telegram, mensajes concisos',
            'reddit': 'Tono conversacional de Reddit, evita sonar promocional'
        }
        
        base_instruction = tone_map.get(community_tone, tone_map['neutral'])
        platform_instruction = platform_adjustments.get(platform, '')
        
        return f"{base_instruction}. {platform_instruction}"
    
    def _is_health_related(self, interests: List[str]) -> bool:
        """Check if interests are health-related"""
        health_keywords = ['salud', 'diabetes', 'nutricion', 'suplementos', 'fitness', 'medicina']
        return any(keyword in ' '.join(interests).lower() for keyword in health_keywords)
    
    def _get_clinical_context(self, interests: List[str]) -> str:
        """Get relevant clinical trial data for health-related content"""
        try:
            # This is a simplified version - in practice you'd want more sophisticated matching
            search_term = interests[0] if interests else "nutrition"
            
            params = {
                'expr': search_term,
                'fmt': 'json',
                'max_rnk': 3
            }
            
            response = requests.get(self.clinical_trials_base_url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                studies = data.get('FullStudiesResponse', {}).get('FullStudies', [])
                
                if studies:
                    study = studies[0]['Study']
                    title = study.get('ProtocolSection', {}).get('IdentificationModule', {}).get('BriefTitle', '')
                    summary = study.get('ProtocolSection', {}).get('DescriptionModule', {}).get('BriefSummary', '')
                    
                    return f"Estudio clínico relevante: {title}. {summary[:200]}..."
            
        except Exception as e:
            logging.error(f"Error fetching clinical data: {e}")
        
        return ""
    
    def _generate_image(self, lead_data: Dict[str, Any], text_content: str) -> str:
        """Generate image using DALL-E (placeholder implementation)"""
        try:
            # This would use DALL-E API in practice
            # For now, return a placeholder
            interests = lead_data.get('interests', ['health'])
            image_prompt = f"Professional, clean image related to {interests[0]}, suitable for health marketing"
            
            # Placeholder - in real implementation, you'd call DALL-E API
            logging.info(f"Would generate image with prompt: {image_prompt}")
            return "https://placeholder-image-url.com/generated-image.jpg"
            
        except Exception as e:
            logging.error(f"Error generating image: {e}")
            return None
    
    def _calculate_personalization_score(self, lead_data: Dict[str, Any]) -> float:
        """Calculate how personalized the content is"""
        score = 0.5  # Base score
        
        if lead_data.get('name'):
            score += 0.1
        if lead_data.get('interests'):
            score += 0.2
        if lead_data.get('interaction_history') != 'Primera interacción':
            score += 0.2
        
        return min(score, 1.0)
    
    def _get_fallback_content(self, lead_data: Dict[str, Any], platform: str) -> Dict[str, Any]:
        """Provide fallback content if generation fails"""
        fallback_messages = [
            f"Hola {lead_data.get('name', 'Usuario')}! Tenemos información que te puede interesar. ¿Te escribo por privado?",
            f"¡Perfecto {lead_data.get('name', 'Usuario')}! Te contacto con más detalles.",
            f"Me alegra tu interés {lead_data.get('name', 'Usuario')}! Te envío información por DM."
        ]
        
        return {
            'text': random.choice(fallback_messages),
            'image_url': None,
            'platform': platform,
            'tone': 'neutral',
            'personalization_score': 0.3
        }

# Example usage
if __name__ == "__main__":
    # This would use actual OpenAI API key in practice
    generator = EnhancedContentGenerator("your-openai-api-key")
    
    sample_lead = {
        'name': 'María',
        'interests': ['diabetes', 'nutrición'],
        'interaction_history': 'Ha comentado 3 veces sobre suplementos',
        'intent_level': 'high'
    }
    
    content = generator.generate_personalized_content(
        lead_data=sample_lead,
        community_tone='positive',
        platform='facebook',
        content_type='mixed'
    )
    
    print(f"Generated content: {content}")

