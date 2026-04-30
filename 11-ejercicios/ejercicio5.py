


diccionario = [
    {
        "categoria" : "ACCION",
        "juegos" : ["GTA", "COD", "PUBG"]
    },
    {
        "categoria" : "AVENTURA",
        "juegos": ["Assasin", "Crash", "Prince of persia"]
    },
    {
        "categoria" : "DEPORTES",
        "juegos": ["Fifa 21", "Pro 21", "Moto GP 21"]
    }

]

for categoria in diccionario:
    print(f" ----- : {categoria['categoria']} -----")
    for juego in categoria['juegos']:
        print(juego)

 