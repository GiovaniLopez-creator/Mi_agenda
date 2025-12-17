import os
import sqlite3

# Ruta por defecto (BD real)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

DB_PATH = os.path.join(DATA_DIR, "agenda.db")

# Permite cambiar la base de datos para testing
def set_database(path):
    global DB_PATH
    DB_PATH = path

def get_connection():
    return sqlite3.connect(DB_PATH)
