from pathlib import Path

# Crear una ruta
ruta = Path('carpeta/archivo.txt')

# Verificar si existe
ruta.exists()

# Leer contenido
contenido = ruta.read_text()

# Crear directorio
Path('nueva_carpeta').mkdir(exist_ok=True)