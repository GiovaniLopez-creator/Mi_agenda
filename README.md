# 📒 Agenda API – FastAPI + SQLite + Testing

Proyecto backend desarrollado como práctica profesional de arquitectura limpia, APIs REST y testing automatizado.

Incluye:
- API REST completa con FastAPI
- CRUD persistente usando SQLite
- Modelos de validación con Pydantic
- Arquitectura modular basada en `src/`
- Test de lógica, test de CRUD y test de API (pytest)
- Menú CLI para uso local
- Documentación automática con Swagger

---

## 🚀 Tecnologías utilizadas
- **Python 3.14**
- **FastAPI**
- **Pydantic**
- **Uvicorn**
- **SQLite**
- **Pytest**
- **HTTPX (para TestClient)**

---

## 📂 Estructura del proyecto

mi_agenda/
│
├── src/
│ ├── api/
│ │ ├── main.py
│ │ └── init.py
│ ├── agenda/
│ │ ├── Agenda.py
│ │ ├── Contacto.py
│ │ └── init.py
│ ├── db/
│ │ ├── conexion.py
│ │ ├── contactos_crud.py
│ │ ├── crear_tablas.py
│ │ └── init.py
│ └── schemas/
│ ├── contacto_schema.py
│ └── init.py
│
├── tests/
│ ├── test_api.py
│ ├── test_crud.py
│ ├── test_contacto.py
│ ├── test_alumno.py
│ └── test_regex.py
│
├── requirements.txt
├── pytest.ini
└── README.md

---

## ▶️ Ejecución del servidor FastAPI

En la raíz del proyecto correr:

py -m uvicorn src.api.main:app --reload

Luego abrir en el navegador:

- Documentación Swagger:  
  👉 http://127.0.0.1:8000/docs

- Documentación Redoc:  
  👉 http://127.0.0.1:8000/redoc

---

## 🧪 Ejecutar los tests

py -m pytest -vv

El proyecto incluye:
- Tests de API (create, list)
- Tests del CRUD en SQLite temporal
- Tests de modelos
- Tests de lógica (Alumno)
- Tests de expresiones regulares

---

## 🗄 Crear la base de datos

py -m src.db.crear_tablas


Esto genera el archivo SQLite necesario para la API.

---

## 📞 Endpoints principales

| Método | Ruta | Descripción |
|-------|------|-------------|
| GET | /contactos | Lista todos los contactos |
| POST | /contactos | Crea un nuevo contacto |
| GET | /contactos/{id} | Obtiene un contacto por ID |
| PUT | /contactos/{id} | Actualiza un contacto |
| DELETE | /contactos/{id} | Elimina un contacto |

---

## 🧱 Arquitectura del proyecto

Este proyecto utiliza una arquitectura basada en capas:

- **api/** → endpoints HTTP  
- **agenda/** → lógica de negocio  
- **db/** → acceso a datos (CRUD + SQLite)  
- **schemas/** → modelos de validación Pydantic  
- **tests/** → suite de pruebas automatizadas

Esta separación permite:
- escalabilidad  
- testing independiente  
- mayor claridad de responsabilidades  
- facilidad de mantenimiento  

---

## 💼 Autor

Proyecto desarrollado como práctica profesional de backend con Python.

---

