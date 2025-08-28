# Convertidor AVIF <-> JPG 🖼️

Aplicación de escritorio en **Python** con interfaz gráfica (Tkinter) que permite convertir imágenes entre los formatos **AVIF** y **JPG/JPEG**.  
Incluye selección de archivo, carpeta de destino y elección de formato de salida de forma sencilla.

---

## 📋 Tabla de Contenidos
- [Convertidor AVIF \<-\> JPG 🖼️](#convertidor-avif---jpg-️)
  - [📋 Tabla de Contenidos](#-tabla-de-contenidos)
  - [📦 Requisitos](#-requisitos)
  - [⚙️ Instalación](#️-instalación)
  - [▶️ Uso](#️-uso)
  - [⚡ Conversión a .exe (opcional)](#-conversión-a-exe-opcional)
  - [📁 Estructura de archivos](#-estructura-de-archivos)
  - [📸 Capturas](#-capturas)
  - [📜 Licencia](#-licencia)

---

## 📦 Requisitos

- Python 3.8 o superior  
- Librerías Python necesarias:

## ⚙️ Instalación
```bash
pip install pillow pillow-avif-plugin
```

## ▶️ Uso

Abre la aplicación ejecutando conversor_gui.py.
```bash
python conversor_gui.py
```
Selecciona el archivo de imagen que deseas convertir (.avif, .jpg o .jpeg).

Selecciona la carpeta de destino donde se guardará la imagen convertida.

Elige el formato de salida: JPG o AVIF.

Haz clic en Convertir.

Aparecerá un mensaje indicando la ubicación del archivo convertido.

## ⚡ Conversión a .exe (opcional)

Si quieres crear un ejecutable de Windows, utiliza PyInstaller:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed conversor_gui.py
```
Esto generará un archivo .exe en la carpeta dist/conversor_gui.exe que se puede ejecutar sin necesidad de Python.


## 📁 Estructura de archivos

📂 Proyecto
├── conversor_gui.py      # Código principal del convertidor
├── README.md             # Documentación
└── dist/                 # Carpeta generada al crear .exe (opcional)

## 📸 Capturas
![Captura](img/captura.JPG)

## 📜 Licencia

Proyecto de uso libre con fines educativos y de práctica en Python.

Creado por [Jordi Martin (Jordi-bit)]