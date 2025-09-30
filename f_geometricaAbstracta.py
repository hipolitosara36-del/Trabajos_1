import math
from abc import ABC, abstractmethod

class FiguraGeometrica(ABC):
    def __init__(self, nombre: str):
        self.nombre = nombre

    @abstractmethod

    def calcular_area(self):
        pass

class Dibujable:
    @abstractmethod
    def dibujar(self):
        pass

class Circulo(FiguraGeometrica, Dibujable):
    def __init__(self, nombre: str, radio: float):
        super().__init__(nombre)
        self.radio = radio

    def calcular_area(self):
        return math.pi * self.radio ** 2

    def dibujar(self):
        print(f"Dibujando un círculo llamado {self.nombre} con radio {self.radio}")

class Rectangulo(FiguraGeometrica, Dibujable):
    def __init__(self, nombre: str, base: float, altura: float):
        super().__init__(nombre)
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def dibujar(self):
        print(f"Dibujando un rectángulo llamado {self.nombre} con base {self.base} y altura {self.altura}")

class Triangulo(FiguraGeometrica, Dibujable):
    def __init__(self, nombre: str, base: float, altura: float):
        super().__init__(nombre)
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return (self.base * self.altura) / 2

    def dibujar(self):
        print(f"Dibujando un triángulo llamado {self.nombre} con base {self.base} y altura {self.altura}")

def main():
    nombre_circulo = input("Ingrese el nombre del círculo: ")
    radio_circulo = float(input("Ingrese el radio del círculo: "))
    circulo = Circulo(nombre_circulo, radio_circulo)
    nombre_rectangulo = input("Ingrese el nombre del rectángulo: ")
    base_rectangulo = float(input("Ingrese la base del rectángulo: "))
    altura_rectangulo = float(input("Ingrese la altura del rectángulo: "))
    rectangulo = Rectangulo(nombre_rectangulo, base_rectangulo, altura_rectangulo)
    nombre_triangulo = input("Ingrese el nombre del triángulo: ")
    base_triangulo = float(input("Ingrese la base del triángulo: "))
    altura_triangulo = float(input("Ingrese la altura del triángulo: "))
    triangulo = Triangulo(nombre_triangulo, base_triangulo, altura_triangulo)
    figuras = [circulo, rectangulo, triangulo]
    for figura in figuras:
        print(f"Nombre: {figura.nombre}")
        print(f"Área: {figura.calcular_area():.2f}")
        figura.dibujar()

if __name__ == "__main__":
    main()
    
    