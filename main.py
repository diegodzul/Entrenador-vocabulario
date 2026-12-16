import random

vocabulario = {
    "give up": "rendirse",
    "figure out": "resolver o entender algo",
    "carry on": "continuar",
    "run out of": "quedarse sin algo",
    "look forward to": "esperar con ansias",
    "go out": "salir", 
    "brush up on": "recordar a hacer algo que no habias hecho o habias olvidado",
} # en toda esta seccion de vocabulario sirve con una analogia de ¨valor¨ y ¨clave¨ es decir para cada clave(phrasal verb) que se le de se ortorgara un valor ¨respuesta¨

print("=== ENTRENADOR DE PHRASAL VERBS ===")
palabras = list(vocabulario.keys()) #vocabulario.keys() extrae únicamente las "claves" (las palabras en inglés) y list(...) las convierte en una lista normal

random.shuffle(palabras) #esto como una baraja en la cual se eligen aleatoriamente los phrasal verbs bajo la variable palabras

aciertos = 0 #inicializador en 0 

for palabra in palabras:
    respuesta = input(f"\n¿Qué significa '{palabra}'? ").strip().lower()
    significado_real = vocabulario[palabra].lower()
    
    if respuesta in significado_real or significado_real in respuesta:
        print("¡Correcto!")
        aciertos += 1 #forma corta de escribir aciertos = aciertos + 1 (sumar 1 a la variable).
    else:
        print(f"Incorrecto. Significa: {vocabulario[palabra]}")

print(f"\nTerminaste. Tu puntaje fue: {aciertos}/{len(palabras)}")
