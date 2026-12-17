import random

vocabulario = {}

# 1. Leer las palabras desde el archivo externo
with open("palabras.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        if ":" in linea:
            ingles, espanol = linea.strip().split(":", 1)
            vocabulario[ingles] = espanol

print("=== ENTRENADOR DE VOCABULARIO v2.0 ===")
palabras = list(vocabulario.keys())
random.shuffle(palabras)

aciertos = 0
errores = []

# 2. Hacer el examen
for palabra in palabras:
    respuesta = input(f"\n¿Qué significa '{palabra}'? ").strip().lower()
    significado_real = vocabulario[palabra].lower()
    
    if respuesta in significado_real or significado_real in respuesta:
        print("¡Correcto!")
        aciertos += 1
    else:
        print(f"Incorrecto. Significa: {vocabulario[palabra]}")
        errores.append(f"{palabra}:{vocabulario[palabra]}")

print(f"\nTerminaste. Tu puntaje fue: {aciertos}/{len(palabras)}")

# 3. Guardar los errores en otro archivo si fallaste alguna
if errores:
    with open("errores.txt", "w", encoding="utf-8") as archivo_errores:
        for item in errores:
            archivo_errores.write(item + "\n")
    print("Se guardaron tus palabras falladas en 'errores.txt' para repasar.")
    