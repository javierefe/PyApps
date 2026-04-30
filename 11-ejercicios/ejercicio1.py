numeros = [10,4,22,56,3,66,7,9]
print(numeros[3])
for numero in numeros:
    print(numero, end=", ")

print("\n")
def recorrerLista(lista):
    resultado = ""
    for elemento in lista:
        resultado +=str(elemento) + " "
    return resultado

print(recorrerLista(numeros))


print("\n")

numeros.sort()
print(numeros)

print(len(numeros))

elemento = int(input("Digite el  elemento que desea buscar: "))


if numeros[numeros.index(elemento)] == elemento:
    print(f"el numero q busca es: ",elemento )
else:
    print("el numero no  existe") 

