import tkinter as tk
import random
from tkinter import messagebox

# ========================
# Clase Carta
# ========================

class Carta:
    def __init__(self, simbolo):
        self.__simbolo = simbolo  # atributo privado
        self.__visible = False    # inicialmente oculta
        self.__emparejada = False

    def voltear(self):
        """Cambia el estado de la carta"""
        if not self.__emparejada:
            self.__visible = not self.__visible

    def mostrar(self):
        """Devuelve el símbolo si es visible, sino ?"""
        if self.__visible or self.__emparejada:
            return self.__simbolo
        return "❓"

    def es_igual(self, otra_carta):
        return self.__simbolo == otra_carta.__simbolo

    def emparejar(self):
        self.__emparejada = True

    def esta_emparejada(self):
        return self.__emparejada


# ========================
# Clase Jugador
# ========================
class Jugador:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__puntaje = 0

    def aumentar_puntaje(self):
        self.__puntaje += 1

    def get_puntaje(self):
        return self.__puntaje

    def get_nombre(self):
        return self.__nombre


# ========================
# Clase Tablero
# ========================
class Tablero:
    def __init__(self, filas=4, columnas=4):
        simbolos = list("ABCDEFGH") * 2  # 8 pares de cartas
        random.shuffle(simbolos)
        self.cartas = [Carta(s) for s in simbolos]
        self.filas = filas
        self.columnas = columnas

    def obtener_carta(self, fila, col):
        return self.cartas[fila * self.columnas + col]


# ========================
# Clase Juego (con GUI)
# ========================
class JuegoMemorama:
    def __init__(self, root, jugador):
        self.jugador = jugador
        self.tablero = Tablero()
        self.intentos = 0
        self.selecciones = []

        root.title("🧠 Memorama")
        root.geometry("400x400")

        self.botones = []
        for f in range(self.tablero.filas):
            fila = []
            for c in range(self.tablero.columnas):
                boton = tk.Button(root, text="❓", width=8, height=4,
                                  command=lambda f=f, c=c: self.voltear_carta(f, c))
                boton.grid(row=f, column=c, padx=5, pady=5)
                fila.append(boton)
            self.botones.append(fila)

    def voltear_carta(self, fila, col):
        carta = self.tablero.obtener_carta(fila, col)

        # No permitir voltear cartas ya emparejadas
        if carta.esta_emparejada():
            return

        # Voltear carta y actualizar botón
        carta.voltear()
        self.botones[fila][col].config(text=carta.mostrar())
        self.selecciones.append((fila, col))

        # Si ya hay dos seleccionadas, verificar
        if len(self.selecciones) == 2:
            self.root = self.botones[fila][col].master
            self.root.after(1000, self.verificar_par)  # esperar 1 seg

    def verificar_par(self):
        (f1, c1), (f2, c2) = self.selecciones
        carta1 = self.tablero.obtener_carta(f1, c1)
        carta2 = self.tablero.obtener_carta(f2, c2)

        if carta1.es_igual(carta2):
            carta1.emparejar()
            carta2.emparejar()
            self.jugador.aumentar_puntaje()
        else:
            carta1.voltear()
            carta2.voltear()

        # Actualizar botones
        for f in range(self.tablero.filas):
            for c in range(self.tablero.columnas):
                carta = self.tablero.obtener_carta(f, c)
                self.botones[f][c].config(text=carta.mostrar())

        self.selecciones = []
        self.intentos += 1

        # Verificar si el juego terminó
        if all(carta.esta_emparejada() for carta in self.tablero.cartas):
            messagebox.showinfo("🎉 ¡Ganaste!",
                                f"Jugador: {self.jugador.get_nombre()}\n"
                                f"Pares encontrados: {self.jugador.get_puntaje()}\n"
                                f"Intentos: {self.intentos}")


# ========================
# Programa Principal
# ========================
if __name__ == "__main__":
    nombre = input("Ingresa tu nombre: ")
    jugador = Jugador(nombre)

    root = tk.Tk()
    juego = JuegoMemorama(root, jugador)
    root.mainloop()





