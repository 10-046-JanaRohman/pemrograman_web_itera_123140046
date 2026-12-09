import argparse
import sys
from datetime import date

from pyramid.paster import bootstrap, setup_logging

from ..models import Mahasiswa, Matakuliah


def add_if_missing(dbsession, model, field, value, **attributes):
    """Menambahkan data seeding hanya jika nilai uniknya belum tersimpan."""
    if dbsession.query(model).filter(getattr(model, field) == value).first() is None:
        dbsession.add(model(**attributes))


def setup_models(dbsession):
    """Memasukkan data awal mahasiswa dan mata kuliah secara idempoten."""
    add_if_missing(
        dbsession,
        Mahasiswa,
        "nim",
        "123140046",
        nim="123140046",
        nama="Jana Rohman Wasiso",
        jurusan="Teknik Informatika",
        tanggal_lahir=date(2005, 1, 1),
        alamat="Lampung Selatan",
    )
    add_if_missing(
        dbsession,
        Mahasiswa,
        "nim",
        "123140114",
        nim="123140114",
        nama="Aditya Hot Martua Sihite",
        jurusan="Teknik Informatika",
        tanggal_lahir=date(2005, 2, 14),
        alamat="Bandar Lampung",
    )
    add_if_missing(
        dbsession,
        Mahasiswa,
        "nim",
        "123140183",
        nim="123140183",
        nama="Adelia Ramadani",
        jurusan="Teknik Informatika",
        tanggal_lahir=date(2005, 3, 18),
        alamat="Lampung",
    )

    add_if_missing(
        dbsession,
        Matakuliah,
        "kode_mk",
        "IF2110",
        kode_mk="IF2110",
        nama_mk="Pemrograman Web",
        sks=3,
        semester=3,
    )
    add_if_missing(
        dbsession,
        Matakuliah,
        "kode_mk",
        "IF3140",
        kode_mk="IF3140",
        nama_mk="Basis Data",
        sks=3,
        semester=3,
    )
    add_if_missing(
        dbsession,
        Matakuliah,
        "kode_mk",
        "IF3210",
        kode_mk="IF3210",
        nama_mk="Algoritma dan Struktur Data",
        sks=4,
        semester=2,
    )


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Mengisi data awal aplikasi Pyramid.")
    parser.add_argument("config_uri", help="Path konfigurasi, misalnya development.ini")
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    """Bootstrap Pyramid lalu menjalankan seeding dalam transaksi."""
    args = parse_args(argv)
    setup_logging(args.config_uri)
    environment = bootstrap(args.config_uri)
    with environment["request"].tm:
        setup_models(environment["request"].dbsession)
    print("Seeding mahasiswa dan matakuliah selesai.")


if __name__ == "__main__":
    main()

