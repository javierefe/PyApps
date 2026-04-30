
contador = 0
resultado = 0
for contador in range(0,10):
    print("Voy por el: " + str(contador))

    resultado = resultado + contador

print(str(resultado))

#ejemplo tablas de multiiplica
print("\n########### EJEMPLO #############")

numero_usuario = int(input("Introduce un numero para mostrar la tabla de multiplicar: "))

if numero_usuario < 1:
    numero_usuario = 1
print("#########Tabla de multiplicar#########")


for numero_tabla in range(1,11):
    print(f"{numero_usuario} x {numero_tabla} = {numero_usuario*numero_tabla}")
else:
    print("tabla finalizada")

