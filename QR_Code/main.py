import qrcode
import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk

ventana = tk.Tk()

ventana.title("Generador de Código QR")
ventana.geometry("800x600")

tk.Label(ventana, text="Texto para el QR:").pack(pady=5)
entrada_texto = tk.Entry(ventana, width=50)
entrada_texto.pack(pady=5)

tk.Label(ventana, text="Nombre del archivo:").pack(pady=5)
entrada_nombre = tk.Entry(ventana, width=50)
entrada_nombre.pack(pady=5)

def qrcreate():
    texto = entrada_texto.get()
    nombre_imagen = entrada_nombre.get() + ".png"

    if not texto or not nombre_imagen:
        messagebox.showwarning("Los campos están vacíos", "Por favor ingrese el texto y el nombre del archivo.")
        return

    qr = qrcode.QRCode(version=1, box_size=10, border=1)
    qr.add_data(texto)
    qr.make(fit=True)

    img_qr = qr.make_image(fill_color="black", back_color="white")

    if not nombre_imagen.endswith(".png") and not nombre_imagen.endswith(".jpg"):
        nombre_imagen += ".png"
    img_qr.save(nombre_imagen)

    img_qr = img_qr.resize((250, 250))
    img_tk = ImageTk.PhotoImage(img_qr)

    etiqueta_imagen.config(image = img_tk)
    etiqueta_imagen.image = img_tk

    messagebox.showinfo("¡Listo!", f"Código QR guardado como {nombre_imagen}")

tk.Button(ventana, text="Generar QR Code", command=qrcreate).pack(pady=20)

etiqueta_imagen = tk.Label(ventana)
etiqueta_imagen.pack()

ventana.mainloop()
