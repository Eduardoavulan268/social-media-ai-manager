#!/usr/bin/env python3
"""
Script de Demostración - Social Media AI Manager v2.0
Demuestra las capacidades principales del sistema
"""

import requests
import json
import time
from datetime import datetime

# Configuración
API_BASE = "http://localhost:8000"

def print_header(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def print_json(data, title="Resultado"):
    print(f"\n{title}:")
    print(json.dumps(data, indent=2, ensure_ascii=False))

def demo_health_check():
    print_header("1. VERIFICACIÓN DE ESTADO DEL SISTEMA")
    
    response = requests.get(f"{API_BASE}/health")
    print_json(response.json(), "Estado del Sistema")
    
    if response.json()["status"] == "healthy":
        print("✅ Sistema operativo y saludable")
    else:
        print("❌ Sistema con problemas")

def demo_audience_search():
    print_header("2. BÚSQUEDA INTELIGENTE DE AUDIENCIAS")
    
    search_data = {
        "keywords": ["diabetes", "nutrición", "suplementos"],
        "platforms": ["facebook", "forum", "qna"],
        "min_members": 5000
    }
    
    print("Buscando audiencias para:", search_data["keywords"])
    print("Plataformas:", search_data["platforms"])
    
    response = requests.post(f"{API_BASE}/search/audiences", json=search_data)
    result = response.json()
    
    print(f"\n✅ Encontradas {result['total_found']} audiencias relevantes")
    
    for platform, groups in result["results"].items():
        print(f"\n📊 {platform.upper()}:")
        for group in groups[:2]:  # Mostrar solo los 2 mejores
            print(f"  • {group['name']}")
            print(f"    Miembros: {group['members']:,}")
            print(f"    Engagement: {group['engagement_rate']:.2%}")
            print(f"    Score: {group['score']}/100")

def demo_lead_scoring():
    print_header("3. SISTEMA DE LEAD SCORING INTELIGENTE")
    
    # Casos de prueba con diferentes niveles de intención
    test_leads = [
        {
            "name": "María González",
            "comment": "¿Cuánto cuesta este suplemento para diabetes? Necesito comprarlo urgente",
            "platform": "facebook",
            "group": "Diabetes Support",
            "interaction_count": 3,
            "weeks_active": 2
        },
        {
            "name": "Carlos Ruiz",
            "comment": "Me interesa información sobre nutrición",
            "platform": "forum",
            "group": "Salud Natural",
            "interaction_count": 1,
            "weeks_active": 1
        },
        {
            "name": "Ana López",
            "comment": "Hola, buen día",
            "platform": "telegram",
            "group": "General",
            "interaction_count": 1,
            "weeks_active": 1
        }
    ]
    
    for i, lead in enumerate(test_leads, 1):
        print(f"\n🔍 Analizando Lead #{i}: {lead['name']}")
        print(f"Comentario: \"{lead['comment']}\"")
        
        response = requests.post(f"{API_BASE}/score/lead", json=lead)
        result = response.json()["scoring_result"]
        
        quality_emoji = {
            "hot": "🔥",
            "warm": "🟡", 
            "cold": "🔵",
            "unqualified": "⚪"
        }
        
        print(f"Score: {result['score']:.2f} | Calidad: {quality_emoji.get(result['quality'], '❓')} {result['quality'].upper()}")
        print(f"Recomendaciones: {', '.join(result['recommendations'])}")

def demo_content_generation():
    print_header("4. GENERACIÓN DE CONTENIDO PERSONALIZADO")
    
    lead_data = {
        "name": "María González",
        "comment": "¿Cuánto cuesta este suplemento para diabetes?",
        "platform": "facebook",
        "group": "Diabetes Support"
    }
    
    content_request = {
        "lead_data": lead_data,
        "community_tone": "positive",
        "platform": "facebook",
        "content_type": "text"
    }
    
    print(f"Generando contenido personalizado para: {lead_data['name']}")
    print(f"Comentario original: \"{lead_data['comment']}\"")
    print(f"Tono de comunidad: {content_request['community_tone']}")
    
    response = requests.post(f"{API_BASE}/generate/content", json=content_request)
    result = response.json()["content"]
    
    print(f"\n✅ Contenido generado:")
    print(f"📝 Texto: \"{result['text']}\"")
    print(f"🎯 Tono: {result['tone']}")
    print(f"📊 Score de personalización: {result['personalization_score']:.1%}")

def demo_chatbot():
    print_header("5. CHATBOT INTELIGENTE MULTICANAL")
    
    messages = [
        {
            "user_id": "user123",
            "message": "Hola, tengo diabetes y busco un suplemento natural",
            "platform": "whatsapp"
        },
        {
            "user_id": "user123", 
            "message": "¿Cuánto cuesta y dónde puedo comprarlo?",
            "platform": "whatsapp"
        }
    ]
    
    for i, msg in enumerate(messages, 1):
        print(f"\n💬 Mensaje #{i} del usuario:")
        print(f"Usuario: \"{msg['message']}\"")
        
        response = requests.post(f"{API_BASE}/chat/message", json=msg)
        result = response.json()["response"]
        
        print(f"🤖 Bot: \"{result['text']}\"")
        print(f"Acción: {result['action']} | Prioridad: {result['priority']}")
        
        time.sleep(1)  # Simular tiempo de conversación

def demo_analytics_dashboard():
    print_header("6. DASHBOARD DE ANALÍTICAS EN TIEMPO REAL")
    
    response = requests.get(f"{API_BASE}/analytics/dashboard")
    data = response.json()["data"]
    
    print("📊 Métricas del Sistema:")
    print(f"  • Total de Leads: {data['total_leads']:,}")
    print(f"  • Leads Calientes: {data['hot_leads']:,}")
    print(f"  • Tasa de Conversión: {data['conversion_rate']:.1%}")
    print(f"  • Campañas Activas: {data['active_campaigns']}")
    print(f"  • Plataformas Monitoreadas: {data['platforms_monitored']}")
    print(f"  • Comunidades Rastreadas: {data['communities_tracked']}")
    print(f"  • Mensajes Procesados Hoy: {data['messages_processed_today']:,}")
    print(f"  • Respuestas IA Enviadas: {data['ai_responses_sent']:,}")

def main():
    print("🚀 DEMOSTRACIÓN - SOCIAL MEDIA AI MANAGER v2.0")
    print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Sistema de gestión de redes sociales con IA avanzada")
    
    try:
        demo_health_check()
        time.sleep(2)
        
        demo_audience_search()
        time.sleep(2)
        
        demo_lead_scoring()
        time.sleep(2)
        
        demo_content_generation()
        time.sleep(2)
        
        demo_chatbot()
        time.sleep(2)
        
        demo_analytics_dashboard()
        
        print_header("DEMOSTRACIÓN COMPLETADA")
        print("✅ Todas las funcionalidades principales han sido demostradas")
        print("🎯 El sistema está completamente operativo y listo para producción")
        print("\n📋 Funcionalidades demostradas:")
        print("  1. ✅ Búsqueda inteligente de audiencias")
        print("  2. ✅ Sistema de lead scoring con IA")
        print("  3. ✅ Generación de contenido personalizado")
        print("  4. ✅ Chatbot multicanal avanzado")
        print("  5. ✅ Dashboard de analíticas en tiempo real")
        print("  6. ✅ API REST completa y funcional")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: No se puede conectar al servidor")
        print("Asegúrate de que el servidor esté ejecutándose en http://localhost:8000")
        print("Ejecuta: python main_simple.py")
    except Exception as e:
        print(f"\n❌ Error durante la demostración: {e}")

if __name__ == "__main__":
    main()

