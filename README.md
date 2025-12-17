🏆 README.md – Versión Profesional (Portfolio Ready)
# 📒 Agenda API – FastAPI + SQLite + Testing  
![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-Database-07405e?logo=sqlite)
![Tests](https://img.shields.io/badge/Tests-Pytest-6A5ACD?logo=pytest)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 📌 Descripción

**Agenda API** es un proyecto backend desarrollado con **FastAPI**, **SQLite**, y **arquitectura modular basada en capas**.  
Incluye:

- CRUD completo de contactos  
- Validación automática con **Pydantic**  
- Persistencia real con **SQLite**  
- **Testing profesional** con pytest y TestClient  
- Documentación interactiva (Swagger y Redoc)  
- Arquitectura escalable: `api/`, `agenda/`, `db/`, `schemas/`, `tests/`

El objetivo del proyecto es demostrar habilidades profesionales en desarrollo backend moderno con Python.

---

## 🚀 Tecnologías utilizadas

- **Python 3.14**
- **FastAPI**
- **Uvicorn**
- **SQLite**
- **Pydantic**
- **Pytest**
- **HTTPX (TestClient)**

---

## 📂 Estructura del proyecto

```text
Mi_agenda/
│
├── src/
│   ├── api/                  # Endpoints HTTP (FastAPI)
│   ├── agenda/               # Lógica de negocio (clases, manejo interno)
│   ├── db/                   # SQLite + CRUD + conexión
│   ├── schemas/              # Modelos Pydantic
│   └── utils/                # Expresiones regulares y helpers
│
├── tests/                    # Suite completa de tests
│
├── README.md
├── requirements.txt
├── .gitignore
└── pytest.ini

🧱 Arquitectura
           ┌──────────────────┐
           │     Cliente      │
           └────────┬─────────┘
                    │ HTTP
           ┌────────▼────────┐
           │     FastAPI     │  ← Endpoints (api/)
           └────────┬────────┘
                    │ Llama métodos
           ┌────────▼────────┐
           │    Agenda       │  ← Lógica de negocio (agenda/)
           └────────┬────────┘
                    │ CRUD
           ┌────────▼────────┐
           │    SQLite       │  ← Persistencia (db/)
           └─────────────────┘

▶️ Cómo ejecutar el proyecto
1️⃣ Instalar dependencias
py -m pip install -r requirements.txt

2️⃣ Crear la base de datos
py -m src.db.crear_tablas

3️⃣ Levantar el servidor FastAPI
py -m uvicorn src.api.main:app --reload

4️⃣ Abrir la documentación interactiva

Swagger UI:
👉 http://127.0.0.1:8000/docs

Redoc:
👉 http://127.0.0.1:8000/redoc

📞 Endpoints principales
Método	Ruta	Descripción
GET	/contactos	Listar todos los contactos
POST	/contactos	Crear un nuevo contacto
GET	/contactos/{id}	Obtener un contacto por ID
PUT	/contactos/{id}	Actualizar un contacto
DELETE	/contactos/{id}	Eliminar un contacto
📤 Ejemplos de uso
Crear contacto
curl -X POST http://127.0.0.1:8000/contactos \
-H "Content-Type: application/json" \
-d "{\"nombre\":\"Gio\", \"telefono\":\"12345\", \"email\":\"gio@mail.com\"}"

Obtener contactos
curl http://127.0.0.1:8000/contactos

🧪 Testing

Ejecutar toda la suite:

py -m pytest -vv


Incluye:

Tests de API (GET/POST)

Tests de CRUD con SQLite

Tests de lógica (Alumno)

Tests de regex

Tests de validaciones

Salida esperada:

14 passed in 0.8s

🗄 Base de datos

La BD (SQLite) se genera automáticamente con:

py -m src.db.crear_tablas


Importante:
El archivo agenda.db NO debe subirse al repositorio (está ignorado con .gitignore).


📦 Instalación rápida (para devs)
git clone https://github.com/GiovaniLopez-creator/Mi_agenda
cd Mi_agenda
py -m pip install -r requirements.txt
py -m src.db.crear_tablas
py -m uvicorn src.api.main:app --reload

📜 Licencia

Este proyecto está bajo licencia MIT, permitiendo uso personal y comercial.

👨‍💻 Autor

Giovani Lopez
Desarrollador Backend & Full Stack Trainee
📧 Email: (giovanilopez3@gmail.com)
🔗 GitHub: https://github.com/GiovaniLopez-creator

⭐ Contribuciones

¡Contribuciones y sugerencias son bienvenidas!
Podés abrir issues o pull requests.

🎯 Objetivo del proyecto

Este proyecto fue diseñado para demostrar habilidades reales en:

Desarrollo de API REST profesionales

Modelado y validación con Pydantic

Testing automatizado

Arquitectura limpia y mantenible

Trabajo con SQLite

Uso de Git y GitHub

Si estás viendo este repositorio y te interesa mi trabajo, ¡no dudes en contactarme!
