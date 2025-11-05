# Leer un archivo
with open('archivo.txt', 'r') as file:
    contenido = file.read()

# Escribir en un archivo
with open('archivo.txt', 'w') as file:
    file.write('Hola mundo')