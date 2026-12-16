# infrastructure/config.py
"""
Decidí que sería mejor centralizar la configuración que utilizamos constantemente en un solo archivo, para que sea más fácil de mantener y modificar.
Este archivo define la clase Settings que utiliza Pydantic para manejar la configuración de la aplicación.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str                # pooled: la app en runtime
    database_url_unpooled: str       # unpooled: migraciones con Alembic

    @staticmethod
    def _with_driver(url: str) -> str:
        return url.replace("postgresql://", "postgresql+psycopg://", 1)

    @property
    def sqlalchemy_url(self) -> str:
        return self._with_driver(self.database_url)

    @property
    def sqlalchemy_url_unpooled(self) -> str:
        return self._with_driver(self.database_url_unpooled)


settings = Settings()

