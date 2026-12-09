# Praktikum Pertemuan 6 — Pyramid Framework

## Identitas

| Keterangan | Data |
| --- | --- |
| Nama | Jana Rohman Wasiso |
| NIM | 123140046 |
| Kelas Praktikum | PAW RB |

## Deskripsi

Proyek ini adalah RESTful API Pyramid berbasis PostgreSQL untuk mengelola data
**Mahasiswa** dan **Matakuliah**. Aplikasi menerapkan SQLAlchemy ORM, Alembic
migration, URL dispatch Pyramid, validasi data, seeding idempoten, serta lima
operasi CRUD untuk setiap modul.

## Struktur Proyek

```text
Jana_Rohman_Wasiso_123140046_pertemuan6/
├── development.ini
├── production.ini
├── setup.py
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots/
│   ├── 01-get-matakuliah.png
│   ├── 02-get-mahasiswa.png
│   ├── 03-put-matakuliah.png
│   ├── output-api-crud-terminal.txt
│   └── README.md
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    │       ├── 001_create_mahasiswa_table.py
    │       └── 002_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   └── initialize_db.py
    └── views/
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```

## Fitur Utama

- CRUD Mahasiswa: `GET`, `POST`, `PUT`, dan `DELETE` pada `/api/mahasiswa`.
- CRUD Matakuliah: `GET`, `POST`, `PUT`, dan `DELETE` pada `/api/matakuliah`.
- Validasi field wajib, JSON tidak valid, data duplikat, ID tidak ditemukan,
  serta nilai `sks` dan `semester` yang harus bilangan bulat lebih dari nol.
- Transaction management otomatis melalui `pyramid_tm` dan `zope.sqlalchemy`.
- Dua migrasi Alembic dan seeding tiga data awal untuk setiap modul.

## Persiapan PostgreSQL

Layanan PostgreSQL harus aktif. Jalankan perintah berikut melalui `psql` sebagai
superuser PostgreSQL, lalu masukkan password superuser bila diminta:

```sql
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
CREATE DATABASE pyramid_mahasiswa OWNER pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
```

> Bila user atau database sudah ada, lewati perintah yang menghasilkan pesan
> `already exists` dan lanjutkan ke tahap migrasi.

## Instalasi dan Menjalankan Server

Jalankan dari folder Pertemuan 6 menggunakan PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
pserve development.ini --reload
```

Server berjalan pada `http://127.0.0.1:6543`.

## Endpoint API

| Modul | Method | Endpoint | Keterangan |
| --- | --- | --- | --- |
| Mahasiswa | GET | `/api/mahasiswa` | Daftar mahasiswa |
| Mahasiswa | GET | `/api/mahasiswa/{id}` | Detail mahasiswa |
| Mahasiswa | POST | `/api/mahasiswa` | Tambah mahasiswa |
| Mahasiswa | PUT | `/api/mahasiswa/{id}` | Ubah mahasiswa |
| Mahasiswa | DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa |
| Matakuliah | GET | `/api/matakuliah` | Daftar mata kuliah |
| Matakuliah | GET | `/api/matakuliah/{id}` | Detail mata kuliah |
| Matakuliah | POST | `/api/matakuliah` | Tambah mata kuliah |
| Matakuliah | PUT | `/api/matakuliah/{id}` | Ubah mata kuliah |
| Matakuliah | DELETE | `/api/matakuliah/{id}` | Hapus mata kuliah |

## Pengujian cURL di Windows

Jalankan `curl.exe` pada terminal kedua setelah server aktif.

```powershell
# Read data awal
curl.exe http://127.0.0.1:6543/api/mahasiswa
curl.exe http://127.0.0.1:6543/api/matakuliah

# Create matakuliah
curl.exe -X POST http://127.0.0.1:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF3310\",\"nama_mk\":\"Rekayasa Perangkat Lunak\",\"sks\":3,\"semester\":4}"

# Update matakuliah dengan ID 1
curl.exe -X PUT http://127.0.0.1:6543/api/matakuliah/1 -H "Content-Type: application/json" -d "{\"sks\":4,\"semester\":4}"

# Validasi nilai tidak valid (HTTP 400)
curl.exe -X POST http://127.0.0.1:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF0000\",\"nama_mk\":\"Data Invalid\",\"sks\":0,\"semester\":-1}"

# Delete data baru dan uji not found (HTTP 404)
curl.exe -X DELETE http://127.0.0.1:6543/api/matakuliah/4
curl.exe http://127.0.0.1:6543/api/matakuliah/4
```

## Bukti Pengujian

Simpan screenshot asli hasil perintah cURL atau Postman untuk endpoint
Mahasiswa dan Matakuliah pada folder `screenshots/`. Tidak ada gambar terminal
buatan; bukti pengujian diambil dari terminal saat aplikasi benar-benar berjalan.

Output asli rangkaian CRUD PostgreSQL tersedia pada
`screenshots/output-api-crud-terminal.txt` dan mencatat respons `200`, `400`,
serta `404` untuk kedua modul.

### GET Daftar Matakuliah

![Hasil GET daftar matakuliah dari PowerShell](screenshots/01-get-matakuliah.png)

Gambar di atas merupakan hasil asli perintah `curl.exe` pada PowerShell yang
menampilkan tiga data awal Matakuliah dari PostgreSQL.

### GET Daftar Mahasiswa

![Hasil GET daftar mahasiswa dari PowerShell](screenshots/02-get-mahasiswa.png)

Gambar ini menunjukkan endpoint `GET /api/mahasiswa` berhasil mengembalikan
tiga data seeding Mahasiswa dari PostgreSQL.

### PUT Matakuliah

![Hasil PUT matakuliah dari PowerShell](screenshots/03-put-matakuliah.png)

Gambar ini membuktikan endpoint `PUT /api/matakuliah/1` menerima payload JSON
yang valid dan berhasil mengembalikan respons `success: true`.

## Validasi Kode

```powershell
python -m compileall -q pyramid_mahasiswa
python -c "from pyramid_mahasiswa.models import Mahasiswa, Matakuliah; print(Mahasiswa.__tablename__, Matakuliah.__tablename__)"
```

