import pytest
from sqlalchemy import create_engine
from webtest import TestApp

from ruang_belajar import main
from ruang_belajar.db import Base
from ruang_belajar import models


@pytest.fixture
def app(tmp_path, monkeypatch):
    url = f"sqlite:///{tmp_path / 'test.sqlite'}"
    monkeypatch.setenv("DATABASE_URL", url)
    engine = create_engine(url)
    Base.metadata.create_all(engine)
    client = TestApp(main({}, **{"sqlalchemy.url": url}))
    yield client
    engine.dispose()


def test_category_crud(app):
    created = app.post_json("/api/v1/categories", {"name": "Basis Data"}, status=201).json
    category_id = created["id"]
    assert app.get("/api/v1/categories").json["items"][0]["name"] == "Basis Data"
    assert app.get(f"/api/v1/categories/{category_id}").json["name"] == "Basis Data"
    assert app.put_json(f"/api/v1/categories/{category_id}", {"name": "Database"}).json["name"] == "Database"
    app.delete(f"/api/v1/categories/{category_id}", status=204)
    app.get(f"/api/v1/categories/{category_id}", status=404)


def test_resource_crud_and_validation(app):
    category_id = app.post_json("/api/v1/categories", {"name": "PAW"}, status=201).json["id"]
    app.post_json("/api/v1/resources", {"title": "Modul"}, status=400)
    created = app.post_json("/api/v1/resources", {
        "title": "Modul Pyramid", "url": "https://example.com/modul", "category_id": category_id,
    }, status=201).json
    resource_id = created["id"]
    assert app.get("/api/v1/resources").json["items"][0]["category_id"] == category_id
    assert app.get(f"/api/v1/resources/{resource_id}").json["title"] == "Modul Pyramid"
    app.post_json("/api/v1/resources", {
        "title": "Modul Pyramid", "url": "https://example.com/modul", "category_id": category_id,
    }, status=409)
    app.delete(f"/api/v1/categories/{category_id}", status=409)
    assert app.put_json(f"/api/v1/resources/{resource_id}", {"title": "Panduan PAW"}).json["title"] == "Panduan PAW"
    app.delete(f"/api/v1/resources/{resource_id}", status=204)
    app.get(f"/api/v1/resources/{resource_id}", status=404)

