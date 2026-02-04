import os
import time
import json
import hashlib
from dotenv import load_dotenv
from datetime import datetime
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise RuntimeError("❌ No se encontró GOOGLE_API_KEY en el entorno. Configura .env")

genai.configure(api_key=API_KEY)

# Cache simple: {hash_prompt: respuesta}
CACHE = {}
LAST_CALL = 0

# Configurar modelo
MODEL = "gemini-flash-latest"


def _get_cache_key(prompt):
    """Genera clave hash del prompt para caché"""
    return hashlib.md5(prompt.encode()).hexdigest()


def call_llm(prompt, max_tokens=800, temperature=0.3, use_cache=True):
    """
    Llamada a Google Gemini con:
    - Rate limiting (1 llamada cada 2 seg para evitar límites)
    - Caché básica
    - Manejo de errores
    - Control de tokens
    """
    global LAST_CALL

    # Verificar caché
    cache_key = _get_cache_key(prompt)
    if use_cache and cache_key in CACHE:
        print("📦 Usando respuesta en caché\n")
        return CACHE[cache_key]

    # Rate limit: 1 llamada cada 2 segundos
    now = time.time()
    if now - LAST_CALL < 2:
        espera = 2 - (now - LAST_CALL)
        print(f"⏱️  Rate limit: esperando {espera:.1f}s...")
        time.sleep(espera)
    LAST_CALL = time.time()

    try:
        model = genai.GenerativeModel(
            model_name=MODEL,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=max_tokens,
                temperature=temperature,
            )
        )
        
        response = model.generate_content(prompt)
        texto_respuesta = response.text
        
        # Guardar en caché
        CACHE[cache_key] = texto_respuesta
        
        return texto_respuesta

    except Exception as e:
        raise RuntimeError(f"❌ Error al conectar con Google Gemini: {e}")


def log_interaction(opcion, prompt, respuesta, proveedor="Google", modelo="gemini-flash-latest"):
    """Registra cada interacción en logs.jsonl"""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "opcion": opcion,
        "proveedor": proveedor,
        "modelo": modelo,
        "prompt_hash": hashlib.md5(prompt.encode()).hexdigest(),
        "prompt_length": len(prompt),
        "response_length": len(respuesta),
        "temperature": 0.3,
        "max_tokens": 800
    }
    
    try:
        with open("logs.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except Exception as e:
        print(f"⚠️  Advertencia al guardar log: {e}")
