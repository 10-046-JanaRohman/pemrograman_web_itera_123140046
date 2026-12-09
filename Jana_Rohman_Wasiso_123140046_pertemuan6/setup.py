from setuptools import find_packages, setup


requires = [
    "pyramid>=2.0,<3.0",
    "pyramid_tm>=2.5",
    "zope.sqlalchemy>=3.1",
    "SQLAlchemy>=2.0",
    "alembic>=1.13",
    "psycopg2-binary>=2.9",
    "waitress>=3.0",
]


setup(
    name="pyramid-mahasiswa",
    version="1.0.0",
    description="RESTful API Mahasiswa dan Matakuliah untuk Praktikum PAW",
    packages=find_packages(),
    include_package_data=True,
    install_requires=requires,
    entry_points={
        "paste.app_factory": ["main = pyramid_mahasiswa:main"],
        "console_scripts": [
            "initialize_pyramid_mahasiswa = "
            "pyramid_mahasiswa.scripts.initialize_db:main",
        ],
    },
)

