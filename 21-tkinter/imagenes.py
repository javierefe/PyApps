from tkinter import*
from PIL import Image, ImageTk


ventana = Tk()
ventana.geometry("700x500")

Label(ventana,text="Hola mundo soy javier").pack(anchor=W)

imagen = Image.open('./21-tkinter/imagenes/lobo.jpg')
render = ImageTk.PhotoImage(imagen)

Label(ventana, image = render).pack(anchor=CENTER)

ventana.mainloop()