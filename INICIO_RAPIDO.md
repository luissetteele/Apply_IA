# 🚀 INICIO RÁPIDO

## 1️⃣ Obtener Google API Key

1. Ve a: https://ai.google.dev/
2. Haz clic en "Get API Key"
3. Crea una cuenta o inicia sesión
4. Copia tu API Key

## 2️⃣ Configurar el archivo `.env`

El archivo `.env` ya existe en tu directorio. Solo necesitas reemplazar la API Key:

```bash
GOOGLE_API_KEY=TU_API_KEY_AQUÍ
```

Reemplaza `TU_API_KEY_AQUÍ` con tu API Key de Google.

## 3️⃣ Instalar Dependencias

Las dependencias ya están en `requirements.txt`. Si necesitas instalarlas:

```bash
pip install -r requirements.txt
```

O si usas el venv:

```bash
.\.venv\Scripts\pip install -r requirements.txt
```

## 4️⃣ Ejecutar la Aplicación

```bash
python main.py
```

O con el venv:

```bash
.\.venv\Scripts\python main.py
```

## 📋 Opciones del Menú

1. **Checklist técnico** → Genera un checklist estructurado sobre un tema IT
2. **Transformación ITIL** → Convierte texto en formato ITIL profesional
3. **Respuesta guiada** → Plantea preguntas de diagnóstico paso a paso
0. **Salir** → Cierra la aplicación

## 📊 Logs

Cada interacción se registra en `logs.jsonl` con:
- Timestamp
- Opción seleccionada
- Hash del prompt
- Longitud de la respuesta
- Parámetros utilizados

## 🛡️ Seguridad

- ✅ `.env` está en `.gitignore` (nunca se sube)
- ✅ Solo `.env.example` es público
- ✅ La API Key se protege automáticamente

## ⚙️ Configuración Técnica

| Parámetro | Valor |
|-----------|-------|
| **Modelo** | gemini-flash-latest |
| **Rate Limit** | 1 llamada cada 2 seg |
| **Max Tokens** | 800-1200 |
| **Temperatura** | 0.3 (bajo = más determinista) |
| **Timeout** | Manejo automático |

## 🐛 Si algo no funciona

1. **Error: "No se encontró GOOGLE_API_KEY"**
   - Verifica que `.env` existe en el directorio
   - Comprueba que tiene `GOOGLE_API_KEY=TU_API_KEY_AQUÍ`

2. **Error: ModuleNotFoundError: No module named 'google'**
   - Ejecuta: `pip install google-generativeai`

3. **Error: No responses from API**
   - Verifica tu conexión a internet
   - Comprueba que la API Key es correcta

## 📧 Contacto

Si necesitas ayuda, revisa:
- `README.md` para documentación completa
- `CAMBIOS_REALIZADOS.md` para ver qué se modificó
- [Google AI Documentation](https://ai.google.dev/docs)

---

**¡Listo para empezar! 🎉**
