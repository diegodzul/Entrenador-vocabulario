import random

vocabulario = {
    "give up": "rendirse",
    "figure out": "resolver o entender algo",
    "carry on": "continuar",
    "run out of": "quedarse sin algo",
    "look forward to": "esperar con ansias"
}

print("=== ENTRENADOR DE PHRASAL VERBS ===")
palabras = list(vocabulario.keys())
random.shuffle(palabras)

aciertos = 0

for palabra in palabras:
    respuesta = input(f"\n¿Qué significa '{palabra}'? ").strip().lower()
    significado_real = vocabulario[palabra].lower()
    
    if respuesta in significado_real or significado_real in respuesta:
        print("¡Correcto!")
        aciertos += 1
    else:
        print(f"Incorrecto. Significa: {vocabulario[palabra]}")

print(f"\nTerminaste. Tu puntaje fue: {aciertos}/{len(palabras)}")
