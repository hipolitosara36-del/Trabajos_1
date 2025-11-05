import tkinter as tk

ventana = tk.Tk()
ventana.title("Mi Aplicación")
etiqueta = tk.Label(ventana, text="¡Hola!")
etiqueta.pack()
ventana.mainloop()