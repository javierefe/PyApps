from tkinter import *

ventana = Tk()
ventana.title("Marcos | Javier Flores")
ventana.geometry("700x700")

marco = Frame(ventana, width=250, height=250)
marco.config(
    bg="red",
    bd=5,
    relief=SOLID 
)
marco.pack(side=LEFT, anchor=SW)

marco = Frame(ventana, width=250, height=250)
marco.config(
    bg="green",
    bd=5,
    relief=SOLID 
)
marco.pack(side=RIGHT, anchor=SE)

marco = Frame(ventana, width=250, height=250)
marco.config(
    bg="lightblue",
    bd=5,
    relief=SOLID 
)
marco.pack(side=RIGHT, anchor=NW)

marco = Frame(ventana, width=250, height=250)
marco.config(
    bg="green",
    bd=5,
    relief=SOLID 
)
marco.pack(side=RIGHT, anchor=SE)

ventana.mainloop()