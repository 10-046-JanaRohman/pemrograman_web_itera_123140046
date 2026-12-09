from datetime import date

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config

from ..models import Mahasiswa


REQUIRED_FIELDS = ("nim", "nama", "jurusan")
WRITABLE_FIELDS = (*REQUIRED_FIELDS, "tanggal_lahir", "alamat")


def _parse_id(request):
    try:
        return int(request.matchdict["id"])
    except (KeyError, TypeError, ValueError):
        raise HTTPBadRequest(json_body={"error": "ID mahasiswa harus berupa angka."})


def _parse_payload(request, partial=False):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json_body={"error": "Payload harus berupa JSON valid."})

    if not isinstance(payload, dict):
        raise HTTPBadRequest(json_body={"error": "Payload JSON harus berupa objek."})

    if not partial:
        for field in REQUIRED_FIELDS:
            if not str(payload.get(field, "")).strip():
                raise HTTPBadRequest(json_body={"error": f"Field {field} wajib diisi."})
    elif not any(field in payload for field in WRITABLE_FIELDS):
        raise HTTPBadRequest(json_body={"error": "Tidak ada data mahasiswa untuk diperbarui."})

    cleaned = {}
    for field in ("nim", "nama", "jurusan", "alamat"):
        if field in payload:
            value = payload[field]
            if field != "alamat" and not str(value).strip():
                raise HTTPBadRequest(json_body={"error": f"Field {field} tidak boleh kosong."})
            cleaned[field] = str(value).strip() if value is not None else None

    if "tanggal_lahir" in payload:
        value = payload["tanggal_lahir"]
        if value in (None, ""):
            cleaned["tanggal_lahir"] = None
        else:
            try:
                cleaned["tanggal_lahir"] = date.fromisoformat(str(value))
            except ValueError:
                raise HTTPBadRequest(
                    json_body={"error": "tanggal_lahir harus berformat YYYY-MM-DD."}
                )
    return cleaned


def _find_mahasiswa(request, mahasiswa_id):
    mahasiswa = request.dbsession.get(Mahasiswa, mahasiswa_id)
    if mahasiswa is None:
        raise HTTPNotFound(
            json_body={"error": f"Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan."}
        )
    return mahasiswa


@view_config(route_name="mahasiswa_list", renderer="json")
def mahasiswa_list(request):
    """Mengembalikan seluruh mahasiswa secara terurut."""
    data = request.dbsession.query(Mahasiswa).order_by(Mahasiswa.id).all()
    return {"mahasiswas": [mahasiswa.to_dict() for mahasiswa in data]}


@view_config(route_name="mahasiswa_detail", renderer="json")
def mahasiswa_detail(request):
    """Mengembalikan satu mahasiswa berdasarkan ID."""
    return {"mahasiswa": _find_mahasiswa(request, _parse_id(request)).to_dict()}


@view_config(route_name="mahasiswa_add", renderer="json")
def mahasiswa_add(request):
    """Menambahkan mahasiswa baru setelah validasi payload."""
    payload = _parse_payload(request)
    if request.dbsession.query(Mahasiswa).filter_by(nim=payload["nim"]).first():
        raise HTTPBadRequest(json_body={"error": "NIM sudah terdaftar."})

    mahasiswa = Mahasiswa(**payload)
    request.dbsession.add(mahasiswa)
    request.dbsession.flush()
    return {"success": True, "mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_update", renderer="json")
def mahasiswa_update(request):
    """Memperbarui atribut mahasiswa yang dikirimkan pada payload."""
    mahasiswa = _find_mahasiswa(request, _parse_id(request))
    payload = _parse_payload(request, partial=True)
    new_nim = payload.get("nim")
    if new_nim and new_nim != mahasiswa.nim:
        duplicate = request.dbsession.query(Mahasiswa).filter_by(nim=new_nim).first()
        if duplicate:
            raise HTTPBadRequest(json_body={"error": "NIM sudah terdaftar."})

    for field, value in payload.items():
        setattr(mahasiswa, field, value)
    request.dbsession.flush()
    return {"success": True, "mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_delete", renderer="json")
def mahasiswa_delete(request):
    """Menghapus mahasiswa berdasarkan ID."""
    mahasiswa_id = _parse_id(request)
    request.dbsession.delete(_find_mahasiswa(request, mahasiswa_id))
    return {"success": True, "message": f"Mahasiswa ID {mahasiswa_id} berhasil dihapus."}

