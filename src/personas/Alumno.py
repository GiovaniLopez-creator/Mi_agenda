from .Persona import Persona
class Alumno(Persona):
    def __init__(self,nombre,edad,notas):
        super().__init__(nombre,edad)
        self.notas=notas
    def promedio(self):
        promedio=sum(self.notas)/len(self.notas)
        return promedio
    def aprueba(self):
        return self.promedio()>=6
    def __str__(self):
        mensaje=f"Alumno {self.nombre}, Edad: {self.edad}, promedio: {self.promedio()}, Aprueba {self.aprueba()}"
        return mensaje
    def __eq__ (self,otro):
        if self.nombre==otro.nombre and self.edad==otro.edad:
            return True
        else: 
            return False
    def __lt__ (self,otro):
        if sum(self.notas)/len(self.notas) < sum(otro.notas)/len(otro.notas):
            return True 
        else:
            return False
        