from .Contacto import Contacto
from ..db.contactos_crud import (
    insertar_contacto,
    obtener_contactos,
    borrar_contacto,
    obtener_por_nombre,
    actualizar_contacto
)

class Agenda:

    # -------------------------
    # CREATE
    # -------------------------
    def agregar_contacto(self, contacto: Contacto):
        insertar_contacto(contacto.nombre, contacto.telefono, contacto.email)

    # -------------------------
    # READ - listar todos
    # -------------------------
    def listar_contactos(self):
        filas = obtener_contactos()
        return [Contacto.from_row(fila) for fila in filas]

    # -------------------------
    # READ - buscar por nombre
    # -------------------------
    def buscar_por_nombre(self, nombre):
        filas = obtener_por_nombre(nombre)
        return [Contacto.from_row(fila) for fila in filas]

    # -------------------------
    # UPDATE
    # -------------------------
    def actualizar_contacto(self, contacto: Contacto):
        """
        Actualiza un contacto existente utilizando su ID.
        """
        if contacto.id is None:
            raise ValueError("El contacto no tiene ID. No se puede actualizar.")
        
        actualizar_contacto(contacto.id, contacto.nombre, contacto.telefono, contacto.email)

    # -------------------------
    # DELETE
    # -------------------------
    def borrar_por_id(self, id_contacto):
        """
        Borra un contacto por su ID.
        """
        borrar_contacto(id_contacto)

    # -------------------------
    # MÉTODO DE APOYO: imprimir todos
    # -------------------------
    def mostrar_contactos(self):
        contactos = self.listar_contactos()
        
        if not contactos:
            print("La agenda está vacía.")
            return
        
        for c in contactos:
            print(c)
