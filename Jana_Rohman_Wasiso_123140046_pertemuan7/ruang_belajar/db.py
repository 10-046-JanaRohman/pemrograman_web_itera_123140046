import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import zope.sqlalchemy


class Base(DeclarativeBase):
    """Shared ORM metadata."""


def includeme(config):
    """Attach a transaction-managed database session to each request."""
    url = os.getenv("DATABASE_URL") or config.get_settings()["sqlalchemy.url"]
    factory = sessionmaker(bind=create_engine(url))

    def get_session(request):
        session = factory()
        zope.sqlalchemy.register(session, transaction_manager=request.tm)
        return session

    config.add_request_method(get_session, "dbsession", reify=True)

