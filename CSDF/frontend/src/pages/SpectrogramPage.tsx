import { useState } from 'react'
import { createSpectrogram } from '../api/client'

export default function SpectrogramPage() {
  const [fileId, setFileId] = useState('')
  const [url, setUrl] = useState<string>()
  const [status, setStatus] = useState<string>()

  const onRun = async () => {
    if (!fileId) return
    setStatus('Generating...')
    try {
      const { image_url } = await createSpectrogram(fileId)
      setUrl(image_url)
      setStatus('Done')
    } catch (e: any) {
      setStatus('Failed: ' + (e?.message ?? 'unknown'))
    }
  }

  return (
    <div>
      <h2>Spectrogram</h2>
      <input placeholder="file_id" value={fileId} onChange={e => setFileId(e.target.value)} />
      <button onClick={onRun} disabled={!fileId}>Run</button>
      {status && <p>{status}</p>}
      {url && <img src={url} alt="Spectrogram" style={{ maxWidth: 640 }} />}
    </div>
  )
}
