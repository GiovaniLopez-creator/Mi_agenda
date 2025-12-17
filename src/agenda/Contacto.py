class Contacto:
    def __init__(self, nombre, telefono, email, id=None):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "telefono": self.telefono,
            "email": self.email
        }

    @classmethod
    def from_row(cls, row):
        """
        Crea un contacto a partir de una fila SQLite:
        row = (id, nombre, telefono, email)
        """
        id_c, nombre, telefono, email = row
        return cls(nombre, telefono, email, id=id_c)

    def __str__(self):
        return f"[{self.id}] Nombre: {self.nombre} | Teléfono: {self.telefono} | Email: {self.email}"

