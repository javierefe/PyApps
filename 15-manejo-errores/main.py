#manejar excepciones y manejar errores en codigo
#suceptible  a falla/errores


nombre = input("¿cual es tu nombre?: ")

try:
    if len(nombre) > 1:
        nombre_usuario = "El nombre es " + nombre
    print(nombre_usuario)
  
except:
    print("Ha ocurrido un error con el nombre")
else:
    print("Todo ha funciona do correctamente")
finally:
    print("Fin de la iteracion")
