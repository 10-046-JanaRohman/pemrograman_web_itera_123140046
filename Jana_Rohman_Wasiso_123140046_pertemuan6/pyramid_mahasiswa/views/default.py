from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home_view(request):
    """Menampilkan informasi singkat endpoint yang tersedia."""
    return {
        "message": "RESTful API Manajemen Mahasiswa dan Matakuliah aktif.",
        "endpoints": ["/api/mahasiswa", "/api/matakuliah"],
    }

