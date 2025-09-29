from abc import ABC, abstractmethod

class Personaje(ABC):
    def __init__(self, nombre: str, nivel: int):
        self.nombre = nombre
        self.nivel = nivel
    @abstractmethod

    def atacar(self):
        pass

    def usarHabilidadEspecial(self):
        pass

class Habilidad(ABC):
    def __init__(self, nombre: str, daño: int):
        self.nombre = nombre
        self.daño = daño
    @abstractmethod

    def usar(self, objetivo):
        pass

class HabilidadMagica(ABC):
    @abstractmethod

    def lanzar_hechizo(self, objetivo):
        pass

class HabilidadFisica(ABC):
    @abstractmethod

    def realizar_ataque_fisico(self, objetivo):
        pass

class Jugador(Personaje):
    def __init__(self, nombre: str, nivel: int, clase: str):
        super().__init__(nombre, nivel)
        self.clase = clase
        self.habilidad_magica = None
        self.habilidad_fisica = None

    def atacar(self):
        print(f"{self.nombre} de nivel {self.nivel} está atacando...")

    def usarHabilidadEspecial(self):
        if self.habilidad_magica:
            self.habilidad_magica.lanzar_hechizo(self)
        if self.habilidad_fisica:
            self.habilidad_fisica.realizar_ataque_fisico(self)

class Enemigo(Personaje):
    def __init__(self, nombre: str, nivel: int, tipo: str):
        super().__init__(nombre, nivel)
        self.tipo = tipo

    def atacar(self):
        print(f"{self.nombre} de nivel {self.nivel} está atacando...")
        
    def gritar(self):
        print(f"{self.nombre} está gritando con su grito de {self.tipo}...")

class BolaDeFuego(Habilidad, HabilidadMagica):
    def __init__(self, daño: int):
        super().__init__("Bola de Fuego", daño)

    def usar(self, objetivo):
        print(f"Lanzando una bola de fuego a {objetivo.nombre}, causando {self.daño} de daño")

    def lanzar_hechizo(self, objetivo):
        print(f"El hechizo de bola de fuego impacta a {objetivo.nombre}")

class GolpeFuerte(Habilidad, HabilidadFisica):
    def __init__(self, daño: int):
        super().__init__("Golpe Fuerte", daño)

    def usar(self, objetivo):
        print(f"{self.nombre} usa Golpe Fuerte contra {objetivo.nombre}, causando {self.daño} de daño")

    def realizar_ataque_fisico(self, objetivo):
        print(f"{self.nombre} realiza un ataque físico con Golpe Fuerte a {objetivo.nombre}")

def main():
    nombre_jugador = input("Ingrese el nombre del jugador: ")
    nivel_jugador = int(input("Ingrese el nivel del jugador: "))
    clase_jugador = input("Ingrese la clase del jugador: ")
    jugador_1 = Jugador(nombre_jugador, nivel_jugador, clase_jugador)
    nombre_enemigo = input("Ingrese el nombre del enemigo: ")
    nivel_enemigo = int(input("Ingrese el nivel del enemigo: "))
    tipo_enemigo = input("Ingrese el tipo de grito del enemigo: ")
    enemigo_1 = Enemigo(nombre_enemigo, nivel_enemigo, tipo_enemigo)
    # Crear habilidades
    bola_de_fuego = BolaDeFuego(50)
    golpe_fuerte = GolpeFuerte(30)
    # Asignar habilidades al jugador
    jugador_1.habilidad_magica = bola_de_fuego
    jugador_1.habilidad_fisica = golpe_fuerte
    jugador_1.atacar()
    jugador_1.usarHabilidadEspecial()
    enemigo_1.atacar()
    enemigo_1.gritar()

if __name__ == "__main__":
    main()