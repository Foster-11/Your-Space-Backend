# Crea el engine de SQLAlchemy usando la URL configurada en el entorno.
#infrastructure/db/session.py: Configura la sesión de SQLAlchemy con un pool de conexiones.

"""
Se necesita una forma de hablar con PostgreSQL, para eso existe este archivo
Proporciona sesión de SQLAlchemy para interactuar con la base de datos PostgreSQL. Cómo abrir y administrar conexiones de manera eficiente.
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from infrastructure.config import settings

engine = create_engine(
    settings.sqlalchemy_url,   # pooled: runtime de la aplicación
    pool_size=5,
    max_overflow=5,
    pool_timeout=30,
    pool_recycle=1800,
    pool_pre_ping=True,        # Neon puede suspender el compute y cortar conexiones inactivas
    echo=False,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

"""
Cuando esta funcion es invocada, inicia la sesión que se usará para interactuar con la base de datos y la cierra automáticamente al finalizar.
"""
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

