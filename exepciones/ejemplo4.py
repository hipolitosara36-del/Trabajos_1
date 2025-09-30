try:
    archivo=open("hola.txt","r")
    data=archivo.read()
    print(data)
except IOError:
    print("Error al leer el archivo")
finally:
    archivo.close()