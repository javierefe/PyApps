"""
Crear programa
-una ventana 
- tamaño fijo
- ventana no redimencionble
- menu
- debe tener diferentes pantallas accedidas mediant el menu
-formulario de añadir productos
-guardar datos temporalmente
- mostrar datos listados en la pantallas
"""

from tkinter import *

ventana = Tk()
ventana.title("Proyecto tkinter")
ventana.geometry("700x700")
ventana.resizable(0,0)


def crearVentana():
    nueva_ventana = Toplevel(ventana)
    nueva_ventana.title("Añadir")
    nueva_ventana.geometry("700x700")
    nueva_ventana.resizable(0,0)

#Pantallas

def home():
    
    home_label.config(
        fg="white",
        bg="black",
        font=("Arial",30),
        padx=310,
        pady=20
    )
    home_label.grid(row=0, column=0)

    products_box.grid(row=1)

    #listar productos 
    for product in products:
        if len(product) ==3:
            Label(products_box, text=product[0]).grid()
            Label(products_box, text=product[1]).grid()
            Label(products_box, text=product[2]).grid()
            Label(products_box, text="--------------").grid()

    add_label.grid_remove()
    add_frame.grid_remove()
    info_label.grid_remove()
    data_label.grid_remove()
    return True

def add():
    
    add_label.config(
        fg="white",
        bg="black",
        font=("Arial",30),
        padx=210,
        pady=20
    )
    add_label.grid(row=0, column=0, columnspan=6)

    # campos del formulario
    add_frame.grid(row=1)
    add_name_label.grid(row=1, column=0, padx=5, pady=5, sticky=E)
    add_name_entry.grid(row=1, column=1, padx=5, pady=5, sticky=W)

    add_price_label.grid(row=2, column=0, padx=5, pady=5, sticky=E)
    add_price_entry.grid(row=2, column=1, padx=5, pady=5, sticky=W)

    add_description_label.grid(row=3, column=0, padx=5, pady=5, sticky=NE)
    add_description_entry.grid(row=3, column=1, padx=5, pady=5, sticky=W)
    add_description_entry.config(
        width=30,
        height=5,
        font=("Consolas", 12),
        padx=15,
        pady=15
    )

    add_separator.grid(row=4, column=1)

    boton.grid(row=5, column=1, sticky=NW)
    boton.config(
        padx=15,
        pady=5,
        bg="green",
        fg="white"
    )

    # ocultar otras pantallas
    home_label.grid_remove()
    info_label.grid_remove()
    data_label.grid_remove()

    return True

def info():
    
    info_label.config(
        fg="white",
        bg="black",
        font=("Arial",30),
        padx=250,
        pady=20
    )
    info_label.grid(row=0, column=0)
    data_label.grid(row=1, column=0)

    home_label.grid_remove()
    add_label.grid_remove()
    add_frame.grid_remove()
    return True

def add_product():
    products.append([
        name_data.get(),
        price_data.get(),
        add_description_entry.get("1.0", "end-1c")
    ])
    name_data.set("")
    price_data.set("")
    add_description_entry.delete("1.0", END)

    home()

#variables importantes
products = []
name_data = StringVar()
price_data= StringVar()

#definir campos de pantalla

home_label = Label(ventana, text="Inicio")
products_box =Frame(ventana, width=250)

add_label = Label(ventana, text="Añadir producto")


info_label = Label(ventana, text="Informacion")
data_label=Label(ventana, text="Creado por jf")

#campos del formulario

add_frame = Frame(ventana)
add_name_label = Label(add_frame, text="Nombre: ")
add_name_entry = Entry(add_frame, textvariable = name_data)

add_price_label = Label(add_frame, text="Precio: ")
add_price_entry = Entry(add_frame, textvariable = price_data)

add_description_label = Label(add_frame, text="Descripcion: ")
add_description_entry = Text(add_frame)

add_separator=Label(add_frame)
boton = Button(add_frame, text="Guardar", command=add_product)


#Cargar pantalla inicio

home()


#creando el menu
mi_menu = Menu(ventana)
mi_menu.add_command(label = "Inicio", command=home)
mi_menu.add_command(label = "Añadir", command=add)
mi_menu.add_command(label = "Informacion", command=info)
mi_menu.add_command(label = "Salir", command = ventana.quit)


#cargando el menu
ventana.config(
    menu = mi_menu
)


ventana.mainloop()