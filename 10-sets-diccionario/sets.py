"""
SET es un tipo de dato, para tener una coleccion de valores, pero no tiene ni inddice ni orden
"""

personas = {
    "Victor",
    "Manolo",
    "Francisco"

}
personas.add("Miguel")
personas.remove("Francisco")
print(type(personas))
print(personas)

