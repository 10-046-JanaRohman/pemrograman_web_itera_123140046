import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { categoryApi, resourceApi } from '../api/libraryApi.js'

export default function ResourceDetailPage() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [resource, setResource] = useState(null)
  const [category, setCategory] = useState(null)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let active = true
    resourceApi.get(id).then(async item => {
      const group = await categoryApi.get(item.category_id)
      if (active) { setResource(item); setCategory(group) }
    }).catch(cause => { if (active) setError(cause.message) }).finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [id])

  async function remove() {
    if (!window.confirm(`Hapus “${resource.title}”?`)) return
    try { await resourceApi.remove(id); navigate('/resources') } catch (cause) { setError(cause.message) }
  }

  return <div className="page-container detail-page"><Link to="/resources" className="back-link">← Kembali ke koleksi</Link>{loading ? <div className="empty-state" role="status">Memuat bahan belajar…</div> : error ? <div className="alert" role="alert">{error}</div> : <article className="detail-card"><span className="eyebrow">BAHAN BELAJAR / {category?.name}</span><h1>{resource.title}</h1><div className="detail-rule" /><dl><div><dt>KATEGORI</dt><dd>{category?.name}</dd></div><div><dt>TAUTAN SUMBER</dt><dd><a href={resource.url} target="_blank" rel="noopener noreferrer">{resource.url} ↗</a></dd></div><div><dt>CATATAN</dt><dd>{resource.notes || 'Belum ada catatan.'}</dd></div></dl><div className="detail-actions"><Link className="button-primary" to={`/resources/${id}/edit`}>Edit bahan belajar</Link><button className="button-outline danger" onClick={remove}>Hapus bahan belajar</button></div></article>}</div>
}
