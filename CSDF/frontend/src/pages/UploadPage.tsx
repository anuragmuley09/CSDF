import { useState } from 'react'
import { uploadFile, getMetadata, createSpectrogram, detectTamper, generateReport } from '../api/client'

export default function UploadPage() {
  const [selected, setSelected] = useState<File | null>(null)
  const [status, setStatus] = useState<string>()
  const [fileId, setFileId] = useState<string>()
  const [metadata, setMetadata] = useState<any>()
  const [specUrl, setSpecUrl] = useState<string>()
  const [tamperUrl, setTamperUrl] = useState<string>()
  const [reportUrl, setReportUrl] = useState<string>()

  const onFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0]
    setSelected(f ?? null)
  }

  const onUpload = async () => {
    if (!selected) return
    setStatus('Uploading...')
    try {
      const res = await uploadFile(selected)
      setFileId(res.file_id)
      setStatus('Uploaded')
    } catch (e: any) {
      setStatus('Upload failed: ' + (e?.message ?? 'unknown'))
    }
  }

  const onMetadata = async () => {
    if (!fileId) return
    setStatus('Reading metadata...')
    try {
      const meta = await getMetadata(fileId)
      setMetadata(meta)
      setStatus('Metadata ready')
    } catch (e: any) {
      setStatus('Metadata failed: ' + (e?.message ?? 'unknown'))
    }
  }

  const onSpectrogram = async () => {
    if (!fileId) return
    setStatus('Generating spectrogram...')
    try {
      const { image_url } = await createSpectrogram(fileId)
      setSpecUrl(image_url)
      setStatus('Spectrogram ready')
    } catch (e: any) {
      setStatus('Spectrogram failed: ' + (e?.message ?? 'unknown'))
    }
  }

  const onTamper = async () => {
    if (!fileId) return
    setStatus('Running tamper detection...')
    try {
      const { image_url } = await detectTamper(fileId)
      setTamperUrl(image_url)
      setStatus('Tamper results ready')
    } catch (e: any) {
      setStatus('Tamper failed: ' + (e?.message ?? 'unknown'))
    }
  }

  const onReport = async () => {
    if (!fileId) return
    setStatus('Generating PDF report...')
    try {
      const { report_url } = await generateReport(fileId)
      setReportUrl(report_url)
      setStatus('Report ready')
    } catch (e: any) {
      setStatus('Report failed: ' + (e?.message ?? 'unknown'))
    }
  }

  return (
    <div>
      <h2>Upload</h2>
      <input type="file" onChange={onFileChange} />
      <button onClick={onUpload} disabled={!selected}>Upload</button>
      {status && <p>{status}</p>}
      {fileId && (
        <div>
          <p>file_id: <code>{fileId}</code></p>
          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            <button onClick={onMetadata}>Get Metadata</button>
            <button onClick={onSpectrogram}>Generate Spectrogram</button>
            <button onClick={onTamper}>Detect Tamper</button>
            <button onClick={onReport}>Generate PDF Report</button>
          </div>
        </div>
      )}
      {metadata && (
        <pre style={{ background: '#f3f4f6', padding: 12, overflowX: 'auto' }}>
{JSON.stringify(metadata, null, 2)}
        </pre>
      )}
      <div style={{ display: 'flex', gap: 16, marginTop: 12, flexWrap: 'wrap' }}>
        {specUrl && (
          <div>
            <h3>Spectrogram</h3>
            <img src={specUrl} alt="Spectrogram" style={{ maxWidth: 480 }} />
          </div>
        )}
        {tamperUrl && (
          <div>
            <h3>Tamper</h3>
            <img src={tamperUrl} alt="Tamper" style={{ maxWidth: 480 }} />
          </div>
        )}
      </div>
      {reportUrl && (
        <div style={{ marginTop: 12 }}>
          <a href={reportUrl} target="_blank" rel="noreferrer" download>
            Download PDF Report
          </a>
        </div>
      )}
    </div>
  )
}
