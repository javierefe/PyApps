from tkinter import *
import os.path

#creamos la ventana
ventana = Tk()

#titulo de la ventana

ventana.title("Interfaz grafica by javier flores")

#comprobar si existe un archivo
ruta_icono = os.path.abspath('./imagenes/imagen.ico')

#para que funciones tanto en vscode como en el CMD
if not os.path.isfile(ruta_icono):
    ruta_icono = os.path.abspath('./21-tkinter/imagenes/imagen.ico')

#icono de la ventana
ventana.iconbitmap(ruta_icono)

#mostrar texto en el programa
texto = Label(ventana, text=ruta_icono)
texto.pack()

#icono de la vetana
#cuando se ejecuta desde vs code se ejecuta desde la carpeta py por eso se tiene que agregar
#pero si se ejecuta desde cmd se ejecuta desde el mismo programa ventana.py
#ventana.iconbitmap("./imagenes/imagen.ico")



#cambio en el tamaño de la ventana
ventana.geometry("750x450")

#bloquear el tamaño de la ventan
ventana.resizable(0,0)
#ventana.resizable(1,0)
#ventana.resizable(0,1)

#arrancar la ventana
ventana.mainloop()