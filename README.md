# Sistema para gestión de Almacén

> ** PROYECTO EN DESARROLLO**

API REST desarrollada con **FastAPI** para la gestión integral de almacén. Sistema modular para control de productos, usuarios, roles y registro de movimientos.
Actualmente, la API utiliza un **almacenamiento en memoria (listas de Python)** para la gestión de datos. 
Esto permite probar la lógica de los endpoints y las validaciones de modelos de forma rápida.

**Próximos pasos:**
* Implementación de persistencia con **PostgreSQL** mediante el motor de **SQLModel**.
* Configuración de variables de entorno para credenciales de DB.

##  Tabla de Contenidos

- [Características](#características)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Endpoints](#endpoints)
- [Autenticación](#autenticación)
- [Contribución](#contribución)
- [Licencia](#licencia)

##  Características

- ✅ API REST con FastAPI
- ✅ Gestión de Usuarios
- ✅ Gestión de Productos en Almacén
- 🔄 Sistema de Roles y Permisos
- 🔄 Logging de Movimientos de Almacén
- 🔄 Validación de datos con Pydantic
- 🔄 Documentación automática con Swagger
- 🔄 Autenticación (en desarrollo)
- 🔄 Base de datos persistente (en desarrollo)

##  Requisitos Previos

- Python 3.8+
- pip o conda
- MySQL, PostgreSQL u otra base de datos soportada
- Git

##  Instalación

### 1. Clonar el repositorio

```bash
git clone <tu-repositorio>
cd store
```

### 2. Crear entorno virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

##  Configuración

### Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
# Base de Datos
DATABASE_URL=mysql://usuario:contraseña@localhost/store
# DATABASE_URL=postgresql://usuario:contraseña@localhost/store

# JWT
SECRET_KEY=tu-clave-secreta-muy-segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API
API_TITLE=Gestion de almacen
API_VERSION=1.0.0
```

### Configuración de Base de Datos

Edita [database.py](database.py) según tu base de datos preferida:

```python
# MySQL
DATABASE_URL = "mysql://user:password@localhost/store"

# PostgreSQL
DATABASE_URL = "postgresql://user:password@localhost/store"
```

##  Uso

### Iniciar el servidor

```bash
# Desarrollo
uvicorn main:app --reload

# Producción
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Acceder a la documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

##  Estructura del Proyecto

```
energy_pulse/
├── main.py                    # Punto de entrada de la aplicación
├── database.py               # Configuración de la base de datos
├── requirements.txt          # Dependencias del proyecto
├── README.md                 # Este archivo
├── .env                      # Variables de entorno 
├── .gitignore               # Archivos a ignorar en Git
│
├── models/                  # Modelos de datos
│   ├── user.py             # Modelo de Usuario
│   ├── product.py          # Modelo de Producto
│   ├── rol.py              # Modelo de Rol
│   └── product_log.py      # Modelo de Log de Productos
│
├── controllers/            # Lógica de negocio
│   ├── user_controller.py
│   ├── product_controller.py
│   ├── rol_controller.py
│   └── product_log_controller.py
│
├── routers/               # Rutas y endpoints
│   ├── user_router.py
│   ├── product_router.py
│   ├── rol_router.py
│   └── product_log_router.py
│
└─ static/                # Archivos estáticos
   └── images/
 
```

##  Endpoints

### Usuarios (`/users`)
- `GET /` - Listar todos los usuarios
- `POST /` - Crear nuevo usuario
- `GET /{id}` - Obtener usuario por ID
- `PUT /` - Actualizar usuario

### Productos (`/products`)
- `GET /` - Listar todos los productos
- `POST /` - Crear nuevo producto
- `PUT /` - Actualizar producto

**Estructura Producto:**
```json
{
  "id": 1,
  "name": "Cable Test",
  "description": "Descripción del producto",
  "code": "ABC-123",
  "category": "cabling",
  "amount": 10,
  "price": 2.50,
  "state": "active"
}
```

### Roles (`/rols`)
- ` Autenticación

> 🔄 **En desarrollo** - Implementación de autenticación JWT y sistema de permisos


##  Estado del Proyecto

| Componente | Estado |
|-----------|--------|
| CRUD Usuarios | ✅ Completado |
| CRUD Productos | ✅ Completado |
| CRUD Roles | ✅ Completado |
| CRUD Logs | ✅ Completado |
| Base de Datos | 🔄 En desarrollo |
| Autenticación JWT | 🔄 En desarrollo |
| Validaciones | 🔄 En desarrollo |
| Tests | 🔄 En desarrollo |
```python
# Header
Authorization: Bearer <token>
```

### Autenticación Básica
```python
# Header
Authorization: Basic base64(usuario:contraseña)
```

### Roles y Permisos
Los usuarios tienen roles asignados que determinan sus permisos en la API.

##  Tests

Ejecutar tests:

```bash
pytest test/

# Con cobertura
pytest --cov=. test/
```

##  Contacto

Para preguntas o sugerencias, contacte a nicolepapaquia@outlook.com

---

**Última actualización**: Enero 2026
