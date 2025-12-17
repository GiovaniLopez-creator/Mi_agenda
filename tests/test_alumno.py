
from src.personas.Alumno import Alumno

def test_promedio():
    a=Alumno("Gio",25,[7,8,9])
    assert a.promedio()==8.0

def test_comparacion_lt():
    a1=Alumno("Ana",20,[6,7,8])
    a2=Alumno("Luis",20,[5,6,7])
    assert a2<a1
def test_comparacion_eq():
    a1=Alumno("Ana",20,[6,7,8])
    a2=Alumno("Ana",20,[5,6,7])
    assert a1==a2
