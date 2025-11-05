import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

def abrir_archivo():
    """Abre el diálogo de selección de archivo y muestra el contenido."""
    # Abre el diálogo para seleccionar un archivo
    filepath = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Archivos de Texto", "*.txt"), ("Todos los archivos", "*.*")]
    )

    if filepath:
        try:
            ruta = Path(filepath)
            
            # Usando pathlib para leer el contenido de forma segura y sencilla
            contenido = ruta.read_text(encoding="utf-8")
            
            # Actualiza el Text Widget con el contenido del archivo
            texto_contenido.delete("1.0", tk.END) # Limpia el contenido anterior
            texto_contenido.insert(tk.END, contenido)
            
            # Muestra la ruta en la etiqueta
            lbl_ruta.config(text=f"Archivo abierto: {filepath}")

        except Exception as e:
            messagebox.showerror("Error de Lectura", f"No se pudo leer el archivo:\n{e}")
    else:
        lbl_ruta.config(text="Ningún archivo seleccionado.")


# Configuración de la ventana principal
root = tk.Tk()
root.title("Gestor de Archivos Simple (Tkinter)")
root.geometry("600x400")

# Botón para abrir archivo
btn_abrir = tk.Button(root, text="Abrir Archivo de Texto", command=abrir_archivo)
btn_abrir.pack(pady=10)

# Etiqueta para mostrar la ruta del archivo
lbl_ruta = tk.Label(root, text="Ruta del archivo: Ninguno", wraplength=550)
lbl_ruta.pack()

# Área de texto para mostrar el contenido
texto_contenido = tk.Text(root, wrap=tk.WORD, height=15, width=70)
texto_contenido.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Bucle principal de la interfaz gráfica
root.mainloop()

# Para ejecutar este ejemplo, simplemente guarda el código en un archivo .py y ejecútalo.
# Asegúrate de tener instalado tkinter (generalmente viene con Python).