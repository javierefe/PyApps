nombre = "JAVIER FLORES"

#funciones ggenerales
print(type(nombre))

#detectar el tipado
comprobar = isinstance(nombre, str)

if comprobar:
    print("Esa variable es un string")
else:
    print("No es una cadena")


#limpiar espacions

frase= "     mi contenido"
print(frase)
print(frase.strip())

#eliminar variables
year = 2022
print(year)

del year

#comprobar variables vacia
texto = " ff "
if len(texto) <= 0:
    print("la variable esta vacia")
else:
    print("la variable tiene contenido", len(texto))




