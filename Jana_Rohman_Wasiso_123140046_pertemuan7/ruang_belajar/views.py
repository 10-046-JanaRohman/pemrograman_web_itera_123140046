from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from .models import Category, Resource
from .schemas import CategorySchema, ResourceSchema, load_payload
from . import services


def _id(request):
    try:
        number = int(request.matchdict["id"])
        if number > 0:
            return number
    except ValueError:
        pass
    raise HTTPBadRequest(json_body={"error": "ID harus bilangan bulat positif."})


def _execute(action):
    try:
        return action()
    except ValidationError as error:
        raise HTTPBadRequest(json_body={"errors": error.messages}) from error
    except services.Missing as error:
        raise HTTPNotFound(json_body={"error": str(error)}) from error
    except services.Conflict as error:
        raise HTTPConflict(json_body={"error": str(error)}) from error


def _list(request, model, schema):
    return {"items": schema.dump(services.list_items(request.dbsession, model), many=True)}


def _detail(request, model, schema):
    return _execute(lambda: schema.dump(services.get_item(request.dbsession, model, _id(request))))


def _create(request, model, schema):
    def action():
        values = load_payload(schema, request)
        item = services.create_item(request.dbsession, model, values)
        request.response.status_code = 201
        return schema.dump(item)

    return _execute(action)


def _update(request, model, schema):
    def action():
        values = load_payload(schema, request, partial=True)
        item = services.update_item(request.dbsession, model, _id(request), values)
        return schema.dump(item)

    return _execute(action)


def _delete(request, model):
    _execute(lambda: services.delete_item(request.dbsession, model, _id(request)))
    return Response(status=204)


@view_config(route_name="categories", request_method="GET", renderer="json")
def categories(request):
    return _list(request, Category, CategorySchema())


@view_config(route_name="categories", request_method="POST", renderer="json")
def create_category(request):
    return _create(request, Category, CategorySchema())


@view_config(route_name="category", request_method="GET", renderer="json")
def category(request):
    return _detail(request, Category, CategorySchema())


@view_config(route_name="category", request_method="PUT", renderer="json")
def update_category(request):
    return _update(request, Category, CategorySchema())


@view_config(route_name="category", request_method="DELETE")
def delete_category(request):
    return _delete(request, Category)


@view_config(route_name="resources", request_method="GET", renderer="json")
def resources(request):
    return _list(request, Resource, ResourceSchema())


@view_config(route_name="resources", request_method="POST", renderer="json")
def create_resource(request):
    return _create(request, Resource, ResourceSchema())


@view_config(route_name="resource", request_method="GET", renderer="json")
def resource(request):
    return _detail(request, Resource, ResourceSchema())


@view_config(route_name="resource", request_method="PUT", renderer="json")
def update_resource(request):
    return _update(request, Resource, ResourceSchema())


@view_config(route_name="resource", request_method="DELETE")
def delete_resource(request):
    return _delete(request, Resource)

