try:
    arch=open("hola.txt","r")
    print(arch.read())
except IOError:
    print("Error de entrada/salida")
except FileNotFoundError:
    print("El archivo no existe")
finally:
    arch.close()