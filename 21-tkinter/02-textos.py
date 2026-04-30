from tkinter import *

ventana = Tk()
ventana.geometry("500x500")

texto = Label(ventana, text="Bienvenidos al programa")
texto.config(
    font=("Consolas",15),
   
)
texto.pack(anchor=CENTER)
ventana.mainloop()