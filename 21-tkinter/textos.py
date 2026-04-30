from tkinter import *

ventana = Tk()
ventana.geometry("700x500")

def pruebas(nombre, apellidos, pais):
    return f"Hola {nombre} {apellidos} veo que eres de {pais}"

texto = Label(ventana, text=pruebas(nombre="Javier", apellidos="Flores", pais="Peru"))
texto.pack(anchor=CENTER)
texto.config(
    width=50,
    height=3,
    fg = "blue",
    bg = "orange",
    font = ("verdana", 24),
    pady=20,
    padx=10

)

ventana.mainloop()