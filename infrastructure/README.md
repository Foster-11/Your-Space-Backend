# Persistencia e infraestructura

La infraestructura conecta la aplicación con recursos técnicos externos. En
este proyecto, `infrastructure/db/` contiene la configuración de SQLAlchemy, los
modelos ORM y los repositorios que consultan o modifican la base de datos.

## Tres representaciones, tres responsabilidades

- **Schema de API:** describe los datos que una solicitud puede enviar o que
  una respuesta puede mostrar. Por ejemplo, la solicitud para crear un
  propietario recibe una contraseña sin procesar; la respuesta no la expone.
- **Modelo de dominio:** representa información y conceptos que usan las reglas
  del negocio. Los servicios trabajan con estos objetos, no con tablas.
- **Modelo ORM:** describe cómo se guardan esos datos en tablas con SQLAlchemy:
  columnas, claves primarias y foráneas, restricciones y relaciones.

No es necesario que las tres representaciones tengan los mismos campos. Cada
una debe incluir lo necesario para su responsabilidad y conservar el significado
de los datos cuando la aplicación los transforma.

`infrastructure/db/base.py` define la clase declarativa `Base`. SQLAlchemy usa
su metadata para registrar los modelos ORM.

## Repositorios y conversión

Un repositorio adapta las operaciones que necesita un servicio a consultas de
persistencia. Por ejemplo, el servicio de reservas solicita comprobar si hay
solapamiento y guardar una reserva. El repositorio SQLAlchemy consulta el modelo
ORM, ejecuta las operaciones con una `Session` y convierte los resultados ORM
en objetos de dominio.

Los repositorios fake de `domain/repositories/fakes.py` realizan operaciones
similares en memoria. ***Sirven para probar el comportamiento de los servicios sin
una base de datos***; no reemplazan las pruebas de integración del repositorio real.
Actualmente, los servicios usan operaciones de repositorio por convención; aún
no hay un `Protocol` o una interfaz formal que las declare.

SQLAlchemy ofrece expresiones para construir consultas sin concatenar cadenas
SQL manualmente. Por ejemplo, `select(...)` representa una consulta que
SQLAlchemy compila al dialecto de la base de datos configurada. Esto no limita
el uso de consultas complejas: pueden expresarse con las herramientas de
SQLAlchemy cuando el caso lo requiera.

## Cómo crear y cambiar las tablas

Las clases ORM describen el mapeo esperado por la aplicación, pero no actualizan
automáticamente un esquema existente. Para administrar cambios de esquema de
forma repetible, se recomienda usar **Alembic**:

1. Cambiar los modelos ORM.
2. Generar y revisar una migración.
3. Aplicar esa migración al entorno de desarrollo o despliegue.

Una migración es un cambio versionado de la estructura de la base de datos.
Permite aplicar los mismos cambios en distintos entornos y deja un historial de
cómo evolucionaron las tablas.

`Base.metadata.create_all()` puede ser útil para preparar una base vacía en una
prueba o prototipo, pero solo crea las tablas que faltan. No modifica tablas
existentes ni sustituye las migraciones. No se recomienda usarlo al arrancar la
aplicación para gestionar el esquema de Neon o de producción.

## Pruebas y transacciones

Las pruebas unitarias de servicios deben usar repositorios fake. ***Las pruebas de
integración*** deben verificar que los repositorios SQLAlchemy traduzcan y
persistan correctamente los datos, ***usando una base de pruebas separada de los
datos reales.***


## ALEMBIC 
La razón por la que consideré alembic es porque vamos a explorar algo muy importante que veremos en entorno de trabajo: Infraestructura escalable. Claramente de una manera muy sencilla y básica, como saben, nos interesa explorar estas dinámicas de una manera sencilla para que nos sea fácil digerir la información nueva de aprendizaje.

Actualmente pensamos de una manera nuestra estructura de datos, pero si queremos empezar a volver más complejo y completo nuestro sistema, ¿cómo vamos a modificar las estructuras de datos cuando se llegue el momento de crecer?

También hay que considerar que cuando el sistema está registrando información nueva, hay que actualizar nuestra base de datos constantemente con cada operacion de persistencia que ejecute el sistema. Este también es el principal motivo por el que lo vamos a usar. 


## Migraciones con Alembic

```bash
alembic current                                   # revisión aplicada en la base
alembic revision --autogenerate -m "descripción"  # genera una migración desde los modelos
alembic upgrade head                              # aplica las migraciones pendientes
alembic check                                     # verifica que modelos y base coincidan
```

Buenas prácticas:
- **Revisa cada migración generada** antes de aplicarla.
- Si agregas un modelo, impórtalo en `infrastructure/db/models/__init__.py`; si no,
  Alembic no lo ve y genera una migración vacía.
- Las migraciones ya aplicadas no se borran: los cambios nuevos van en una migración nueva.
- `autogenerate` exige que la base esté en el último *head*; si hay una migración
  pendiente, falla con `Target database is not up to date` (ver Troubleshooting).



## Troubleshooting

### TS-INFRA-001: `getaddrinfo failed` al conectar con Neon (Windows)

**Síntoma:** `psycopg.OperationalError: failed to resolve host '...neon.tech': [Errno 11001] getaddrinfo failed`.
Es intermitente: a veces la conexión funciona y a veces no.

**Diagnóstico:** El error ocurre antes de enviar credenciales, por lo que no es de
autenticación ni de pooled/unpooled. `nslookup <host>` puede resolver bien mientras
Python falla. En un caso, `Resolve-DnsName` respondió "Se ha rechazado la operación DNS"
(REFUSED) con la caché DNS vacía, lo que apunta al servidor DNS y no a la caché.

**Causa:** No confirmada. Hipótesis principal: el servidor DNS del router rechaza
consultas de forma intermitente.

**Solución temporal:** limpiar la caché DNS de Windows como administrador.
- PowerShell / CMD: `ipconfig /flushdns`
- Git Bash: `ipconfig //flushdns` (con un solo `/`, Git Bash lo interpreta como una ruta)

**Si persiste:** configurar un DNS público (por ejemplo, `1.1.1.1` y `8.8.8.8`) en el adaptador de red.

### TS-INFRA-002: `No module named 'psycopg2'`

**Causa:** Las URLs de Neon empiezan con `postgresql://`, que SQLAlchemy asocia a psycopg2.
**Solución:** instalar `psycopg[binary]` y usar `postgresql+psycopg://`. Este proyecto lo
hace en `infrastructure/config.py`; todo código nuevo debe leer la URL desde ahí.

### TS-INFRA-003: `Target database is not up to date`

**Causa:** existe una migración en `alembic/versions/` que la base aún no aplicó
(por ejemplo, tras borrar las tablas a mano).
**Solución:** `alembic heads`, `alembic current` y luego `alembic upgrade head`.

### TS-INFRA-004: `expression 'X' failed to locate a name` (SQLAlchemy)

**Síntoma:** `InvalidRequestError` en la primera consulta ORM; la API arranca bien.
**Causa:** el texto dentro de `relationship("X")` no coincide con el nombre de ninguna
clase mapeada, o el módulo de esa clase no se importó. SQLAlchemy resuelve las
relaciones al primer uso, y Alembic no las valida.
**Solución:** usar el nombre exacto de la clase (por ejemplo, `"OwnerInfrastructureModel"`)
e importar todos los modelos en `infrastructure/db/models/__init__.py`.