# modulo para crear interfaces graficas de usuarios
from tkinter import *
import os.path


class Programa:

    def __init__(self):
        self.titulo = "javierefeku"
        self.icono = './imagenes/imagen.ico'
        self.icono_alt = './21-tkinter/imagenes/imagen.ico'
        self.size = "770x470"
        self.resizable = False

    def cargar(self):

        # creamos la ventana raiz
        ventana = Tk()
        self.ventana = ventana

        # titulo de la ventana
        ventana.title(self.titulo)

        # comprobar si existe un archivo
        ruta_icono = os.path.abspath(self.icono)

        if not os.path.isfile(ruta_icono):
            ruta_icono = os.path.abspath(self.icono_alt)
        # icono de la ventana
        ventana.iconbitmap(ruta_icono)

        # mostrar texto en el programa
        texto = Label(ventana, text=ruta_icono)
        texto.pack()


        # cambio en el tamaño de la ventana
        ventana.geometry(self.size)

        # bloquear el tamaño de la ventana
        if self.resizable:
            ventana.resizable(1, 1)
        else:
            ventana.resizable(0,0)

    def addTexto(self,dato):
        texto = Label(self.ventana, text = dato)
        texto.pack()
    
    def mostrar(self):
        # arrancar y mostrar la ventana hasta que se cierre
        self.ventana.mainloop()

#instanciar mi programa
programa = Programa()
programa.cargar()
programa.addTexto("F en el chat chavales")
programa.addTexto("sarela la serna valer")

programa.mostrar()
