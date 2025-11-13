import { Route, Routes, Link, Navigate } from 'react-router-dom'
import UploadPage from './pages/UploadPage'
import SpectrogramPage from './pages/SpectrogramPage'
import TamperPage from './pages/TamperPage'
import ReportsPage from './pages/ReportsPage'

export default function App() {
  return (
    <div style={{ maxWidth: 960, margin: '0 auto', padding: 16 }}>
      <header style={{ display: 'flex', gap: 16, alignItems: 'center' }}>
        <h1 style={{ flex: 1 }}>CSDF</h1>
        <nav style={{ display: 'flex', gap: 12 }}>
          <Link to="/upload">Upload</Link>
          <Link to="/spectrogram">Spectrogram</Link>
          <Link to="/tamper">Tamper</Link>
          <Link to="/reports">Reports</Link>
        </nav>
      </header>
      <main style={{ marginTop: 24 }}>
        <Routes>
          <Route path="/upload" element={<UploadPage />} />
          <Route path="/spectrogram" element={<SpectrogramPage />} />
          <Route path="/tamper" element={<TamperPage />} />
          <Route path="/reports" element={<ReportsPage />} />
          <Route path="*" element={<Navigate to="/upload" replace />} />
        </Routes>
      </main>
    </div>
  )
}
