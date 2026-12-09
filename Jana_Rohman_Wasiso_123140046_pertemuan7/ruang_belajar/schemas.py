from marshmallow import Schema, ValidationError, fields, validate


class CategorySchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    description = fields.Str(allow_none=True)


class ResourceSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True, validate=validate.Length(min=1, max=150))
    url = fields.Url(required=True)
    notes = fields.Str(allow_none=True)
    category_id = fields.Int(required=True, validate=validate.Range(min=1))


def load_payload(schema, request, partial=False):
    """Validate a JSON object without allowing unknown or empty updates."""
    try:
        payload = request.json_body
    except ValueError as error:
        raise ValidationError({"json": ["JSON tidak valid."]}) from error
    if not isinstance(payload, dict):
        raise ValidationError({"json": ["Payload harus berupa objek."]})
    result = schema.load(payload, partial=partial)
    if partial and not result:
        raise ValidationError({"json": ["Tidak ada perubahan yang dikirim."]})
    for key in ("name", "title"):
        if key in result and not result[key].strip():
            raise ValidationError({key: ["Tidak boleh kosong."]})
    return result

