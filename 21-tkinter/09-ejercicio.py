"""
CALCULADORA 
dos campos de texto
4 botones
mostrar el resultado
"""

from tkinter import *
from tkinter import messagebox as MessageBox

ventana = Tk()
ventana.geometry("400x400")
ventana.title("Calculadora by J")
ventana.config(bd=25)

def cFloat(numero):
    try:
        result= float(numero)
    except:
        MessageBox.showerror("Error", "Introduce bien el numero")

    return result

def suma():
    resultado.set(cFloat(dato1.get()) + cFloat(dato2.get()))
    mostrarResultado()

def resta():
    resultado.set(cFloat(dato1.get()) - cFloat(dato2.get()))
    mostrarResultado()

def multi():
    resultado.set(cFloat(dato1.get()) * cFloat(dato2.get()))
    mostrarResultado()

def division():
    resultado.set(cFloat(dato1.get()) / cFloat(dato2.get()))
    mostrarResultado()

def limpiar():
    dato1.set("")
    dato2.set("")

def mostrarResultado():
    MessageBox.showinfo("Resultado", f"El resultado es : {resultado.get()}")
    

dato1= StringVar()
dato2= StringVar()
resultado = StringVar()

marco = Frame(ventana, width=340, height=300)
marco.config(
    bd=5,
    relief=SOLID,
    padx=15,
    pady=15
)
marco.pack(side=TOP, anchor=CENTER)

Label(marco, text="numero 1: ").pack()
Entry(marco, textvariable=dato1, justify=CENTER).pack()

Label(marco, text="numero 2: ").pack()
Entry(marco, textvariable=dato2, justify=CENTER).pack()

Label(marco, text="").pack()



Button(marco, text="SUMA", command=suma).pack(side=LEFT, fill=X, expand=YES)

Button(marco, text="RESTA", command=resta).pack(side=LEFT, fill=X, expand=YES)

Button(marco, text="MULTIPLICACION", command=multi).pack(side=LEFT, fill=X, expand=YES)

Button(marco, text="DIVISION", command=division).pack(side=LEFT, fill=X, expand=YES)

borrar = Button(marco, text="Limpiar", command=limpiar)
borrar.pack(side=BOTTOM,anchor=S)
borrar.config(bg = "green")
"""
Label(marco, text="resultado: ").pack()
Label(marco, textvariable=resultado).pack()
"""


ventana.mainloop()