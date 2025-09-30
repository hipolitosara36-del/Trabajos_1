def dividir(a, b):
    return a / b

def main():
    try:
        print("Intentando dividir 10 entre 0...")
        resultado = dividir(10, 0)
    except ZeroDivisionError:
        print("Error: no puedes dividir entre cero.")
    else:
        print("El resultado es:", resultado)
    finally:
        print("Este bloque se ejecuta siempre, con o sin error.")

if __name__ == "__main__":
    main()
