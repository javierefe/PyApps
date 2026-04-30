"""
#ejemplo 1

print("########### EJEMPLO 1 ##################")

#color = "rojo"
color = input("Adivina cuales mi color favorito?: ")

if color == "rojo":
    print("En horabuena")
    print("El colo es rojo")
else:
    print("El colo no es rojo")

"""
#operadores de comparacion
#print("########### EJEMPLO 2 ##################")
year = 2020 

if year>= 2021:
    print("Estamos de 2021 en adleante")
else:
    print("Es un año anterior a 2021")


#operadores de comparacion
print("########### EJEMPLO 3 ##################")

nombre = "Javier Flores"
ciudad = "Barcelona"
continente = "Europa"
edad = 55
mayoria_edad = 18

if edad >= mayoria_edad:
    print(f"{nombre} es mayor de edad")
    if continente != "Europa":
        print("El usuario no es europeo")
    else:
        print(f"Es europeo y de {ciudad}")
else:
    print(f"{nombre} No es mayor de edad! ")

#operadores de comparacion


"""
dia = 1

if dia == 1:
    print("Es lunes")
else:
    if dia == 2:
        print("Es martes")
"""
dia = 1

if dia == 1:
    print("Es lunes")
elif dia == 2:
    print("Es Martes")
elif dia == 3:
    print("Es Miercoles")
elif dia == 4:
    print("Es Jueves")
elif dia == 5:
    print("Es Viernes")
else:
    print("Es fin de semana")


#operadores de comparacion
print("########### EJEMPLO 5 ##################")

edad_minima= 18
edad_maxima = 65
edad_oficial = 17

if edad_oficial >= 18