from tkinter import *

ventana = Tk()

texto = Label(ventana, text="Basico 1")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="orange",
    padx=10,
    pady=20
)
texto.pack(side=TOP, fill=X, expand=YES)

texto = Label(ventana, text="Basico 1")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="green",
    padx=10,
    pady=20
)
texto.pack(side=LEFT, fill=X, expand=YES)

texto = Label(ventana, text="Basico 1")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="red",
    padx=10,
    pady=20
)
texto.pack(side=LEFT, fill=X, expand=YES)

texto = Label(ventana, text="Basico 1")
texto.config(
    height=3,
    font=("Consolas",15),
    bg="yellow",
    padx=10,
    pady=20
)
texto.pack(side=LEFT, fill=X, expand=YES)

ventana.mainloop()