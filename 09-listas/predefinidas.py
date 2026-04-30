cantantes = ['2pac' , 'Drake', 'Bad Bunny', 'Julio Iglesias']
numeros = [1, 2, 5, 8, 3, 4]

#Ordenar
numeros.sort()
print(numeros)

#añadir elementos
cantantes.append("Natos y waor")
cantantes.insert(1, "David Bisbal")
print(cantantes)

#Eliminar elementos
cantantes.pop(1)
cantantes.remove('Bad Bunny')
print(cantantes)

#Dar la vuelta
numeros.reverse()
print(numeros)

#Buscar dentro de una lista
print('Drake' in cantantes)

#Contar elementos
print(len(cantantes))

#cuantas veces aparece un elemento
numeros.append(8)
print(numeros.count(8))

#conseguir index
print(cantantes.index("Drake"))

#unir listas
cantantes.extend(numeros)
print(cantantes)