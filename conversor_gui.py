import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import pillow_avif  # Habilita soporte AVIF
import os

def convertir():
    archivo = archivo_entrada.get()
    carpeta_destino = carpeta_salida.get()
    formato_salida = formato_var.get().lower()

    if not archivo or not os.path.isfile(archivo):
        messagebox.showerror("Error", "Selecciona un archivo válido.")
        return

    if not carpeta_destino or not os.path.isdir(carpeta_destino):
        messagebox.showerror("Error", "Selecciona una carpeta de destino válida.")
        return

    if formato_salida not in ['jpg', 'jpeg', 'avif']:
        messagebox.showerror("Error", "Selecciona un formato válido (JPG o AVIF).")
        return

    try:
        with Image.open(archivo) as img:
            nombre_base = os.path.splitext(os.path.basename(archivo))[0]
            nueva_extension = 'jpg' if formato_salida == 'jpeg' else formato_salida
            ruta_salida = os.path.join(carpeta_destino, f"{nombre_base}.{nueva_extension}")
            formato_guardado = 'JPEG' if formato_salida in ['jpg', 'jpeg'] else 'AVIF'
            img.convert("RGB").save(ruta_salida, format=formato_guardado)
            messagebox.showinfo("Éxito", f"Imagen convertida y guardada en:\n{ruta_salida}")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo convertir la imagen:\n{e}")

def seleccionar_archivo():
    ruta = filedialog.askopenfilename(
        filetypes=[("Imágenes", "*.avif *.jpg *.jpeg"), ("Todos los archivos", "*.*")]
    )
    if ruta:
        archivo_entrada.set(ruta)

def seleccionar_carpeta():
    ruta = filedialog.askdirectory()
    if ruta:
        carpeta_salida.set(ruta)

# === Interfaz gráfica ===
ventana = tk.Tk()
ventana.title("Convertidor AVIF <-> JPG")
ventana.geometry("500x250")
ventana.resizable(False, False)

archivo_entrada = tk.StringVar()
carpeta_salida = tk.StringVar()
formato_var = tk.StringVar(value="jpg")

# Entrada de archivo
tk.Label(ventana, text="Archivo de imagen:").pack(pady=5)
tk.Entry(ventana, textvariable=archivo_entrada, width=60).pack()
tk.Button(ventana, text="Seleccionar archivo", command=seleccionar_archivo).pack(pady=5)

# Carpeta de salida
tk.Label(ventana, text="Carpeta de destino:").pack(pady=5)
tk.Entry(ventana, textvariable=carpeta_salida, width=60).pack()
tk.Button(ventana, text="Seleccionar carpeta", command=seleccionar_carpeta).pack(pady=5)

# Formato de salida
tk.Label(ventana, text="Formato de salida:").pack(pady=5)
tk.OptionMenu(ventana, formato_var, "jpg", "avif").pack()

# Botón de conversión
tk.Button(
    ventana, text="Convertir", command=convertir,
    bg="#4CAF50", fg="white", padx=10, pady=5
).pack(pady=15)

ventana.mainloop()
