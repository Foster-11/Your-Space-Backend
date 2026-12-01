# Crea el engine de SQLAlchemy usando la URL configurada en el entorno.
#infrastructure/db/session.py: Configura la sesión de SQLAlchemy con un pool de conexiones.

from sqlalchemy import create_engine
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker
import os

"""
Se necesita una forma de hablar con PostgreSQL, para eso existe este archivo
Proporciona sesión de SQLAlchemy para interactuar con la base de datos PostgreSQL. Cómo abrir y administrar conexiones de manera eficiente.
"""


load_dotenv() # Carga variables desde .env dentro del os.environ
DATABASE_URL = os.getenv("DATABASE_URL_UNPOOLED").replace(
    "postgresql://",
    "postgresql+psycopg://"
) # Toma la URL de la base de datos desde las variables de entorno


engine = create_engine( #Administra la conexión con PostgreSQL
   DATABASE_URL,
    pool_size=10,              # Máximo de conexiones reutilizables que conserva el pool.
    max_overflow=5,            # Conexiones temporales adicionales cuando el pool está ocupado.
    pool_timeout=30,            # Máximo de segundos de espera por una conexión disponible.
    pool_recycle=1800,          # Reemplaza una conexión al volver a usarla si supera esta antigüedad.
    pool_pre_ping=True,        # Comprueba la conexión al tomarla del pool.
    echo=False                 # Si es True, registra las consultas SQL para depuración.
)

SessionLocal = sessionmaker(# Deja preparada una sesión que luego será usada en otro momento, cuando el sistema necesite interactuar con la base de datos.
    bind=engine,
    autoflush=False,
    autocommit=False,
)


"""
Cuando esta funcion es invocada, inicia la sesión que se usará para interactuar con la base de datos y la cierra automáticamente al finalizar.
"""
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()