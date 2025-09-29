from abc import ABC, abstractmethod

class Paleta(ABC):
    def __init__(self, sabor: str, precio: float):
        self.sabor = sabor
        self.precio = precio
    @abstractmethod

    def mostrar_informacion(self):
        pass

class ICongelable:
    @abstractmethod

    def congelar(self):
        pass

class PaletaAgua(Paleta, ICongelable):
    def __init__(self, sabor: str, precio: float, base_agua: bool = True):
        super().__init__(sabor, precio)
        self.base_agua = base_agua

    def mostrar_informacion(self):
        print(f"Sabor: {self.sabor} (Paleta de Agua)")

    def mostrar_base_agua(self):
        if self.base_agua:
            print("Sí es a base de agua")
        else:
            print("No es a base de agua")

    def congelar(self):
        print(f"Congelando la paleta de agua de {self.sabor}...")

class PaletaCrema(Paleta, ICongelable):
    def __init__(self, sabor: str, precio: float, cremosa: bool = True):
        super().__init__(sabor, precio)
        self.cremosa = cremosa

    def mostrar_informacion(self):
        print(f"Sabor: {self.sabor} (Paleta de Crema)")

    def mostrar_base_cremosa(self):
        if self.cremosa:
            print("Sí es cremosa")
        else:
            print("No es cremosa")

    def precio_final(self):
        return self.precio * 1.2

    def congelar(self):
        print(f"Congelando la paleta de crema de {self.sabor}...")

def main():
    sabor_agua = input("Ingrese el sabor de la paleta de agua: ")
    precio_agua = float(input("Ingrese el precio de la paleta de agua: "))
    agua = PaletaAgua(sabor_agua, precio_agua)
    sabor_crema = input("Ingrese el sabor de la paleta de crema: ")
    precio_crema = float(input("Ingrese el precio de la paleta de crema: "))
    crema = PaletaCrema(sabor_crema, precio_crema)
    agua.mostrar_informacion()
    agua.mostrar_base_agua()
    agua.congelar()
    print(f"El precio es de \({agua.precio}")
    print("----------")

    crema.mostrar_informacion()
    crema.mostrar_base_cremosa()
    crema.congelar()
    print(f"El precio final es de \){crema.precio_final()}")

if __name__ == "__main__":
    main()