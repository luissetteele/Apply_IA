from ai_client import call_llm, log_interaction
import json
from datetime import datetime
import sys


def mostrar_menu():
    """Menú principal de la aplicación"""
    print("\n" + "="*60)
    print("🔧 ASISTENTE IT GENERATIVO - GOOGLE GEMINI API")
    print("="*60)
    print("1. 📋 Checklist técnico")
    print("2. 📄 Transformación a plantilla ITIL")
    print("3. 🤔 Respuesta guiada (con preguntas de aclaración)")
    print("0. 🚪 Salir")
    print("="*60)


def opcion_1_checklist():
    """Opción 1: Genera un checklist técnico estructurado"""
    print("\n📋 CHECKLIST TÉCNICO")
    tema = input("Introduce el tema técnico (ej: 'hardening SSH en Debian'): ").strip()
    
    if not tema:
        print("❌ El tema no puede estar vacío")
        return
    
    prompt = f"""Eres un experto en IT/ASIR. Genera un checklist técnico en formato Markdown sobre:

TEMA: {tema}

Incluye EXACTAMENTE 8-10 items con esta estructura por cada uno:
- **[Número]. [Nombre del item]**: descripción concisa
  - 📌 **Justificación**: por qué es crítico (1-2 líneas)
  - ⚠️ **Riesgos si no se aplica**: consecuencias técnicas (1-2 líneas)

Sé específico, práctico y orientado a ASIR."""

    try:
        print("\n⏳ Generando checklist...")
        respuesta = call_llm(prompt, max_tokens=1200, temperature=0.3)
        
        # Mostrar respuesta
        print("\n" + respuesta)
        
        # Guardar en archivo de log
        log_interaction("Checklist Técnico", f"Tema: {tema}", respuesta)
        
        # Guardar en archivo adicional
        with open("checklist_resultado.md", "w", encoding="utf-8") as f:
            f.write(f"# Checklist: {tema}\n\n")
            f.write(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(respuesta)
        print("\n✅ Checklist guardado en checklist_resultado.md")
        
    except Exception as e:
        print(f"❌ Error: {e}")


def opcion_2_itil():
    """Opción 2: Transforma texto en plantilla ITIL"""
    print("\n📄 TRANSFORMACIÓN A PLANTILLA ITIL")
    print("Introduce el texto en bruto (incidencia, procedimiento, etc.).")
    print("Presiona Enter dos veces para finalizar:")
    
    lineas = []
    linea_vacia_anterior = False
    
    while True:
        linea = input()
        if linea == "":
            if linea_vacia_anterior:
                break
            linea_vacia_anterior = True
        else:
            linea_vacia_anterior = False
        lineas.append(linea)
    
    texto = "\n".join(lineas).strip()
    
    if not texto:
        print("❌ El texto no puede estar vacío")
        return
    
    prompt = f"""Eres experto en ITIL. Transforma el siguiente texto en una plantilla ITIL estructurada.

TEXTO ORIGINAL:
{texto}

RESPONDE EN MARKDOWN con exactamente estas secciones:

## 📌 Resumen
(1-2 líneas: qué pasó)

## 📊 Impacto
- Usuarios afectados:
- Servicios impactados:
- Severidad (Crítica/Alta/Media/Baja):

## ⏰ Urgencia
(Estimación de urgencia/prioridad)

## ✅ Acciones realizadas
1. (Lista de acciones concretas)
2. ...

## 📋 Evidencias
- (Evidencias/logs encontrados)
- (Síntomas observados)

## 🔜 Próximos pasos
1. (Paso 1)
2. (Paso 2)
..."""

    try:
        print("\n⏳ Transformando a ITIL...")
        respuesta = call_llm(prompt, max_tokens=1000, temperature=0.3)
        
        print("\n" + respuesta)
        log_interaction("Transformación ITIL", f"Texto: {texto[:100]}...", respuesta)
        
        with open("itil_resultado.md", "w", encoding="utf-8") as f:
            f.write(f"# Plantilla ITIL\n\n")
            f.write(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(respuesta)
        print("\n✅ Plantilla ITIL guardada en itil_resultado.md")
        
    except Exception as e:
        print(f"❌ Error: {e}")


def opcion_3_respuesta_guiada():
    """Opción 3: Respuesta guiada con preguntas de aclaración"""
    print("\n🤔 RESPUESTA GUIADA CON PREGUNTAS DE ACLARACIÓN")
    print("Describe tu problema técnico de forma breve:")
    problema = input("❓ ").strip()
    
    if not problema:
        print("❌ El problema no puede estar vacío")
        return
    
    prompt = f"""Eres un técnico IT experimentado. El usuario reporta:

PROBLEMA: {problema}

TAREA:
1. Haz EXACTAMENTE 4 preguntas de aclaración concisas (numeradas 1-4) para diagnosticar mejor
2. Propón UNA HIPÓTESIS INICIAL basada en la información disponible
3. Presenta un PLAN DE DIAGNÓSTICO en 5-7 pasos numerados y prácticos

FORMATO:

### 🤷 Preguntas de aclaración:
1. ¿...?
2. ¿...?
3. ¿...?
4. ¿...?

### 💡 Hipótesis inicial:
...

### 🔧 Plan de diagnóstico:
1. ...
2. ...
..."""

    try:
        print("\n⏳ Generando respuesta guiada...")
        respuesta = call_llm(prompt, max_tokens=1100, temperature=0.3)
        
        print("\n" + respuesta)
        log_interaction("Respuesta Guiada", f"Problema: {problema}", respuesta)
        
        with open("respuesta_guiada_resultado.md", "w", encoding="utf-8") as f:
            f.write(f"# Respuesta Guiada\n\n")
            f.write(f"Problema: {problema}\n")
            f.write(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(respuesta)
        print("\n✅ Respuesta guardada en respuesta_guiada_resultado.md")
        
    except Exception as e:
        print(f"❌ Error: {e}")


def main():
    """Función principal"""
    print("\n✅ IA Generativa cargada correctamente desde Google Gemini")
    
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        
        if opcion == "0":
            print("\n👋 ¡Hasta luego!")
            sys.exit(0)
        elif opcion == "1":
            opcion_1_checklist()
        elif opcion == "2":
            opcion_2_itil()
        elif opcion == "3":
            opcion_3_respuesta_guiada()
        else:
            print("❌ Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()