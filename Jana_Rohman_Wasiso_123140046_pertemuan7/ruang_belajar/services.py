from sqlalchemy import select

from .models import Category, Resource


class Missing(Exception):
    """Requested object does not exist."""


class Conflict(Exception):
    """A uniqueness or relationship rule was violated."""


def list_items(session, model):
    return session.scalars(select(model).order_by(model.id)).all()


def get_item(session, model, item_id):
    item = session.get(model, item_id)
    if item is None:
        raise Missing(f"{model.__name__} ID {item_id} tidak ditemukan.")
    return item


def _check_unique(session, model, values, item_id=None):
    if model is Category:
        query = select(Category).where(Category.name == values["name"])
    else:
        query = select(Resource).where(
            Resource.title == values["title"],
            Resource.category_id == values["category_id"],
        )
    existing = session.scalar(query)
    if existing and existing.id != item_id:
        raise Conflict("Nama atau judul pada kategori tersebut sudah digunakan.")


def create_item(session, model, values):
    if model is Resource:
        get_item(session, Category, values["category_id"])
    _check_unique(session, model, values)
    item = model(**values)
    session.add(item)
    session.flush()
    return item


def update_item(session, model, item_id, values):
    item = get_item(session, model, item_id)
    effective = {key: getattr(item, key) for key in (
        ("name",) if model is Category else ("title", "category_id")
    )}
    effective.update(values)
    if model is Resource:
        get_item(session, Category, effective["category_id"])
    _check_unique(session, model, effective, item_id)
    for key, value in values.items():
        setattr(item, key, value)
    session.flush()
    return item


def delete_item(session, model, item_id):
    item = get_item(session, model, item_id)
    if model is Category and item.resources:
        raise Conflict("Kategori masih memiliki bahan belajar.")
    session.delete(item)
    session.flush()

