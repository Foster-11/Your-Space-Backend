# tests/unit/test_orm_mappers.py
from sqlalchemy.orm import configure_mappers

from infrastructure.db import models  # noqa: F401  (registra todos los modelos)


def test_orm_relationships_resolve():
    """Falla si algún relationship() apunta a una clase que no existe."""
    configure_mappers()