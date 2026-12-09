import { useCallback, useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { categoryApi, resourceApi } from '../api/libraryApi.js'
import ResourceList from '../components/ResourceList.jsx'

export default function LibraryPage() {
  const [categories, setCategories] = useState([])
  const [resources, setResources] = useState([])
  const [selected, setSelected] = useState('all')
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [categoryName, setCategoryName] = useState('')
  const [categoryDescription, setCategoryDescription] = useState('')
  const [editingCategory, setEditingCategory] = useState(null)
  const [categoryBusy, setCategoryBusy] = useState(false)

  const load = useCallback(async () => {
    try {
      const [nextCategories, nextResources] = await Promise.all([categoryApi.list(), resourceApi.list()])
      setCategories(nextCategories)
      setResources(nextResources)
      setError('')
    } catch (cause) { setError(cause.message) } finally { setLoading(false) }
  }, [])
  useEffect(() => { load() }, [load])

  const visible = useMemo(() => resources.filter(item =>
    (selected === 'all' || item.category_id === Number(selected)) &&
    `${item.title} ${item.notes || ''}`.toLowerCase().includes(query.toLowerCase()),
  ), [resources, selected, query])

  async function removeResource(item) {
    if (!window.confirm(`Hapus “${item.title}”?`)) return
    try { await resourceApi.remove(item.id); await load() } catch (cause) { setError(cause.message) }
  }

  async function saveCategory(event) {
    event.preventDefault()
    if (!categoryName.trim()) { setError('Nama kategori wajib diisi.'); return }
    setCategoryBusy(true)
    try {
      const payload = { name: categoryName.trim(), description: categoryDescription.trim() || null }
      if (editingCategory) await categoryApi.update(editingCategory, payload)
      else await categoryApi.create(payload)
      setCategoryName(''); setCategoryDescription(''); setEditingCategory(null)
      await load()
    } catch (cause) { setError(cause.message) } finally { setCategoryBusy(false) }
  }

  function editCategory(category) {
    setEditingCategory(category.id)
    setCategoryName(category.name)
    setCategoryDescription(category.description || '')
    document.getElementById('category-name')?.focus()
  }

  async function removeCategory(category) {
    if (!window.confirm(`Hapus kategori “${category.name}”? Bahan belajar di dalamnya harus dihapus terlebih dahulu.`)) return
    try { await categoryApi.remove(category.id); if (selected === String(category.id)) setSelected('all'); await load() }
    catch (cause) { setError(cause.message) }
  }

  return <div className="page-container">
    <section className="hero"><div><span className="eyebrow hero-label">ARSIP BELAJAR / 2026</span><h1>Semua yang kamu pelajari,<br /><em>di satu ruang.</em></h1><p>Kumpulkan referensi, rapikan per mata kuliah, dan lanjutkan belajar dari tempat terakhir.</p><Link className="button-primary hero-button" to="/resources/new">+ Tambah bahan belajar <span aria-hidden="true">↗</span></Link></div><div className="hero-stamp"><span>JANA</span><strong>07</strong><small>RUANG DIGITAL<br />TEKNIK INFORMATIKA</small></div></section>

    <div className="stats-strip"><div><span>01 / KOLEKSI</span><strong>{resources.length.toString().padStart(2, '0')}</strong><small>bahan belajar tersimpan</small></div><div><span>02 / KATEGORI</span><strong>{categories.length.toString().padStart(2, '0')}</strong><small>ruang mata kuliah</small></div><div className="stats-note"><span>CATATAN KECIL</span><p>Belajar lebih mudah ketika semua sumber punya tempatnya.</p></div></div>

    {error && <div className="alert" role="alert">{error}<button onClick={() => setError('')} aria-label="Tutup pesan">×</button></div>}
    <div className="workspace"><aside className="sidebar"><div className="section-heading"><span className="eyebrow">01 / NAVIGASI</span><h2>Kategori</h2></div><nav className="category-nav" aria-label="Filter kategori"><button className={selected === 'all' ? 'active' : ''} onClick={() => setSelected('all')}><span>Semua bahan</span><b>{resources.length}</b></button>{categories.map(category => <div className="category-row" key={category.id}><button className={selected === String(category.id) ? 'active' : ''} onClick={() => setSelected(String(category.id))}><span>{category.name}</span><b>{resources.filter(item => item.category_id === category.id).length}</b></button><div className="category-tools"><button title={`Edit ${category.name}`} aria-label={`Edit ${category.name}`} onClick={() => editCategory(category)}>✎</button><button title={`Hapus ${category.name}`} aria-label={`Hapus ${category.name}`} onClick={() => removeCategory(category)}>×</button></div></div>)}</nav>
      <form onSubmit={saveCategory} className="category-form"><span className="eyebrow">{editingCategory ? 'UBAH KATEGORI' : 'KATEGORI BARU'}</span><label htmlFor="category-name">Nama mata kuliah</label><input id="category-name" value={categoryName} onChange={event => setCategoryName(event.target.value)} placeholder="Contoh: Pemrograman Web" maxLength="100" required /><label htmlFor="category-description">Keterangan <small>opsional</small></label><textarea id="category-description" rows="2" value={categoryDescription} onChange={event => setCategoryDescription(event.target.value)} placeholder="Materi dan modul PAW" /><button className="button-dark" disabled={categoryBusy}>{categoryBusy ? 'Menyimpan…' : editingCategory ? 'Simpan perubahan' : '+ Tambah kategori'}</button>{editingCategory && <button className="text-button" type="button" onClick={() => { setEditingCategory(null); setCategoryName(''); setCategoryDescription('') }}>Batal edit</button>}</form></aside>
      <section className="collection"><div className="collection-top"><div><span className="eyebrow">02 / KOLEKSI</span><h2>Perpustakaan <em>pribadi.</em></h2></div><Link className="button-outline" to="/resources/new">+ Bahan baru</Link></div><div className="collection-controls"><span>{visible.length} BAHAN DITEMUKAN</span><label className="search-wrap"><span aria-hidden="true">⌕</span><input aria-label="Cari bahan belajar" value={query} onChange={event => setQuery(event.target.value)} placeholder="Cari judul atau catatan..." /></label></div>{loading ? <div className="empty-state" role="status">Memuat perpustakaan…</div> : <ResourceList items={visible} categories={categories} onDelete={removeResource} />}</section></div>
  </div>
}
