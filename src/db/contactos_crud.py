from .conexion import get_connection

# -------------------------
# CREATE
# -------------------------
def insertar_contacto(nombre, telefono, email):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO contactos (nombre, telefono, email)
        VALUES (?, ?, ?)
    """, (nombre, telefono, email))

    conn.commit()
    conn.close()


# -------------------------
# READ - obtener todos
# -------------------------
def obtener_contactos():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, nombre, telefono, email FROM contactos")
    filas = cur.fetchall()

    conn.close()
    return filas


# -------------------------
# READ - obtener por nombre
# -------------------------
def obtener_por_nombre(nombre):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, nombre, telefono, email
        FROM contactos
        WHERE nombre LIKE ?
    """, (nombre + "%",))

    filas = cur.fetchall()
    conn.close()
    return filas


# -------------------------
# UPDATE
# -------------------------
def actualizar_contacto(id_contacto, nombre, telefono, email):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE contactos
        SET nombre = ?, telefono = ?, email = ?
        WHERE id = ?
    """, (nombre, telefono, email, id_contacto))

    conn.commit()
    conn.close()


# -------------------------
# DELETE
# -------------------------
def borrar_contacto(id_contacto):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM contactos WHERE id = ?", (id_contacto,))
    conn.commit()
    conn.close()
