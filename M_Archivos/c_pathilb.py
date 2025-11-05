from pathlib import Path

# Crear un objeto Path
ruta_base = Path("carpeta_pathlib")
archivo_ruta = ruta_base / "info.txt" # Concatenación intuitiva con el operador /

# Creación de Directorio (incluye padres si no existen, con exist_ok=True)
ruta_base.mkdir(parents=True, exist_ok=True)
print(f"Directorio '{ruta_base}' creado.")

# Creación/Escritura de Archivo
archivo_ruta.write_text("Hola desde pathlib.")
print(f"Archivo '{archivo_ruta.name}' creado.")

# Lectura de Archivo
contenido = archivo_ruta.read_text()
print(f"Contenido leído: {contenido}")

# Verificación
print(f"¿Existe la ruta?: {archivo_ruta.exists()}")
print(f"¿Es un directorio?: {archivo_base.is_dir()}")
print(f"Extensión del archivo: {archivo_ruta.suffix}")

# Eliminación de Archivo
archivo_ruta.unlink() # Elimina el archivo
print(f"Archivo '{archivo_ruta.name}' eliminado.")

# Eliminación de Directorio (si está vacío)
ruta_base.rmdir()
print(f"Directorio '{ruta_base}' eliminado.")