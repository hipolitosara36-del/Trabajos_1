import shutil

# Copiar un archivo
shutil.copy('origen.txt', 'destino.txt')

# Mover un archivo
shutil.move('archivo.txt', 'nueva_ubicacion/')

# Eliminar un directorio completo
shutil.rmtree('carpeta_a_eliminar')

# Copiar directorio completo
shutil.copytree('carpeta_origen', 'carpeta_destino')