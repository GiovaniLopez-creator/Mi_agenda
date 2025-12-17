import os
import sqlite3
from src.db.conexion import set_database

TEST_DB = "agenda_test.db"

def setup_test_database():
    # Cambiar la base de datos por una temporal
    set_database(TEST_DB)

    # Si existe, la borramos para comenzar limpio
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

    conn = sqlite3.connect(TEST_DB)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE contactos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT,
            email TEXT
        );
    """)

    conn.commit()
    conn.close()

def teardown_test_database():
    # Borrar BD al finalizar los tests
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)
