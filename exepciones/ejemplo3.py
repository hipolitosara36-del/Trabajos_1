try:
    archivo=open("C:/Users/hipol/OneDrive/Desktop/PRARADIGMAS DE PROGRAMACION/exepciones/hola.txt")
    data=archivo.read()
    print(data)
except IOError:
    print("Error al leer el archivo")
finally:
    archivo.close()
    