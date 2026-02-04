# 🚀 Asistente IA para Administración de Sistemas

Una herramienta inteligente basada en Google Gemini para automatizar y optimizar tareas de administración de sistemas IT.

## Visión General

Este proyecto implementa una solución completa en Python que aprovecha la inteligencia artificial para:

✨ Crear checklists de seguridad y configuración técnica
✨ Generar documentación profesional en estándar ITIL
✨ Resolver problemas de sistemas mediante preguntas guiadas

La aplicación demuestra **mejores prácticas profesionales** en:
- 🔒 Gestión segura de credenciales
- 📦 Arquitectura modular y escalable
- 📊 Trazabilidad completa de operaciones
- ⚡ Optimización de costos (API gratuita)

## Requisitos Previos

- Python 3.8 o superior
- Acceso a la API de Google Gemini
- Gestor de paquetes pip
- Variables de entorno configuradas (GOOGLE_API_KEY)

## Stack Tecnológico

| Componente | Detalles |
|-----------|----------|
| **Backend** | Python 3 |
| **Modelo IA** | Google Gemini (gemini-flash-latest) |
| **API Framework** | google-generativeai |
| **Configuración** | python-dotenv |

## Arquitectura del Proyecto

```
miniapp-ia-asir/
├── main.py                  # Punto de entrada y menú interactivo
├── ai_client.py            # Cliente de Google Gemini (abstracción)
├── requirements.txt        # Dependencias del proyecto
├── .env.example           # Plantilla de variables de entorno
├── .env                   # Configuración real (NO commitar)
├── logs.jsonl             # Registro de auditoría
└── README.md              # Documentación
```

### Responsabilidades por módulo

- **main.py**: Interfaz de usuario, flujo de la aplicación y logging
- **ai_client.py**: Comunicación con API, manejo de errores y caché
- **.env**: Almacenamiento seguro de credenciales

## Guía de Inicio Rápido

### Paso 1: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 2: Configurar credenciales

1. Accede a [Google AI Studio](https://ai.google.dev/)
2. Genera una API Key
3. Crea un archivo `.env` basado en `.env.example`
4. Añade tu clave: `GOOGLE_API_KEY=tu_clave_aqui`

### Paso 3: Ejecutar la aplicación

```bash
python main.py
```

La aplicación mostrará un menú interactivo con 3 opciones de funcionamiento más la opción de salida.

## Flujo de Desarrollo

### Separación de Responsabilidades

La arquitectura del proyecto sigue el patrón **MVC simplificado**:

1. **Modelo** (`ai_client.py`): Gestiona la comunicación con Gemini, caché, rate limiting
2. **Controlador** (`main.py`): Orquesta el flujo de datos y la lógica de negocio
3. **Vista** (CLI): Interfaz de usuario en línea de comandos

### Ingeniería de Prompts

Cada funcionalidad utiliza prompts especializados:

| Función | Tipo de Prompt |
|---------|---|
| Checklist técnico | Estructura Markdown con criterios de seguridad |
| Informe ITIL | Transformación a formato empresarial |
| Guía de problemas | Preguntas de diagnóstico iterativas |

### Control de Errores y Limites

- **Rate limiting**: Espera de 2 segundos entre llamadas
- **Manejo de excepciones**: Try-catch robusto para timeouts
- **Validación de API Key**: Verificación al inicio
- **Logs JSONL**: Auditoría completa de operaciones

## Referencia de Módulos

### `main.py` - Programa Principal

- Menú interactivo con loop principal
- Captura de entrada del usuario
- Aplicación de prompts específicos
- Escritura de logs en formato JSONL
- Manejo de excepciones a nivel de aplicación

```python
# Estructura básica
while True:
    # Mostrar menú
    # Obtener opción del usuario
    # Ejecutar función correspondiente
    # Registrar en logs
```

### `ai_client.py` - Cliente de IA

Módulo responsable de:
- Inicialización de cliente Gemini
- Configuración del modelo (max_output_tokens, temperature)
- Envío de prompts y obtención de respuestas
- Gestión de limites de rate
- Caché de resultados para optimizar costos

Ejemplo de uso:
```python
from ai_client import AIClient

client = AIClient()
respuesta = client.generate(prompt)
```

### `.env` - Archivo de Configuración

Variables necesarias:
```
GOOGLE_API_KEY=sk-proj-xxxxxxxxxxxxxxx
```

⚠️ **Nunca** commitar este archivo en git.

## Ejemplo de Ejecución

```
$ python main.py

✅ Asistente IA iniciado correctamente

╔════════════════════════════════════════╗
║   ASISTENTE TÉCNICO - GOOGLE GEMINI   ║
╚════════════════════════════════════════╝

Opciones disponibles:
  [1] 📋 Generar checklist de seguridad
  [2] 📄 Convertir a informe ITIL
  [3] 🤔 Diagnóstico guiado
  [0] 🚪 Salir

Selecciona una opción: 1

Tema: Hardening de servidores Apache

⏳ Generando respuesta...

✅ Checklist generado y guardado en checklist_resultado.md
```

Las respuestas se guardan automáticamente para consulta posterior.

## Buenas Prácticas Implementadas

✅ **Seguridad**
- Credenciales en variables de entorno (nunca en código)
- Archivo `.env` en `.gitignore`
- Validación de entrada del usuario

✅ **Rendimiento**
- Rate limiting para evitar bloqueos de API
- Caché de resultados
- Tokens limitados en respuestas

✅ **Mantenibilidad**
- Módulos desacoplados (main y ai_client separados)
- Código comentado y documentado
- Estructura de directorios clara

✅ **Auditoria**
- Logs en formato JSONL (JSON Lines)
- Registro completo de cada operación
- Trazabilidad total

✅ **Escalabilidad**
- Arquitectura preparada para futuros modelos
- Fácil integración con otros proveedores IA
- Extensible sin cambios en el núcleo

## 📦 Archivos del proyecto

```
├── main.py              # Menú y orquestación
├── ai_client.py         # Integración Groq (caché, rate limit, logs)
├── requirements.txt     # Dependencias (requests, python-dotenv)
├── .env.example         # Plantilla de configuración
├── README.md            # Este archivo
└── logs.jsonl           # Registro de interacciones (generado)
```

## Solución de Problemas

### Problema: API Key no encontrada

**Solución:**
1. Verifica que el archivo `.env` exista en la raíz del proyecto
2. Revisa que contiene exactamente: `GOOGLE_API_KEY=tu_clave`
3. Sin espacios adicionales ni comillas

### Problema: Error 401 (Unauthorized)

**Posible causa:** API Key inválida o expirada
**Solución:** Regenera la clave en [Google AI Studio](https://ai.google.dev/)

### Problema: Timeout de conexión

**Causa probable:** Conexión lenta o servidor saturado
**Solución:** El programa reintenta automáticamente. Si persiste, verifica tu conexión a internet

### Problema: Rate Limit (Error 429)

**Causa:** Demasiadas solicitudes en poco tiempo
**Solución:** El programa incluye pausa automática de 2 segundos entre llamadas

### Problema: Respuestas incompletas

**Solución:**
- Aumenta el parámetro `max_output_tokens` en `ai_client.py`
- Afecta a costos: usa solo si es necesario

## Notas Finales

- 📊 Los logs en `logs.jsonl` permiten auditar todas las consultas
- 🔄 El caché automático acelera consultas repetidas
- 📱 Interfaz CLI intuitiva, sin requerimientos de GUI
- 🎓 Ideal para demostración en aula y entornos académicos
- 🔌 Fácil de adaptar a otros modelos de IA (OpenAI, Anthropic, etc.)

## Autor

Proyecto desarrollado como práctica de **ASIR 2º Año**

---

**Última actualización:** Febrero 2026
**Estado:** En desarrollo
**Versión:** 1.0
