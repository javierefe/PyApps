"""
CALCULADORA 
dos campos de texto
4 botones
mostrar el resultado
"""

from tkinter import *
from tkinter import messagebox as MessageBox

class Calculadora:

    def __init__(self, alertas):
        self.dato1= StringVar()
        self.dato2= StringVar()
        self.resultado = StringVar()
        self.alertas = alertas

    def cFloat(self, numero):
        try:
            result= float(numero)
        except:
            self.alertas.showerror("Error", "Introduce bien el numero")

        return result

    def suma(self):
        self.resultado.set(self.cFloat(self.dato1.get()) + self.cFloat(self.dato2.get()))
        self.mostrarResultado()

    def resta(self):
        self.resultado.set(self.cFloat(self.dato1.get()) - self.cFloat(self.dato2.get()))
        self.mostrarResultado()

    def multi(self):
        self.resultado.set(self.cFloat(self.dato1.get()) * self.cFloat(self.dato2.get()))
        self.mostrarResultado()

    def division(self):
        self.resultado.set(self.cFloat(self.dato1.get()) / self.cFloat(self.dato2.get()))
        self.mostrarResultado()

    def limpiar(self):
        self.dato1.set("")
        self.dato2.set("")

    def mostrarResultado(self):
        self.alertas.showinfo("Resultado", f"El resultado es : {self.resultado.get()}")
    

ventana = Tk()
ventana.geometry("400x400")
ventana.title("Calculadora by J")
ventana.config(bd=25)

calculadora = Calculadora(MessageBox)



marco = Frame(ventana, width=340, height=300)
marco.config(
    bd=5,
    relief=SOLID,
    padx=15,
    pady=15
)
marco.pack(side=TOP, anchor=CENTER)

Label(marco, text="numero 1: ").pack()
Entry(marco, textvariable=calculadora.dato1, justify=CENTER).pack()

Label(marco, text="numero 2: ").pack()
Entry(marco, textvariable=calculadora.dato2, justify=CENTER).pack()

Label(marco, text="").pack()



Button(marco, text="SUMA", command=calculadora.suma).pack(side=LEFT, fill=X, expand=YES)

Button(marco, text="RESTA", command=calculadora.resta).pack(side=LEFT, fill=X, expand=YES)

Button(marco, text="MULTIPLICACION", command=calculadora.multi).pack(side=LEFT, fill=X, expand=YES)

Button(marco, text="DIVISION", command=calculadora.division).pack(side=LEFT, fill=X, expand=YES)

borrar = Button(marco, text="Limpiar", command=calculadora.limpiar)
borrar.pack(side=BOTTOM,anchor=S)
borrar.config(bg = "green")
"""
Label(marco, text="resultado: ").pack()
Label(marco, textvariable=resultado).pack()
"""


ventana.mainloop()