import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { categoryApi, resourceApi } from '../api/libraryApi.js'

const initial = { title: '', url: '', notes: '', category_id: '' }

export default function ResourceFormPage() {
  const { id } = useParams()
  const navigate = useNavigate()
  const editing = Boolean(id)
  const [form, setForm] = useState(initial)
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [fieldErrors, setFieldErrors] = useState({})

  useEffect(() => {
    let active = true
    Promise.all([categoryApi.list(), editing ? resourceApi.get(id) : Promise.resolve(null)])
      .then(([groups, item]) => { if (active) { setCategories(groups); if (item) setForm({ title: item.title, url: item.url, notes: item.notes || '', category_id: String(item.category_id) }) } })
      .catch(cause => { if (active) setError(cause.message) })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [id, editing])

  function change(event) {
    const { name, value } = event.target
    setForm(previous => ({ ...previous, [name]: value }))
    setFieldErrors(previous => ({ ...previous, [name]: '' }))
  }

  function validate() {
    const issues = {}
    if (!form.title.trim()) issues.title = 'Judul wajib diisi.'
    if (form.title.length > 150) issues.title = 'Maksimal 150 karakter.'
    try { if (!/^https?:$/.test(new URL(form.url).protocol)) issues.url = 'Gunakan URL http atau https.' }
    catch { issues.url = 'Masukkan URL yang valid.' }
    if (!form.category_id) issues.category_id = 'Pilih kategori.'
    setFieldErrors(issues)
    return Object.keys(issues).length === 0
  }

  async function submit(event) {
    event.preventDefault()
    if (!validate()) return
    setBusy(true); setError('')
    try {
      const payload = { title: form.title.trim(), url: form.url.trim(), notes: form.notes.trim() || null, category_id: Number(form.category_id) }
      const saved = editing ? await resourceApi.update(id, payload) : await resourceApi.create(payload)
      navigate(`/resources/${saved.id}`)
    } catch (cause) { setError(cause.message) } finally { setBusy(false) }
  }

  return <div className="page-container form-page"><Link to={editing ? `/resources/${id}` : '/resources'} className="back-link">← Kembali</Link><div className="form-heading"><span className="eyebrow">{editing ? 'PERBARUI KOLEKSI' : 'TAMBAH KE KOLEKSI'}</span><h1>{editing ? 'Rapikan bahan' : 'Simpan hal'} <em>{editing ? 'belajarmu.' : 'yang penting.'}</em></h1><p>Simpan referensi yang ingin kamu pelajari kembali, lengkap dengan catatan dan kategorinya.</p></div>{loading ? <div className="empty-state" role="status">Memuat formulir…</div> : <form className="resource-form" onSubmit={submit} noValidate>{error && <div className="alert" role="alert">{error}</div>}{categories.length === 0 && <div className="alert">Belum ada kategori. <Link to="/resources">Buat kategori dahulu di halaman koleksi.</Link></div>}<label htmlFor="title">Judul bahan belajar <span>*</span></label><input id="title" name="title" value={form.title} onChange={change} placeholder="Contoh: Panduan Pyramid Framework" aria-invalid={Boolean(fieldErrors.title)} />{fieldErrors.title && <small className="field-error">{fieldErrors.title}</small>}<label htmlFor="url">Tautan sumber <span>*</span></label><input id="url" name="url" type="url" value={form.url} onChange={change} placeholder="https://..." aria-invalid={Boolean(fieldErrors.url)} />{fieldErrors.url && <small className="field-error">{fieldErrors.url}</small>}<label htmlFor="category_id">Kategori mata kuliah <span>*</span></label><select id="category_id" name="category_id" value={form.category_id} onChange={change} aria-invalid={Boolean(fieldErrors.category_id)}><option value="">Pilih kategori</option>{categories.map(category => <option value={category.id} key={category.id}>{category.name}</option>)}</select>{fieldErrors.category_id && <small className="field-error">{fieldErrors.category_id}</small>}<label htmlFor="notes">Catatan pribadi <small>opsional</small></label><textarea id="notes" name="notes" rows="5" value={form.notes} onChange={change} placeholder="Mengapa sumber ini penting?" /><div className="form-actions"><button className="button-primary" disabled={busy || categories.length === 0}>{busy ? 'Menyimpan…' : editing ? 'Simpan perubahan' : 'Tambah bahan belajar'}</button><Link to="/resources" className="text-button">Batal</Link></div></form>}</div>
}
