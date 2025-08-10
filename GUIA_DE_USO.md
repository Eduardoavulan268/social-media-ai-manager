# Guía Detallada y Didáctica para Utilizar el Social Media AI Manager v2.0

¡Bienvenido al Social Media AI Manager v2.0! Esta guía te ayudará a entender y utilizar todas las potentes funcionalidades de esta aplicación, diseñada para optimizar tu estrategia de marketing en redes sociales con inteligencia artificial.

## 🚀 1. Introducción al Sistema

El Social Media AI Manager v2.0 es una herramienta integral que automatiza y mejora el proceso de marketing digital, desde la identificación de audiencias hasta la conversión de leads. Utiliza inteligencia artificial avanzada para:

*   **Encontrar audiencias de nicho:** Identifica grupos, foros y comunidades relevantes en diversas plataformas.
*   **Generar contenido personalizado:** Crea publicaciones adaptadas al tono y los intereses de cada comunidad.
*   **Clasificar leads inteligentemente:** Prioriza a los "compradores duros" basándose en su comportamiento e intención.
*   **Automatizar respuestas:** Interactúa con los leads de manera contextual y eficiente.
*   **Proporcionar analíticas en tiempo real:** Ofrece un dashboard para monitorear el rendimiento de tus campañas.

## 🛠️ 2. Cómo Poner en Marcha la Aplicación (Despliegue Local)

Antes de usar la aplicación, necesitas tenerla funcionando. Aquí te explicamos cómo hacerlo de forma local. Tienes dos opciones:

### Opción A: Despliegue Completo con Docker (Recomendado para Producción)

Esta opción es la más robusta y simula un entorno de producción, incluyendo base de datos, caché, servidor web y monitoreo. Necesitarás tener Docker y Docker Compose instalados en tu sistema.

1.  **Configura tus Variables de Entorno:**
    *   Abre una terminal en la raíz del proyecto (donde se encuentra `docker-compose.yml`).
    *   Copia el archivo de ejemplo de variables de entorno:
        ```bash
        cp .env.example .env
        ```
    *   Abre el archivo `.env` recién creado con un editor de texto. Deberás reemplazar los valores `your-openai-api-key-here`, `your-facebook-access-token-here`, etc., con tus claves API reales. Si no tienes estas claves, puedes dejar los valores de ejemplo para probar la funcionalidad con datos simulados (aunque algunas características avanzadas no funcionarán completamente sin las claves reales).

2.  **Inicia Todos los Servicios:**
    *   Desde la misma terminal, ejecuta el siguiente comando. Esto construirá las imágenes de Docker y levantará todos los contenedores (API, base de datos, Redis, Nginx, Prometheus, Grafana, workers de Celery):
        ```bash
        docker-compose up -d
        ```
    *   El `-d` al final significa que los servicios se ejecutarán en segundo plano.

3.  **Verifica el Estado de los Servicios:**
    *   Puedes verificar que todos los servicios estén corriendo con:
        ```bash
        docker-compose ps
        ```
    *   Espera unos minutos para que todos los servicios se inicien completamente (especialmente la base de datos y los workers).

4.  **Accede a la Aplicación:**
    *   **Frontend (Interfaz de Usuario):** Abre tu navegador web y ve a `http://localhost:80`
    *   **API (Backend):** Puedes interactuar directamente con la API en `http://localhost:8000` (útil para desarrolladores o para probar endpoints específicos).
    *   **Grafana (Monitoreo):** Accede al dashboard de monitoreo en `http://localhost:3000`. Las credenciales por defecto son `admin`/`admin`.

### Opción B: Desarrollo Local (Más Rápido para Pruebas Rápidas)

Esta opción es más ligera y te permite probar la aplicación sin necesidad de Docker, ideal para desarrollo o pruebas rápidas de funcionalidades específicas. Utiliza una versión simplificada del backend que no requiere todas las dependencias pesadas.

1.  **Prepara el Entorno Python:**
    *   Asegúrate de tener Python 3.9+ instalado.
    *   Abre una terminal en la raíz del proyecto.
    *   Instala las dependencias simplificadas:
        ```bash
        pip install -r requirements_simple.txt
        ```

2.  **Inicia el Backend Simplificado:**
    *   Desde la misma terminal, ejecuta:
        ```bash
        python main_simple.py
        ```
    *   Esto iniciará el servidor FastAPI en `http://localhost:8000`.

3.  **Inicia el Frontend (en otra terminal):**
    *   Abre una **nueva terminal**.
    *   Navega al directorio del frontend:
        ```bash
        cd frontend
        ```
    *   Instala las dependencias de Node.js (si no lo has hecho antes):
        ```bash
        npm install
        ```
    *   Inicia la aplicación React:
        ```bash
        npm start
        ```
    *   Esto abrirá la aplicación en tu navegador, generalmente en `http://localhost:3000`.

## 🖥️ 3. Recorrido por la Interfaz de Usuario (Frontend)

Una vez que la aplicación esté en marcha, accederás a una interfaz intuitiva diseñada para facilitar la gestión de tus campañas de marketing.

### 3.1. Dashboard Principal

Al iniciar sesión (o al cargar la página si no hay autenticación configurada), verás el Dashboard principal. Aquí encontrarás un resumen ejecutivo de tus métricas clave:

*   **Total de Leads:** Número total de prospectos identificados.
*   **Leads Calientes:** Leads con alta intención de compra, listos para ser contactados.
*   **Tasa de Conversión:** Porcentaje de leads que se han convertido en clientes.
*   **Campañas Activas:** Número de campañas de marketing en curso.
*   **Plataformas Monitoreadas:** Cantidad de redes sociales y foros que el sistema está rastreando.
*   **Comunidades Rastreadas:** Número de grupos y canales específicos que se están analizando.
*   **Mensajes Procesados Hoy:** Cantidad de interacciones gestionadas por el sistema en el día.
*   **Respuestas IA Enviadas:** Número de respuestas automáticas generadas por la IA.

Utiliza el botón **


Actualizar** para refrescar los datos.

### 3.2. Búsqueda de Audiencias

Esta sección te permite encontrar nuevas comunidades y grupos relevantes para tu nicho.

1.  **Navega a la Sección:** Haz clic en **Búsqueda de Audiencias** en el menú lateral.
2.  **Ingresa Palabras Clave:** En el campo de texto, escribe las palabras clave relacionadas con tu nicho (ej., `diabetes, nutrición, suplementos`). Puedes usar comas para separar múltiples palabras clave.
3.  **Selecciona Plataformas:** Elige las plataformas donde deseas buscar (Facebook, Foros, Q&A). Puedes seleccionar una o varias.
4.  **Haz Clic en Buscar:** El sistema realizará una búsqueda y te mostrará los resultados organizados por plataforma. Para cada grupo o comunidad, verás:
    *   **Nombre:** El nombre de la comunidad.
    *   **Miembros:** La cantidad de miembros (indicador de tamaño).
    *   **Engagement:** Un porcentaje que indica la actividad y participación de los miembros.
    *   **Score:** Una puntuación de 0 a 100 que evalúa el potencial de la audiencia para tu campaña. Un score alto (verde) indica una audiencia muy prometedora.

Esta información te ayudará a identificar las comunidades más valiosas para tus campañas.

### 3.3. Gestión de Leads (En Desarrollo)

Esta sección, actualmente en desarrollo, te permitirá visualizar y gestionar los leads identificados por el sistema. Aquí podrás ver el score de cada lead, su historial de interacciones y las recomendaciones de seguimiento.

### 3.4. Generación de Contenido (En Desarrollo)

Esta sección te permitirá generar contenido hiper-personalizado para tus campañas. Podrás seleccionar un lead o una comunidad, y la IA creará posts adaptados al tono y los intereses específicos, incluso incorporando datos científicos si es relevante para el nicho de salud.

### 3.5. Chatbot (En Desarrollo)

Aquí podrás interactuar con el chatbot inteligente, que automatiza las respuestas a los leads. Podrás ver las conversaciones en curso, el análisis de intención y sentimiento de los mensajes, y la transferencia a agentes humanos cuando sea necesario.

### 3.6. Analíticas (En Desarrollo)

Esta sección ofrecerá visualizaciones más detalladas de las métricas de rendimiento, incluyendo gráficos de tendencias, embudos de conversión y reportes personalizados para un análisis profundo de tus campañas.

## ⚙️ 4. Uso de la API (Para Desarrolladores)

El corazón del Social Media AI Manager es su API RESTful, que permite la integración con otros sistemas o el desarrollo de funcionalidades personalizadas. Si eres desarrollador, puedes interactuar directamente con la API.

### 4.1. Documentación de la API (Swagger UI)

Una vez que el backend esté corriendo (ya sea con Docker o localmente), puedes acceder a la documentación interactiva de la API:

*   Abre tu navegador y ve a `http://localhost:8000/docs`

Aquí encontrarás una interfaz de Swagger UI que lista todos los endpoints disponibles, sus parámetros de entrada, los modelos de datos y los posibles resultados. Puedes probar los endpoints directamente desde esta interfaz.

### 4.2. Endpoints Clave

Aquí te presentamos algunos de los endpoints más importantes:

*   **`GET /`**: Verifica que la API está funcionando.
    *   Ejemplo de respuesta: `{"message": "Social Media AI Manager API v2.0", "status": "running", ...}`

*   **`GET /health`**: Comprueba el estado de los componentes del sistema.
    *   Ejemplo de respuesta: `{"status": "healthy", "components": {...}}`

*   **`POST /search/audiences`**: Busca audiencias relevantes.
    *   **Parámetros:** `keywords` (lista de strings), `platforms` (lista de strings, ej. `["facebook", "forum", "qna"]`), `min_members` (int).
    *   **Ejemplo de uso (con `curl`):**
        ```bash
        curl -X POST "http://localhost:8000/search/audiences" \
          -H "accept: application/json" \
          -H "Content-Type: application/json" \
          -d 
        ```
        ```json
        {
          "keywords": ["diabetes", "nutricion"],
          "platforms": ["facebook", "forum"],
          "min_members": 5000
        }
        ```

*   **`POST /score/lead`**: Calcula el score de un lead.
    *   **Parámetros:** `LeadData` (objeto con `name`, `comment`, `platform`, `group`, etc.).
    *   **Ejemplo de uso (con `curl`):**
        ```bash
        curl -X POST "http://localhost:8000/score/lead" \
          -H "accept: application/json" \
          -H "Content-Type: application/json" \
          -d 
        ```
        ```json
        {
          "name": "María",
          "comment": "¿Cuánto cuesta este suplemento para diabetes?",
          "platform": "facebook",
          "group": "Diabetes Support",
          "interaction_count": 3,
          "weeks_active": 2
        }
        ```

*   **`POST /generate/content`**: Genera contenido personalizado.
    *   **Parámetros:** `ContentRequest` (objeto con `lead_data`, `community_tone`, `platform`, `content_type`).
    *   **Ejemplo de uso (con `curl`):**
        ```bash
        curl -X POST "http://localhost:8000/generate/content" \
          -H "accept: application/json" \
          -H "Content-Type: application/json" \
          -d 
        ```
        ```json
        {
          "lead_data": {"name": "María", "comment": "Me interesa información sobre suplementos", "platform": "facebook", "group": "Salud Natural"},
          "community_tone": "positive",
          "platform": "facebook"
        }
        ```

*   **`POST /chat/message`**: Procesa un mensaje de chat y genera una respuesta.
    *   **Parámetros:** `ChatMessage` (objeto con `user_id`, `message`, `platform`, `context`).

*   **`GET /analytics/dashboard`**: Obtiene datos para el dashboard.

## 💡 5. Consejos para un Uso Efectivo

*   **Palabras Clave Precisas:** Cuanto más específicas sean tus palabras clave en la búsqueda de audiencias, mejores serán los resultados.
*   **Monitoreo Constante:** Revisa el dashboard regularmente para entender el rendimiento de tus campañas y ajustar tu estrategia.
*   **Iteración y Mejora:** La IA aprende con el tiempo. Utiliza los resultados del lead scoring y la generación de contenido para refinar tus enfoques.
*   **Privacidad y Ética:** Siempre respeta la privacidad de los usuarios y las políticas de las plataformas al utilizar los scrapers y al interactuar con las comunidades.

¡Esperamos que esta guía te sea de gran utilidad para aprovechar al máximo el Social Media AI Manager v2.0! Si tienes alguna pregunta o necesitas ayuda adicional, no dudes en consultar la documentación o contactar al soporte.

