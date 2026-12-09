import { Link } from 'react-router-dom'

export default function ResourceItem({ item, category, onDelete }) {
  return <article className="resource-card">
    <div className="resource-card-top"><span className="eyebrow">BAHAN BELAJAR / {category?.name || 'TANPA KATEGORI'}</span><span className="resource-number">№ {String(item.id).padStart(2, '0')}</span></div>
    <h3><Link to={`/resources/${item.id}`}>{item.title}</Link></h3>
    <p>{item.notes || 'Belum ada catatan untuk bahan belajar ini.'}</p>
    <div className="resource-actions"><Link to={`/resources/${item.id}`}>Lihat detail <span aria-hidden="true">↗</span></Link><Link to={`/resources/${item.id}/edit`}>Edit</Link><button type="button" onClick={() => onDelete(item)}>Hapus</button></div>
  </article>
}
