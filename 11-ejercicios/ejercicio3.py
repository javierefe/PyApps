"""Programa que compruebe si una variable esta vacia y si esta vacia rellenarla con texto 
en minuscula y mostrarla en mayuscula """

def estaVacia(variable):
    if variable == "":
        print("La variable esta vacia")
        print(variable)
        variable='variable'
        print(variable)
        variable = variable.upper()
        return variable
    return "La variable no esta vacia"
variable = " "
print(estaVacia(variable))






