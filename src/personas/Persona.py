class Persona:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad

    def saludar (self):
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años."

    def __str__(self):
        return f"Persona(nombre={self.nombre}, edad={self.edad})"
