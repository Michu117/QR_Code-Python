# QR_Code Python
Programa desarrollado en Python para convertir texto a un Código QR y guardarlo como imagen .png

## Compilación
1. Instalar las librerías requeridas especificadas en el archivo [`requirements.txt`](QR_Code/requirements.txt) dentro del entorno virtual de Python.
   
2. Ejecutar `pip install pyinstaller` en el entorno virtual, posteriormente ejecutar `pyinstaller --onefile --windowed --name QR_Code_Generator main.py`.
   
3. Al ejecutar los anteriores comandos se creará la carpeta `build` en `QR_Code/build` que contiene procesos necesarios para la compilación. Se creará una segunda carpeta llamada `dist` en [`QR_Code/dist`](QR_Code/dist) que contendrá el archivo ejecutable compilado `.exe` nombrado `QR_Code_Generator.exe`

## Ejecutable Compilado
[![Descargar .exe](https://img.shields.io/badge/Descargar-QR_Code_Generator.exe-blue?style=for-the-badge&logo=windows)](https://github.com/Michu117/QR_Code-Python/releases/download/v1.0/QR_Code_Generator.exe)

