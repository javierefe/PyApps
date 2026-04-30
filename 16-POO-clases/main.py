
# definir una clase (molde para crear mas objetos de ese tipo)
# (coche) con caracteristicas similares

class Coche:
    # atributos o propiedades
    # caracteristicas del coche
    color = "rojo"
    marca = "ferrari"
    modelo = "aventador"
    velocidad = 300
    caballaje = 500
    plazas = 2

    # metodos son acciones que hace el objeto
    def setColor(self, color):
        self.color = color

    def getColor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo
    
    def getModelo(self):
        return self.modelo

    def acelerar(self):
        self.velocidad += 1

    def frenar(self):
        self.velocidad -= 1
    
    def getVelocidad(self):
        return self.velocidad

# fin definicion clase

# crear objeto o instanciar la clase


coche = Coche()


coche.setColor("amarillo")
coche.setModelo("murcielago")

print(coche.marca, coche.getModelo(), coche.getColor())
print("Velocidad Actual: ", coche.velocidad)


coche.acelerar()
coche.acelerar()
coche.acelerar()
coche.acelerar()
coche.frenar()

print("Velocidad Actual: ", coche.getVelocidad())

# crear mas objetos

coche2 = Coche()