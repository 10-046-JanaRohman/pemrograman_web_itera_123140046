import ResourceItem from './ResourceItem.jsx'

export default function ResourceList({ items, categories, onDelete }) {
  if (!items.length) return <div className="empty-state"><span className="empty-symbol">⌁</span><h3>Rak ini masih kosong.</h3><p>Tambahkan bahan belajar pertama atau pilih kategori lain.</p></div>
  return <div className="resource-grid">{items.map(item => <ResourceItem key={item.id} item={item} category={categories.find(category => category.id === item.category_id)} onDelete={onDelete} />)}</div>
}
