# 📘 YourSpace Backend
> YourSpace es un laboratorio de ingeniería de software disfrazado de sistema de reservas 

> ⚠️ ¡Documentación bilingüe!

## 📋 Table of Contents

 - [🗒️ Description](#️-description)
 - [🏛️ Technologies](#️-technologies-and-knowledges)
 - [⚙️ Setup](#️-setup)
 - [💡Cómo correr el código](#-cómo-correr-el-código)
 - [🧩 Estructura del Backend](#-estructura-del-backend)
 - [🏛️ Arquitectura del Sistema](#️-arquitectura-del-sistema)
 - [🧱 Capas y Módulos](#-capas-y-módulos)
 - [🎯Variables de Entorno](#variables-de-entorno)
 - [❓ Q&A](#qa)
 - [🛤️ Flujos](#️-flujos)

---
## 🗒️ Description

YourSpace is a basic web app for all the events spaces owners. Here you can manage your spaces. This is the -*backend*- project. Let's see step by step how it was built, what you can learn about software engiinering hight level foundations, how to run it and take considarations.


## 🏛️ Technologies and Knowledges

```text
FastAPI
Pytest
Pydantic
SQLAlchemy
Alembic (migraciones del esquema)
psycopg 3 (driver de PostgreSQL)
PostgreSQL alojado en Neon (conectado; el registro de owner persiste datos)
Arquitectura por capas
SonarQube
Uvicorn
OpenAPI

En progreso ------------------------> Próximo

JWT
Flujos de space y reservation
LLM Local --> Chatbot
Docker
GitHub Actions
```

## ⚙️ Setup

### Prerequisitos y Tecnologías

*En la máquina local:*
- **Python 3.11.9**
- **pip (last version)**

*Frameworks e imports relevantes:*
- **fastapi** --> web framework
- **psycopg[binary]** --> driver de PostgreSQL (psycopg 3, el recomendado por Neon)
- **sqlalchemy** --> SQL and ORM features
- **pytest** --> testing framework
- **coverage** --> measuring code coverage
- **pytest-cov** --> pytest plugin
- **passlib** --> hashing password library
- **bcrypt** --> password hashing algorithm
- **alembic** --> migraciones del esquema de la base de datos
- **python-dotenv** --> carga las variables del archivo `.env`
- **pydantic-settings** --> configuración validada (`infrastructure/config.py`)
- **asyncpg** --> database interface library designed specifically for PostgreSQL and Python/asyncio 


### Paso 1 — Clonar el repositorio

Método HTTPS (el más común) : 

```bash
git clone https://github.com/Foster-11/Your-Space-Backend.git
cd Your-Space-Backend
```

Con SSH (método avanzado): 
```bash
git clone git@github.com:Foster-11/Your-Space-Backend.git
cd Your-Space-Backend
```

### REALIZAR LOS PASOS DEL 2 AL 5 PARA CADA DISPOSITIVO DIFERENTE EN EL QUE CLONÓ EL REPOSITORIO
### Paso 2 — Crear espacio virtual (Solo por 1ra vez)

Las instrucciones para crear un ambiente virtual para implementar FastAPI está en la documentación oficial:
```
https://fastapi.tiangolo.com/virtual-environments/#install-packages-directly
```

Sin embargo, aquí también te indico cómo.
#### **Crear entorno virtual**
Asegurese de estar ubicado en el repositorio del proyecto
```bash
python -m venv .venv
```

El repositorio ya debe excluir `.venv` mediante `.gitignore`; no es necesario
añadir el entorno virtual a Git.

### Paso 3 — Activar el entorno virtual
Actívalo en cada terminal que vayas a usar para ejecutar el proyecto.

**terminal bash:**
```bash
source .venv/Scripts/activate
```

**terminal powerShell:**
```bash
.venv\Scripts\Activate.ps1
```

### Paso 4 — Actualizar a la última version el pip
```bash
python -m pip install --upgrade pip
```

### Paso 5 — Instalar los paquetes por medio de requirements.txt
```bash
pip install -r requirements.txt
```

### Configurar la conexión a la base de datos

1. Crea una base de datos en Neon y copia sus dos connection strings:
   la **pooled** y la **unpooled** (ver [Variables de Entorno](#variables-de-entorno)).
2. Copia `.env.template` a `.env` y completa los valores. `.env` nunca se sube al repositorio.
3. Verifica la conexión (opcional): `python neonTestConnection.py`.
4. Crea las tablas aplicando las migraciones:

```bash
alembic upgrade head
```

La conexión por sí sola no crea tablas: el esquema se administra con Alembic.
Consulta [Persistencia e infraestructura](./infrastructure/README.md) para el
detalle de migraciones y la sección de Troubleshooting.

Neon CLI es opcional; no es necesario para que SQLAlchemy use una URL de conexión.

---

## 💡 Cómo correr el código

```bash
python main.py
```

El comando anterior usa la función `start()` de `main.py` y configura Uvicorn
en `127.0.0.1:8070`. También se puede iniciar directamente la aplicación ASGI:

```bash
uvicorn api.app:app --host 127.0.0.1 --port 8070 --reload
```
> Personalmente prefiero ejecutarlo con uvicorn


En la siguiente url podrás encontrar la documentación generada por FastAPI del proyecto

`http://127.0.0.1:8070/docs`

[Volver arriba](#-table-of-contents)



## 🧩 Estructura del Backend

```
root/
├── main.py
│
├── api/                    # Capa HTTP
│   ├── app.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── owner_router.py
│   │   ├── space_router.py
│   │   └── reservation_router.py
│   ├── schemas/            # Pydantic (request/response)
│   │   ├── __init__.py
│   │   ├── owner_schema.py
│   │   ├── space_schema.py
│   │   └── reservation_schema.py
│
├── complements/            # Archivos de documentación complementaria 
│   ├── YourSpace-DbDiagram.dbml
│   ├── instructions.txt
├── domain/                 # Núcleo del negocio (TESTEABLE)
│   ├── exceptions/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── owner.py
│   │   └── reservation.py
│   ├── models/             # Dataclasses del dominio, sin dependencia ORM
│   │   ├── owner.py
│   │   ├── space.py
│   │   └── reservation.py
│   ├── repositories/      # Fakes en memoria para pruebas unitarias
│   │   └── fakes.py
│   ├── security/
│   │   ├── __init__.py
│   │   └── password.py
│   ├── services/           # Lógica del negocio
│   │   ├── __init__.py
│   │   ├── owner_service.py
│   │   ├── space_service.py
│   │   └── reservation_service.py
│
├── infrastructure/         # Detalles técnicos
|   ├──config.py            # Centraliza la configuración para la conexión a Neon
│   ├── db/
│   │   ├── session.py      # configuración del engine SQLAlchemy
│   │   ├── base.py         # Base declarativa de SQLAlchemy
│   │   ├── models/         # Modelos ORM y relaciones
│   │   └── repositories/
│   │       ├── owner_repository.py
│   │       ├── space_repository.py
│   │       └── reservation_repository.py
│   ├── broker/             # (No existe aún)futuros eventos/mensajería
|
├── alembic/
|   ├──versions/
|   ├──env.py
|   ├──script.py.mako
|   └──README.md
│
├── tests/
│   ├── unit/
│   │   ├── test_main.py
│   │   ├── test_owner_service.py
│   │   ├── test_reservation_service.py
│   │   └── test_space_service.py
│   ├── conftest.py        # configuración personalizada para testing - pytest
│   └── README.md          # Documentación de las pruebas realizadas
│
├── .env.template          # template con los indicadores de la configuración
├── .gitignore
├── requirements.txt
├── sonar-project.properties    # Configuración personalizada para sonarQube local
└── README.md


```


## 🏛️ Arquitectura del Sistema

- **¿Qué arquitectura utiliza YourSpace?**

YourSpace está organizado como un monolito con módulos y capas. El flujo de
**registro de propietario** ya recorre todas las capas hasta PostgreSQL. Los demás
endpoints (login, consulta y borrado de owners) siguen siendo provisionales y se
irán conectando flujo por flujo.

Esta decisión fue tomada porque el objetivo principal del proyecto es aprender fundamentos sólidos de ingeniería de software antes de abordar arquitecturas más avanzadas como Event Sourcing, CQRS, Microservicios o Multi-Tenancy

- **¿Qué es un Monolito?**

Un monolito es una aplicación donde todos los componentes se despliegan como una sola unidad.

Por ejemplo:
```text
YourSpace
├── API
├── Domain
├── Infrastructure
├── Tests
└── Database
```
En un monolito **modular**, los módulos tienen responsabilidades diferenciadas
y se comunican mediante fronteras explícitas. En este repositorio, los servicios
usan operaciones de repositorio por convención; todavía no hay interfaces
formales para esos repositorios. Esta organización puede complementarse con
conceptos de Domain-Driven Design, pero no implica que el sistema implemente
completamente ese enfoque.


Un monolito modular permite desplegar la aplicación como una unidad y mantener
el código organizado en módulos. Esta estructura reduce la complejidad operativa
frente a distribuir el sistema en varios servicios.

- **Arquitectura por capas**

Consiste en dividir el sistema según responsabilidades, cada capa tiene una función específica dentro de la aplicación:

```text
HTTP request
     │
     ▼
API (schemas y routers)
     │
     ▼
Domain (servicios, modelos y comportamiento esperado del repositorio)
     ▲
     │ implementación del acceso a datos
Infrastructure (repositorios SQLAlchemy y modelos ORM)
     │
     ▼
PostgreSQL
```
Para ver la diferencia entre dataclasses, ORM y repositorios, consulta
[la guía de infraestructura](./infrastructure/README.md).

El registro de owner implementa el recorrido completo del diagrama: router →
servicio → repositorio SQLAlchemy → PostgreSQL en Neon. Algunos endpoints aún
usan valores de ejemplo o no tienen repositorio inyectado (por ejemplo, el login),
y se completarán junto con la autenticación.



## 🧱 Capas y Módulos

### Aplication Entry Point

No es una capa como tal. `main.py` y `api/app.py` son los archivos que participan
en el arranque del servidor HTTP.

En `main.py` está el punto de entrada opcional para iniciar Uvicorn, un servidor
ASGI (Asynchronous Server Gateway Interface) que expone la aplicación FastAPI
para recibir tráfico HTTP.

En `api/app.py` se crea la instancia de FastAPI y se registran el middleware y
los routers. FastAPI genera la documentación OpenAPI a partir de las rutas y
schemas declarados.


### Dominio

Contiene modelos que representan datos del negocio, servicios que coordinan
casos de uso, errores de dominio y utilidades de seguridad. Las pruebas
unitarias de servicios usan repositorios fake en memoria.

### API

Expone las funcionalidades mediante HTTP.

**Módulos**
 * **routers:** reciben solicitudes, invocan servicios y traducen resultados o errores a respuestas HTTP.
 * **schemas:** definen los contratos de entrada y salida. Indican qué campos se reciben, cuáles son obligatorios, qué formato deben tener y qué datos se exponen.

    Los schemas controlan qué campos se reciben o se exponen. Por ejemplo,
    `OwnerResponseSchema` no incluye la contraseña. La aplicación debe seguir
    almacenando únicamente la contraseña hasheada, y el servicio es responsable
    de aplicar las reglas del dominio.

    Los schemas traducen entre el formato HTTP y los objetos que usa la
    aplicación. Sus validaciones de tipos y formatos no sustituyen las reglas
    de negocio.

    #### Flujo previsto para una solicitud y su respuesta

    ```
    HTTP Request
        ↓
    [ Schema (input) ]
        ↓
    [ API Route / serialización ]
        ↓
    [ Domain Service ]
        ↓
    [ Domain Model ]
        ↓
    [ API Route ]
        ↓
    [ Schema (output) ]
        ↓
    HTTP Response
    ```


### Infraestructura

Contiene detalles técnicos. En `infrastructure/db/` están el engine y la sesión
SQLAlchemy, los modelos ORM y los repositorios que implementan la persistencia.
Los repositorios traducen entre objetos de dominio y objetos ORM. La API aún no
inyecta estos repositorios de forma consistente; consulta
[Persistencia e infraestructura](./infrastructure/README.md) para más detalles.


## 🎯Variables de Entorno

Aprender sobre variables de entorno es muy importante, es de uso común en muchos proyectos.
Cada aplicación tiene su propia configuración la cual cambia dependiendo de dónde se ejecuta: tokens, contraseñas, claves de API. 

 - **¿Qué es una variable de entorno?**

Es un par *clave-valor* existente en el entorno del sistema operativo donde se ejecuta un proceso.

- **¿Por qué no hay que hardcodear la configuración del código?**

Tus credenciales van a quedar en el historial de git para siempre. Si tienes tu repositorio público, cualquiera puede tener acceso con tus credenciales. 
Si utilizas varios ambientes de desarrollo, sería un problema también porque cada ambiente requiere credenciales diferentes.

- **El archivo `.env`**

Este archivo normalmente se encuentra en la raiz de tu proyecto, solo localmente. La aplicación debe leerlo y cargar las variables. Nota el `.gitignore`, esto es muy importante para los desarrolladores, gracias a él, hay archivos que git va a omitir intencionalemte al momento de leer nuestros repositorios y precisamente es ley agregar `.env` al contenido de `.gitignore`.

Nota que aquí, yo dejo un archivo llamado `.env.template` notorio, visible a propósito, pero este no contiene secretos ni valores, solo tiene el nombres necesarios que usa el sistema. Si tu quieres logar ejecutar el código por ti mismo, lo primero que debes hacer es darle valores a las claves en este template.

- **Variables que usa YourSpace**

| Variable | Para qué se usa | Quién la lee |
|---|---|---|
| `DATABASE_URL` | Connection string **pooled** (con `-pooler` en el host). Conexiones de la API en ejecución. | `infrastructure/db/session.py` |
| `DATABASE_URL_UNPOOLED` | Connection string **directa**. Migraciones de Alembic. | `alembic/env.py` |

Ambas se leen a través de `infrastructure/config.py`, que además agrega el
driver (`postgresql+psycopg://`). Así toda la aplicación usa el mismo driver y
la URL se define en un único lugar.

- **¿Por qué dos URLs?** El *pooler* de Neon reutiliza conexiones y soporta muchas
  conexiones simultáneas, ideal para la API. Las migraciones necesitan una sesión
  completa con la base de datos, por lo que usan la conexión directa.


## ❓Q&A
**1. ¿Cómo inicia el servidor?**

Al ejecutar `python main.py`, se llama a `start()` y Uvicorn importa la instancia
FastAPI `app` desde `api/app.py`.

```
main.py
  ↓
función start()
  ↓
uvicorn.run("api.app:app")
  ↓
FastAPI app vive en app.py
```

**2. ¿Qué configura Uvicorn?**

Uvicorn es el servidor ASGI que ejecuta la aplicación. En `main.py`, `host`
define en qué interfaz de red escucha, `port` define el puerto y `reload=True`
reinicia el servidor cuando detecta cambios durante el desarrollo. La recarga
automática no está pensada para producción.

**3. ¿Dónde entra una solicitud HTTP?**

La instancia `app` de `api/app.py` es la entrada ASGI de las solicitudes HTTP y
registra middleware y routers. Los routers coordinan cada endpoint; los
servicios del dominio aplican las reglas de negocio.

**4. ¿Qué es un servicio de dominio?**

Un servicio coordina un caso de uso y aplica reglas que pueden requerir
consultar repositorios. Por ejemplo, `create_reservation` comprueba el intervalo,
busca el espacio, valida solapamientos y asistentes, y solicita guardar la
reserva. El servicio recibe el repositorio como dependencia, de modo que sus
pruebas unitarias pueden usar un fake en vez de conectarse a una base de datos.

**5. ¿Qué hace `__init__.py`?**
En este proyecto, marca paquetes de Python y también permite exponer nombres
para imports más sencillos. Python también admite paquetes de espacio de nombres
sin ese archivo, por lo que su presencia no es una regla universal.

**6. ¿Qué es FastAPI?**
Es un framework de Python para construir APIs HTTP. Usa tipos y decoradores
para declarar rutas y genera un esquema OpenAPI que puede mostrarse, por
ejemplo, en Swagger UI. Esta interfaz ayuda a explorar la API; no reemplaza
herramientas de pruebas como Postman.

**7. ¿Qué quiere decir que " los servicios usan operaciones de repositorio por convención"?***

Significa que los servicios asumen que el repositorio tendrá ciertos métodos, aunque todavía no existe una interfaz o contrato formal que los obligue.

**8. ¿Por qué hay dos connection strings de Neon?**

La pooled pasa por un *pooler* (PgBouncer) que reutiliza conexiones y se usa en
la API. La unpooled se conecta directamente a la base y se usa para migraciones.
Ver [Variables de Entorno](#variables-de-entorno).

**9. ¿Por qué psycopg 3 y no psycopg2?**

Neon recomienda psycopg 3, el driver actual de PostgreSQL para Python. Las URLs
de Neon empiezan con `postgresql://`, y SQLAlchemy interpreta ese prefijo como
psycopg2; por eso `infrastructure/config.py` lo cambia a `postgresql+psycopg://`
y se evita mezclar drivers en un mismo proyecto.

**10. ¿Qué hace Alembic y por qué no basta con crear las tablas a mano?**

Alembic versiona los cambios del esquema como archivos (`alembic/versions/`).
Cualquier persona o entorno puede reproducir la misma base de datos con
`alembic upgrade head`, y los cambios quedan en el historial de git. Los
`relationship()` de los modelos no afectan al esquema: Alembic solo observa
tablas, columnas, claves foráneas e índices.

---

## Flujos de casos de uso

Los flujos marcados como **implementado** recorren todas las capas hasta la base
de datos. Los demás describen el comportamiento previsto en los servicios.

### Registro de propietario — implementado

1. El schema de entrada valida los tipos y formatos del request.
2. El router construye el repositorio con la sesión de base de datos y llama al servicio.
3. El servicio comprueba si el email ya existe, genera el hash de contraseña,
   crea el objeto de dominio y pide al repositorio que lo guarde.
4. El repositorio traduce el objeto de dominio a un modelo ORM y lo persiste en Neon.
5. El schema de respuesta selecciona los campos que se devuelven; no incluye la
   contraseña ni el hash.
6. Si el email ya existe, la API responde `409 Conflict`.

### Inicio de sesión

1. El schema valida la forma de las credenciales.
2. El servicio busca el propietario por email y compara la contraseña con el
   hash guardado.
3. Si las credenciales no son válidas, el servicio comunica un error de dominio;
   el router lo convierte en una respuesta HTTP.


## Estado del desarrollo

Ha sido implementado el flujo completo del primer caso de uso, crear un owner.
Falta: 
- Ajustar pruebas unitarias existentes a los cambios realizados
- Definir todas las excepciones de dominio
- IMplementar JWT
- Seguir actualizando documentación a medida que avanzamos
- Nuevos Unit Test a medida que se establezcan más flujos

Fases Siguientes: 
- Fase 1: consolidar el flujo del owner (corta). Verificar el 409, escribir el test de mapeos y el de API, pasar el escaneo de Sonar y actualizar la documentación (más abajo).
- Fase 2: preparar el patrón antes de replicarlo. Los repositorios de space y reservation se escribirán copiando lo que hiciste con owner. Por eso conviene fijar primero el patrón correcto, antes de copiarlo tres veces:
1. El contrato de repositorio (Protocol) en domain/repositories/, junto a tus fakes.
api/dependencies.py para construir los repositorios.
2. Los manejadores globales de errores en la API: excepciones de dominio → códigos HTTP, y errores de base de datos → 503. 

Esta es también la mejor ocasión para completar las excepciones de dominio (tu primer pendiente), porque cada una tendrá un código HTTP asociado.

- Fase 3: JWT. Va antes que space y reservation porque esos flujos necesitan saber quién es el owner autenticado: un espacio pertenece al owner del token. Incluiría login real, una dependencia get_current_owner y rutas protegidas. La documentación reciente de FastAPI usa PyJWT (gratuita), y la clave secreta y el tiempo de expiración irían en config.py y .env.

- Fase 4: flujos de space y reservation. Aquí cabe tu pendiente de revisar los casos de uso: es más productivo revisarlos cuando los conectas al router y a la base de datos, porque ahí aparecen los fallos reales (solapamientos, capacidad, pertenencia).

- Fase 5: el agente. Al final, como práctica. Una buena base es que el agente use los mismos servicios o endpoints, con el owner autenticado, de modo que no tenga acceso a nada que el owner no pueda hacer por sí mismo. Lo diseñamos cuando llegue el momento.