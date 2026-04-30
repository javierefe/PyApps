#Bucle while

numero_usuario = int(input("Dame un numero para mostrar su tabla: "))
n = 1
while n <= 10:
    print(f"{n} x {numero_usuario} = {n*numero_usuario}")
    n += 1
else:
    print("Tabla terminada")

