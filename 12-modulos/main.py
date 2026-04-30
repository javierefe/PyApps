"""
#importa todo el modulo pero se tiene que acceder usando el nombre del archivo del modulo
#seguido de un . y el nombre de la funcion
import mimodulo
print(mimodulo.holaMundo("Javier Flores"))
print(mimodulo.sumaNumeros(3,4))
"""

"""
#Cuando solo se quiere usar un metodo o funcion del modulo
#se accede solo con el nombre de la funcion
from mimodulo import holaMundo
print(holaMundo("Javier Flores"))
"""

#se importa todas las funciones , ya no es necesario acceder cin el nombre de modulo
from mimodulo import *
print(holaMundo("Javier Flores"))
print(sumaNumeros(3,4))

#modulo fechas
import datetime
print(datetime.date.today())

fecha_completa = datetime.datetime.now()

print(fecha_completa)
print(fecha_completa.year)


#modulo matematicas
import math

print("Raiz cuadrada de 10: " , math.sqrt(10))

import random
print("Numero aleatorio entre 13 y 67: ", random.randint(15,67))
