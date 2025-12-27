# Definición de la clase Persona
# Una clase es un molde o plantilla para crear objetos
class Persona():

    # Método constructor
    # Se ejecuta automáticamente cuando se crea un objeto
    # self representa al objeto que se está creando
    def __init__(self, nombre, edad):
        self.nombre = nombre  # Atributo nombre
        self.edad = edad      # Atributo edad

    # Método de la clase
    # Devuelve una presentación de la persona
    def presentacion(self):
        return f"Hola mi nombre es {self.nombre} y tengo {self.edad} años de edad"

    # Método que evalúa si la persona es mayor de edad
    def edad_persona(self):
        if self.edad >= 18:
            return f"¿Es mayor de edad?\n{True}"
        else:
            return f"¿Es mayor de edad?\n{False}"


# Creación de un objeto (instancia de la clase Persona)
persona1 = Persona("Wesly", 16)

# Llamada a los métodos del objeto
print(persona1.presentacion())
print(persona1.edad_persona())


 