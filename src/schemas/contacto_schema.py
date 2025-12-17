from pydantic import BaseModel, EmailStr

class ContactoCreate(BaseModel):
    nombre: str
    telefono: str
    email: EmailStr

class ContactoOut(BaseModel):
    id: int
    nombre: str
    telefono: str
    email: EmailStr
