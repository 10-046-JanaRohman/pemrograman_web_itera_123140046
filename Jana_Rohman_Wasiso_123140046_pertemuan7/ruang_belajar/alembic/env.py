import os
from logging.config import fileConfig

from alembic import context
from dotenv import load_dotenv
from sqlalchemy import create_engine, pool

from ruang_belajar.db import Base
from ruang_belajar import models


config = context.config
fileConfig(config.config_file_name)
load_dotenv()
url = os.getenv("DATABASE_URL") or config.get_section("app:main")["sqlalchemy.url"]


def run_migrations_offline():
    context.configure(
        url=url, target_metadata=Base.metadata, literal_binds=True,
        version_table="alembic_version_p7",
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    with create_engine(url, poolclass=pool.NullPool).connect() as connection:
        context.configure(
            connection=connection, target_metadata=Base.metadata,
            version_table="alembic_version_p7",
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

