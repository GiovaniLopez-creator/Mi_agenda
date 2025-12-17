
from src.agenda.Contacto import Contacto
def test_crear_contacto():
    c=Contacto("Gio","123456789","gio@gmail.com")
    assert c.nombre=="Gio"
    assert c.telefono=="123456789"
    assert c.email=="gio@gmail.com"
