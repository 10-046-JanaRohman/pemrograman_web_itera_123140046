# Alembic Migrations

Gunakan dari root proyek:

```powershell
alembic -c development.ini upgrade head
```

Migrasi `001` membuat tabel `mahasiswa`, sedangkan migrasi `002` membuat tabel
`matakuliah`.

