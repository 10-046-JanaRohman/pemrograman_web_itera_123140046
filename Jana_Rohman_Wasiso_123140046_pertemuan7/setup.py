from setuptools import find_packages, setup


setup(
    name="ruang-belajar-api",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pyramid>=2,<3", "pyramid_tm>=2.5", "zope.sqlalchemy>=3",
        "SQLAlchemy>=2", "alembic>=1.13", "marshmallow>=3,<5",
        "psycopg2-binary>=2.9", "waitress>=3", "python-dotenv>=1",
    ],
    extras_require={"testing": ["pytest>=8", "webtest>=3"]},
    entry_points={"paste.app_factory": ["main = ruang_belajar:main"]},
)

