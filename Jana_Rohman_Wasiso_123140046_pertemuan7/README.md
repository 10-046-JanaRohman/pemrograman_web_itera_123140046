# Pertemuan 7 — Ruang Belajar API

## Identitas

| Nama | NIM | Kelas |
| --- | --- | --- |
| Jana Rohman Wasiso | 123140046 | PAW RB |

## Deskripsi

Backend REST API Pyramid untuk mengelola **kategori mata kuliah** dan **bahan
belajar** mahasiswa. Satu `Category` memiliki banyak `Resource`; setiap
`Resource` wajib merujuk kategori melalui foreign key `category_id`. Kategori
yang masih memiliki bahan belajar tidak boleh dihapus. Judul bahan belajar
unik di dalam kategori yang sama.

Arsitektur: `models.py` (SQLAlchemy ORM) → `services.py` (aturan bisnis) →
`views.py` (HTTP) dengan `schemas.py` (Marshmallow untuk validasi masukan dan
serialisasi keluaran). Migrasi Alembic membuat tabel `p7_categories` dan
`p7_resources`. Tabel dan histori migrasi memakai nama terpisah sehingga
tidak mengganggu basis data tugas Pertemuan 6.

## Instalasi dan Konfigurasi

Memerlukan Python 3.10+ dan PostgreSQL aktif. Dari folder ini di PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -e ".[testing]"
Copy-Item .env.example .env
```

Ubah `DATABASE_URL` di `.env` sesuai kredensial PostgreSQL lokal. Contoh
`.env.example` menggunakan database praktikum yang telah dibuat pada Pertemuan
6. `.env` dan `venv/` diabaikan oleh Git. Jika membutuhkan database lain,
buat dan berikan hak aksesnya terlebih dahulu sebelum migrasi.

## Migrasi dan Menjalankan Server

```powershell
alembic -c development.ini upgrade head
alembic -c development.ini current
pserve development.ini --reload
```

API tersedia pada `http://127.0.0.1:6544/api/v1`. Port `6544` dipilih agar
tidak bentrok dengan aplikasi Pertemuan 6 pada port `6543`. Untuk membatalkan
migrasi Pertemuan 7 saja, gunakan `alembic -c development.ini downgrade base`.

## Endpoint

| Entitas | GET daftar | POST | GET detail | PUT | DELETE |
| --- | --- | --- | --- | --- | --- |
| Kategori | `/categories` | `/categories` | `/categories/{id}` | `/categories/{id}` | `/categories/{id}` |
| Bahan belajar | `/resources` | `/resources` | `/resources/{id}` | `/resources/{id}` | `/resources/{id}` |

Respons: `201` untuk POST sukses, `200` untuk GET/PUT, `204` untuk DELETE,
`400` untuk input tidak valid, `404` untuk ID tidak ditemukan, dan `409` untuk
duplikat atau penghapusan kategori yang masih berisi bahan belajar.

Contoh request PowerShell (gunakan `Invoke-RestMethod` agar JSON tidak rusak
oleh quoting `curl.exe` di Windows):

```powershell
$base = 'http://127.0.0.1:6544/api/v1'
$category = Invoke-RestMethod "$base/categories" -Method Post -ContentType 'application/json' -Body (@{name='Pemrograman Web'; description='Modul PAW'} | ConvertTo-Json)
$resource = Invoke-RestMethod "$base/resources" -Method Post -ContentType 'application/json' -Body (@{title='Panduan Pyramid'; url='https://example.com/pyramid'; category_id=$category.id} | ConvertTo-Json)
Invoke-RestMethod "$base/resources"
Invoke-RestMethod "$base/resources/$($resource.id)" -Method Put -ContentType 'application/json' -Body (@{notes='Sudah dibaca'} | ConvertTo-Json)
Invoke-RestMethod "$base/resources/$($resource.id)" -Method Delete
Invoke-RestMethod "$base/categories/$($category.id)" -Method Delete
```

## Pengujian

```powershell
pytest -q tests/test_api.py
```

Tes memakai database SQLite sementara dan tidak mengubah PostgreSQL. Tes
mencakup CRUD kedua entitas, validasi `400`, konflik `409`, serta `404`.
Migrasi PostgreSQL lokal dan tes berhasil dijalankan. Untuk bukti visual,
ambil screenshot **langsung dari terminal Anda** saat `pytest` atau
`Invoke-RestMethod` berjalan; tidak ada gambar terminal sintetis pada proyek.

### Bukti terminal asli

### Pytest dan server Pyramid

![Pytest lulus dan server berjalan di PowerShell](screenshots/02-pytest-server.png)

Hasil pengujian menampilkan `2 passed`; server melayani API di port `6544`.
Peringatan `pkg_resources` berasal dari dependensi Pyramid dan tidak
menggagalkan pengujian.

### Create dan Read

![POST kategori dan bahan belajar lalu GET daftar](screenshots/03-create-read.png)

Kategori dan bahan belajar berhasil dibuat dan muncul pada masing-masing
daftar; `category_id` pada bahan belajar mengacu pada kategori yang dibuat.

### Read Detail dan Update

![GET detail dan PUT bahan belajar](screenshots/04-detail-update.png)

Perubahan catatan menjadi `Sudah dibaca` terlihat pada respons PUT.

### Delete

![DELETE bahan belajar dan kategori](screenshots/05-delete.png)

Kedua permintaan DELETE selesai tanpa error dan mengembalikan respons tanpa
body (`204 No Content`). Verifikasi daftar kosong ditampilkan berikutnya.

### Verifikasi penghapusan

![Hasil GET kategori dan bahan belajar kosong setelah DELETE](screenshots/01-verifikasi-delete.png)

Screenshot PowerShell asli di atas memperlihatkan kedua daftar `items` kosong
setelah data uji dihapus.

## Bonus: Frontend React

Frontend Vite + React JSX + React Router + Tailwind CSS v4 berada di
`ruang-belajar-frontend/`. Antarmuka mengelola kategori dan bahan belajar
melalui Fetch API ke backend Pyramid yang sama. Proxy Vite meneruskan `/api`
ke `http://127.0.0.1:6544`, sehingga browser tidak memerlukan konfigurasi CORS.

Jalankan backend lebih dahulu pada terminal pertama:

```powershell
.\venv\Scripts\pserve.exe development.ini --reload
```

Pada terminal kedua, dari folder Pertemuan 7:

```powershell
cd ruang-belajar-frontend
npm install
npm run dev
```

Buka alamat yang ditampilkan Vite (biasanya `http://localhost:5173`). Untuk
memeriksa build produksi gunakan `npm run build`. `node_modules/` dan `dist/`
tidak disertakan ke Git. Jalankan melalui Vite, bukan membuka `index.html`
langsung sebagai `file://`, karena proxy API hanya aktif pada server Vite.

### Bukti tampilan frontend

![Detail bahan belajar HTML dan CSS pada frontend React](screenshots/06-frontend-react-detail.png)

Screenshot browser asli memperlihatkan detail bahan belajar yang berhasil
tersimpan, termasuk kategori, tautan sumber, serta tombol edit dan hapus.
