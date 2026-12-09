from logging.config import fileConfig

from alembic import context
from pyramid.paster import get_appsettings
from sqlalchemy import engine_from_config, pool

from pyramid_mahasiswa.models import Mahasiswa, Matakuliah
from pyramid_mahasiswa.models.meta import Base


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

settings = get_appsettings(config.config_file_name)
config.set_main_option("sqlalchemy.url", settings["sqlalchemy.url"])
target_metadata = Base.metadata


def run_migrations_offline():
    """Menjalankan migrasi tanpa koneksi langsung ke database."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Menjalankan migrasi menggunakan koneksi engine SQLAlchemy."""
    section = config.get_section(config.config_ini_section) or {}
    section["sqlalchemy.url"] = config.get_main_option("sqlalchemy.url")
    connectable = engine_from_config(
        section,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

