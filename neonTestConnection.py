# Este archivo tiene el propósito de probar la conexión a la base de datos Neon usando SQLAlchemy y dotenv.
# Para probarlo es muy sencillo: utiliza una terminal donde tengas activo el ambiente virtual
# y ejecuta el archivo con: python neonTestConnection.py
# Asegúrate de tener DATABASE_URL configurada en el entorno o en un archivo .env.
# La salida incluye la versión de PostgreSQL del servidor al que se conectó.


# neonTestConnection.py
from sqlalchemy import create_engine, text
from infrastructure.config import settings

for name, url in {
    "pooled": settings.sqlalchemy_url,
    "unpooled": settings.sqlalchemy_url_unpooled,
}.items():
    engine = create_engine(url)
    with engine.connect() as connection:
        version = connection.execute(text("SELECT version();")).scalar()
        print(f"[{name}] OK -> {version}")