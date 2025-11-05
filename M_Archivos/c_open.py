# 1. Escritura (Crea/Sobrescribe)
with open("mi_archivo.txt", "w") as f:
    f.write("Esta es la primera línea.\n")
    f.write("Esta es la segunda línea, agregada en modo 'w'.\n")

# 2. Lectura
try:
    with open("mi_archivo.txt", "r") as f:
        contenido = f.read()
        print(f"--- Contenido del Archivo ---\n{contenido}")
except FileNotFoundError:
    print("Error: El archivo no fue encontrado.")

# 3. Anexar (Agrega al final)
with open("mi_archivo.txt", "a") as f:
    f.write("Esta es la tercera línea, agregada en modo 'a'.\n")

# 4. Lectura para verificar
with open("mi_archivo.txt", "r") as f:
    print(f"\n--- Contenido Actualizado ---\n{f.read()}")

# Resultado en mi_archivo.txt:
# Esta es la primera línea.
# Esta es la segunda línea, agregada en modo 'w'.
# Esta es la tercera línea, agregada en modo 'a'.