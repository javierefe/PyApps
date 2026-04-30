from tkinter import *

ventana = Tk()
#ventana.geometry("500x500")

texto = Label(ventana, text="Bienvenidos al programa")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="orange",
    padx=10,
    pady=20
   
)
texto.pack(side=TOP,fill=X, expand=YES)

texto = Label(ventana, text="Bienvenidos al programa")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="green",
    padx=10,
    pady=20
)
texto.pack(side=LEFT,fill=X,expand=YES)

texto = Label(ventana, text="Bienvenidos al programa")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="red",
    padx=10,
    pady=20
)
texto.pack(side=LEFT,fill=X,expand=YES)
texto = Label(ventana, text="Bienvenidos al programa")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="blue",
    padx=10,
    pady=20
)
texto.pack(side=LEFT,fill=X,expand=YES)
ventana.mainloop()