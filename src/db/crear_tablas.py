from .conexion import get_connection
def crear_tablas(): 
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(""" CREATE TABLE IF NOT EXISTS contactos(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nombre TEXT NOT NULL,
                   telefono TEXT,
                   email TEXT
                   );
                   """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    crear_tablas()
    print("Tabla creada")