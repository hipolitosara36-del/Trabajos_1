import os

nombre_directorio = "prueba_os"
nombre_archivo = "temporal.dat"
ruta_completa = os.path.join(nombre_directorio, nombre_archivo) # Construye la ruta de forma segura

print(f"Directorio de Trabajo Actual (CWD): {os.getcwd()}")

# Creación de Directorio
if not os.path.exists(nombre_directorio):
    os.mkdir(nombre_directorio)
    print(f"Directorio '{nombre_directorio}' creado.")

# Creación de Archivo dentro del directorio
with open(ruta_completa, "w") as f:
    f.write("Datos de prueba.")
    print(f"Archivo '{nombre_archivo}' creado en '{nombre_directorio}'.")

# Renombrar Archivo
nuevo_nombre = "renombrado.dat"
nueva_ruta = os.path.join(nombre_directorio, nuevo_nombre)
os.rename(ruta_completa, nueva_ruta)
print(f"Archivo renombrado a '{nuevo_nombre}'.")

# Eliminación de Archivo
os.remove(nueva_ruta)
print(f"Archivo '{nuevo_nombre}' eliminado.")

# Eliminación de Directorio (solo si está vacío)
os.rmdir(nombre_directorio)
print(f"Directorio '{nombre_directorio}' eliminado (estaba vacío).")