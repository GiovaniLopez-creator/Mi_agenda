
from src.utils.ExpresionR import (validar_email, validar_password, encontrar_fecha, reemplazar, extraer_datos)
def test_validar_email():
    assert validar_email("test@gmail.com")==True
    assert validar_email("invalid-email")==False
def test_validar_password():
    assert validar_password("Password1@")==True
    assert validar_password("pass")==False
def test_encontrar_fecha():
    texto="Hoy es 12/05/2023 y mañana es 13/05/2023."
    fechas=encontrar_fecha(texto)
    assert fechas==["12/05/2023","13/05/2023"]
def test_extraer():
    texto="Nombre: Gio, Apellido: Lopez, Edad: 23, Email: gio@gmail.com"
    datos=extraer_datos(texto)
    assert datos["nombre"]=="Gio"
    assert datos["apellido"]=="Lopez"
    assert datos["edad"]=="23"
    assert datos["email"]=="gio@gmail.com"
