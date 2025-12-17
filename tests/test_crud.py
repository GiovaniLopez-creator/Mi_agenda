import pytest
from db_setup import setup_test_database, teardown_test_database
from src.db.contactos_crud import (
    insertar_contacto,
    obtener_contactos,
    borrar_contacto,
    obtener_por_nombre,
    actualizar_contacto
)

@pytest.fixture(autouse=True)
def run_before_and_after_tests():
    setup_test_database()
    yield
    teardown_test_database()


def test_insertar_y_listar():
    insertar_contacto("Gio", "123", "gio@mail.com")
    insertar_contacto("Ana", "555", "ana@mail.com")

    filas = obtener_contactos()

    assert len(filas) == 2
    assert filas[0][1] == "Gio"
    assert filas[1][1] == "Ana"


def test_buscar_por_nombre():
    insertar_contacto("Gio", "123", "gio@mail.com")
    insertar_contacto("Giovanni", "555", "gio2@mail.com")

    resultados = obtener_por_nombre("Gio")

    assert len(resultados) == 2


def test_actualizar_contacto():
    insertar_contacto("Gio", "123", "gio@mail.com")
    filas = obtener_contactos()
    id_contacto = filas[0][0]

    actualizar_contacto(id_contacto, "GioNuevo", "999", "nuevo@mail.com")

    filas = obtener_contactos()
    assert filas[0][1] == "GioNuevo"
    assert filas[0][2] == "999"
    assert filas[0][3] == "nuevo@mail.com"


def test_borrar_contacto():
    insertar_contacto("Gio", "123", "gio@mail.com")
    filas = obtener_contactos()
    id = filas[0][0]

    borrar_contacto(id)

    filas = obtener_contactos()
    assert len(filas) == 0
