from tkinter import*
from tkinter import messagebox as MessageBox

ventana =Tk()
ventana.geometry("700x700")

def sacarAlerta():
    MessageBox.showerror("Alerta", "Hola soy javier flores")

Button(ventana, text="Mostrar alerta", command=sacarAlerta).pack()

def salir(nombre):
    resultado = MessageBox.askquestion("Salir", "quieres continuar")
    if resultado != "yes":
        MessageBox.showinfo("Chau causa", f"adios {nombre}")
        ventana.destroy()
Button(ventana, text="Salir", command=lambda: salir("Britany Lady")).pack()

ventana.mainloop()