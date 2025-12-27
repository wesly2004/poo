class personaje():
    def __init__(self, nombre, clase, nivel, salud, mana):
        self.nombre = nombre
        self.clase = clase
        self.nivel = nivel
        self.mana = mana
        self.salud = salud
    #metodo para atacar a un objetivo 
    def atacar(self, objetivo): 
        return f"{self.nombre} ataca a {objetivo}!"   
    
    #metodo para curarse 
    def  curar(self, cantidad):
        self.salud += cantidad
        return f"{self.nombre} se cura {cantidad} puntos de vida"
    
heroe = personaje("Wesly", "Gerrero", 10, 100, 30)

class Mago(personaje):
    def __init__(self, nombre, nivel, salud, mana, poder_magico):
        super().__init__(nombre, "Mago", nivel, salud, mana)
        self.poder_magico = poder_magico
# metodo para lanzar hechizo
    def lanzar_hechizo(self, hechizo, objetivo):
        if self.mana >= 10:
            self.mana -= 10
            return f"{self.nombre} lanza hechizo {hechizo} a {objetivo}!"
        else:   
            return f"{self.nombre} no tiene suficiente mana para lanzar {hechizo}."
Mago1 = Mago("Gandalf", 15, 80, 100, "Fuego")


class Guerrero(personaje):
    def __init__(self, nombre, nivel, salud, mana, fuerza):
        super().__init__(nombre, "Guerrero", nivel, salud, mana)
        self.fuerza = fuerza
# metodo para ataque fuerte
    def ataque_fuerte(self, objetivo):
        return f"{self.nombre} realiza un ataque fuerte a {objetivo} con fuerza {self.fuerza}!"
Guerrero1 = Guerrero("Aragorn", 12, 120, 20, 50)
print(Mago1.lanzar_hechizo("Bola de fuego", "Wesly"))
print(heroe.curar(20))
print(Guerrero1.ataque_fuerte("Mago"))