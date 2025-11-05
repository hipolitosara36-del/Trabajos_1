import shutil
import os # Se sigue usando para verificar la estructura inicial

# Crear una estructura para el ejemplo
if os.path.exists("origen_shutil"): shutil.rmtree("origen_shutil") # Limpieza previa
os.makedirs("origen_shutil/sub_dir")
with open("origen_shutil/archivo1.txt", "w") as f: f.write("Contenido 1")
with open("origen_shutil/sub_dir/archivo2.txt", "w") as f: f.write("Contenido 2")

directorio_destino = "destino_shutil"
print(f"Estructura de origen creada: origen_shutil/")

# Copiar Archivo (shutil.copy)
shutil.copy("origen_shutil/archivo1.txt", "copia_archivo1.txt")
print("Archivo 'archivo1.txt' copiado a 'copia_archivo1.txt'.")

# Copiar Directorio Completo (shutil.copytree)
shutil.copytree("origen_shutil", directorio_destino)
print(f"Directorio completo 'origen_shutil' copiado a '{directorio_destino}'.")

# Mover/Renombrar Directorio (shutil.move)
shutil.move(directorio_destino, "nuevo_nombre_destino")
print(f"Directorio movido/renombrado a 'nuevo_nombre_destino'.")

# Eliminar Directorio (shutil.rmtree) - Peligroso, elimina recursivamente
shutil.rmtree("origen_shutil")
shutil.rmtree("nuevo_nombre_destino")
os.remove("copia_archivo1.txt")
print("\nLimpieza: Estructuras 'origen_shutil', 'nuevo_nombre_destino' y 'copia_archivo1.txt' eliminadas.")