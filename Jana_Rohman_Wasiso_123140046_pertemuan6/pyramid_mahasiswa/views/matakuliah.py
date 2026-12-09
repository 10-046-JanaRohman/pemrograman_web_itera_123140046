from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config

from ..models import Matakuliah


REQUIRED_FIELDS = ("kode_mk", "nama_mk", "sks", "semester")


def _parse_id(request):
    try:
        return int(request.matchdict["id"])
    except (KeyError, TypeError, ValueError):
        raise HTTPBadRequest(json_body={"error": "ID matakuliah harus berupa angka."})


def _positive_integer(value, field):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise HTTPBadRequest(json_body={"error": f"Field {field} harus berupa bilangan bulat."})
    if number <= 0:
        raise HTTPBadRequest(json_body={"error": f"Field {field} harus lebih dari nol."})
    return number


def _parse_payload(request, partial=False):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json_body={"error": "Payload harus berupa JSON valid."})

    if not isinstance(payload, dict):
        raise HTTPBadRequest(json_body={"error": "Payload JSON harus berupa objek."})

    if not partial:
        for field in REQUIRED_FIELDS:
            if field not in payload or payload[field] in (None, ""):
                raise HTTPBadRequest(json_body={"error": f"Field {field} wajib diisi."})
    elif not any(field in payload for field in REQUIRED_FIELDS):
        raise HTTPBadRequest(json_body={"error": "Tidak ada data matakuliah untuk diperbarui."})

    cleaned = {}
    for field in ("kode_mk", "nama_mk"):
        if field in payload:
            value = str(payload[field]).strip()
            if not value:
                raise HTTPBadRequest(json_body={"error": f"Field {field} tidak boleh kosong."})
            cleaned[field] = value
    for field in ("sks", "semester"):
        if field in payload:
            cleaned[field] = _positive_integer(payload[field], field)
    return cleaned


def _find_matakuliah(request, matakuliah_id):
    matakuliah = request.dbsession.get(Matakuliah, matakuliah_id)
    if matakuliah is None:
        raise HTTPNotFound(
            json_body={"error": f"Matakuliah dengan ID {matakuliah_id} tidak ditemukan."}
        )
    return matakuliah


@view_config(route_name="matakuliah_list", renderer="json")
def matakuliah_list(request):
    """Mengembalikan seluruh mata kuliah secara terurut."""
    data = request.dbsession.query(Matakuliah).order_by(Matakuliah.id).all()
    return {"matakuliahs": [matakuliah.to_dict() for matakuliah in data]}


@view_config(route_name="matakuliah_detail", renderer="json")
def matakuliah_detail(request):
    """Mengembalikan satu mata kuliah berdasarkan ID."""
    return {"matakuliah": _find_matakuliah(request, _parse_id(request)).to_dict()}


@view_config(route_name="matakuliah_add", renderer="json")
def matakuliah_add(request):
    """Menambahkan mata kuliah baru setelah validasi payload."""
    payload = _parse_payload(request)
    if request.dbsession.query(Matakuliah).filter_by(kode_mk=payload["kode_mk"]).first():
        raise HTTPBadRequest(json_body={"error": "Kode mata kuliah sudah terdaftar."})

    matakuliah = Matakuliah(**payload)
    request.dbsession.add(matakuliah)
    request.dbsession.flush()
    return {"success": True, "matakuliah": matakuliah.to_dict()}


@view_config(route_name="matakuliah_update", renderer="json")
def matakuliah_update(request):
    """Memperbarui atribut mata kuliah yang dikirimkan pada payload."""
    matakuliah = _find_matakuliah(request, _parse_id(request))
    payload = _parse_payload(request, partial=True)
    new_code = payload.get("kode_mk")
    if new_code and new_code != matakuliah.kode_mk:
        duplicate = request.dbsession.query(Matakuliah).filter_by(kode_mk=new_code).first()
        if duplicate:
            raise HTTPBadRequest(json_body={"error": "Kode mata kuliah sudah terdaftar."})

    for field, value in payload.items():
        setattr(matakuliah, field, value)
    request.dbsession.flush()
    return {"success": True, "matakuliah": matakuliah.to_dict()}


@view_config(route_name="matakuliah_delete", renderer="json")
def matakuliah_delete(request):
    """Menghapus mata kuliah berdasarkan ID."""
    matakuliah_id = _parse_id(request)
    request.dbsession.delete(_find_matakuliah(request, matakuliah_id))
    return {
        "success": True,
        "message": f"Matakuliah ID {matakuliah_id} berhasil dihapus.",
    }

