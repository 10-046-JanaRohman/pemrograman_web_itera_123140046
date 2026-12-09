from dotenv import load_dotenv
from pyramid.config import Configurator

from .db import includeme as include_db


def main(global_config, **settings):
    """WSGI application factory."""
    load_dotenv()
    with Configurator(settings=settings) as config:
        config.include("pyramid_tm")
        include_db(config)
        config.add_route("categories", "/api/v1/categories")
        config.add_route("category", "/api/v1/categories/{id}")
        config.add_route("resources", "/api/v1/resources")
        config.add_route("resource", "/api/v1/resources/{id}")
        config.scan(".views")
        return config.make_wsgi_app()

