from sqlalchemy import engine_from_config
from sqlalchemy.orm import configure_mappers, sessionmaker
import zope.sqlalchemy

from .mahasiswa import Mahasiswa
from .matakuliah import Matakuliah

configure_mappers()

__all__ = ["Mahasiswa", "Matakuliah"]


def get_engine(settings, prefix="sqlalchemy."):
    """Membuat SQLAlchemy engine dari konfigurasi Pyramid."""
    return engine_from_config(settings, prefix)


def get_session_factory(engine):
    """Membuat factory session yang terikat pada engine database."""
    return sessionmaker(bind=engine)


def get_tm_session(session_factory, transaction_manager):
    """Menyediakan session yang dikelola otomatis oleh transaction manager."""
    dbsession = session_factory()
    zope.sqlalchemy.register(dbsession, transaction_manager=transaction_manager)
    return dbsession


def includeme(config):
    """Mendaftarkan ``request.dbsession`` pada setiap request aplikasi."""
    settings = config.get_settings()
    settings["tm.manager_hook"] = "pyramid_tm.explicit_manager"
    session_factory = get_session_factory(get_engine(settings))
    config.registry["dbsession_factory"] = session_factory
    config.add_request_method(
        lambda request: get_tm_session(session_factory, request.tm),
        "dbsession",
        reify=True,
    )

