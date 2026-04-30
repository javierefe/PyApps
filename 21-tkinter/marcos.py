from tkinter import *

ventana = Tk()
ventana.title("Marcos - javier aprendiendo")
ventana.geometry("700x700")

marco_padre= Frame(ventana, width=250, height=250)
"""
marco_padre.config(
    bg ="lightblue",
    #bd = 5, #borde
    #relief = SOLID #relieve 
)
"""
marco_padre.pack(side=BOTTOM,anchor=S, fill=X, expand= YES)

marco = Frame(marco_padre, width=250, height=250)
marco.config(
    bg ="red",
    bd = 5, #borde
    relief =SOLID #relieve 
)
marco.pack(side=LEFT, anchor=SW)
marco.pack_propagate(False)

texto = Label(marco, text="Primer marco")
texto.config(
    bg="red",
    fg="white",
    font="Arial, 20",
    height=10,
    width=10,
    bd=3,
    relief=SOLID,
    anchor= CENTER

)
texto.pack(anchor=CENTER)

marco = Frame(marco_padre, width=250, height=250)
marco.config(
    bg ="green",
    bd = 5, #borde
    relief = SOLID #relieve 
)
marco.pack(side=RIGHT, anchor=SE)

marco_padre= Frame(ventana, width=250, height=250)
"""
marco_padre.config(
    bg ="lightblue",
    #bd = 5, #borde
    #relief = SOLID #relieve 
)
"""
marco_padre.pack(side=TOP,anchor=N, fill=X, expand= YES)

marco = Frame(marco_padre, width=250, height=250)
marco.config(
    bg ="blue",
    bd = 5, #borde
    relief = SOLID #relieve 
)
marco.pack(side=LEFT)

marco = Frame(marco_padre, width=250, height=250)
marco.config(
    bg ="orange",
    bd = 5, #borde
    relief = SOLID #relieve 
)
marco.pack(side=RIGHT)

ventana.mainloop()