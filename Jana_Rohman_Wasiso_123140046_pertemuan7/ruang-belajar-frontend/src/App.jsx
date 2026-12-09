import { Link, Navigate, Route, Routes } from 'react-router-dom'
import LibraryPage from './pages/LibraryPage.jsx'
import ResourceDetailPage from './pages/ResourceDetailPage.jsx'
import ResourceFormPage from './pages/ResourceFormPage.jsx'

export default function App() {
  return <div className="app-shell">
    <header className="site-header"><div className="header-inner"><Link to="/resources" className="brand" aria-label="Ruang Belajar, beranda"><span className="brand-mark">R<span>·</span>B</span><span className="brand-name">Ruang Belajar<span className="brand-sub">PERPUSTAKAAN DIGITAL</span></span></Link><div className="header-meta"><span className="status-dot" /> PRAKTIKUM PAW <span className="header-divider">/</span> JANA ROHMAN WASISO</div></div></header>
    <main><Routes>
      <Route path="/" element={<Navigate to="/resources" replace />} />
      <Route path="/resources" element={<LibraryPage />} />
      <Route path="/resources/new" element={<ResourceFormPage />} />
      <Route path="/resources/:id" element={<ResourceDetailPage />} />
      <Route path="/resources/:id/edit" element={<ResourceFormPage />} />
      <Route path="*" element={<div className="page-container empty-state"><h1>Halaman tidak ditemukan.</h1><Link to="/resources">Kembali ke perpustakaan</Link></div>} />
    </Routes></main>
    <footer className="site-footer"><span>RUANG BELAJAR <span className="footer-dot">◆</span> JANA ROHMAN WASISO</span><span>PAW · PERTEMUAN 07 · ITERA</span></footer>
  </div>
}
