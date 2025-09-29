try:
    palabra = input("Escribe una palabra con al menos 5 letras: ")
    if len(palabra) < 5:
        raise ValueError("La palabra es demasiado corta.")
    print(f"Muy bien, escribiste: {palabra}")
except ValueError as e:
    print(f"Error: {e}")
