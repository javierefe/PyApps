
pelicula = "batman"


#definir lista
#una tupla es un alista pero que no se puede modifficwr
peliculas = ["Batman", "Spiderman" ,"El señor de los anillos"]
#a un list() se le tiene que pasar una tupla (), lo que esta dentro es una tupla , 
#recien asi se convierte en una lista
cantantes = list(('2pac', 'drake', 'jeniffer lopez'))

variada = ["que fue causa", 14, 25.3,True]


"""
print(pelicula)
print(cantantes)
print(variada)
"""
"""
print(peliculas[2])
print(cantantes[2])
print(peliculas[1:])
"""
# peliculas[0] = "the hundred"
#print(peliculas)


#añadir elementos a la lista
"""
cantantes.append("Kase-o")
print(cantantes)

nueva_pelicula = ""
while nueva_pelicula != "parar":
    nueva_pelicula = input("Digite una nueva pelicula: ")
    if nueva_pelicula != "parar":
        peliculas.append(nueva_pelicula)

for pelicula in peliculas:
    #print(pelicula, end=", ")
    print(f"{peliculas.index(pelicula)} {pelicula}")
    print(str(peliculas.index(pelicula))+ " " +  str(pelicula))
"""
#listas multidimensionales

contactos = [
    [
        'Javier',
        'javi@gmail.com'
    ],
    [
        'Miguel',
        'miguel@gmail.com'
    ],
    [   'Fernando',
        'fer@gmail.com'
    ]
] 

#print(contactos)

for contacto in contactos:
    for elemento in contacto:
        print(elemento)
    print("\n")