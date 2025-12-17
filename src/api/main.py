from fastapi import FastAPI
from fastapi import HTTPException
from ..agenda.Agenda import Agenda
from ..agenda.Contacto import Contacto
from ..schemas.contacto_schema import ContactoCreate, ContactoOut

app = FastAPI()

agenda = Agenda()

@app.get("/contactos", response_model=list[ContactoOut])
def listar_contactos():
    contactos = agenda.listar_contactos()
    return [c.to_dict() for c in contactos]


@app.post("/contactos", response_model=ContactoOut)
def agregar_contacto(contacto: ContactoCreate):
    nuevo = Contacto(contacto.nombre, contacto.telefono, contacto.email)
    agenda.agregar_contacto(nuevo)
    # Recupero el último insertado desde la BD
    contactos = agenda.listar_contactos()
    return contactos[-1].to_dict()

@app.get("/contactos/{id}", response_model=ContactoOut)
def obtener_contacto(id: int):
    contactos = agenda.listar_contactos()
    for c in contactos:
        if c.id == id:
            return c.to_dict()
    raise HTTPException(status_code=404, detail="Contacto no encontrado")

@app.put("/contactos/{id}", response_model=ContactoOut)
def actualizar_contacto(id: int, datos: ContactoCreate):
    contactos = agenda.listar_contactos()
    for c in contactos:
        if c.id == id:
            actualizado = Contacto(datos.nombre, datos.telefono, datos.email, id=id)
            agenda.actualizar_contacto(actualizado)
            return actualizado.to_dict()

    raise HTTPException(status_code=404, detail="Contacto no encontrado")

@app.delete("/contactos/{id}")
def borrar_contacto(id: int):
    contactos = agenda.listar_contactos()
    if not any(c.id == id for c in contactos):
        raise HTTPException(status_code=404, detail="Contacto no encontrado")

    agenda.borrar_por_id(id)
    return {"status": "ok", "message": f"Contacto {id} eliminado"}