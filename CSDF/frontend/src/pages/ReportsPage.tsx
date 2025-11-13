import { useEffect, useState } from 'react'
import { listReports } from '../api/client'

export default function ReportsPage() {
  const [items, setItems] = useState<{file_id:string, report_url:string}[]>([])
  const [status, setStatus] = useState<string>()

  useEffect(() => {
    (async () => {
      try {
        const data = await listReports()
        setItems(data)
      } catch (e: any) {
        setStatus('Failed: ' + (e?.message ?? 'unknown'))
      }
    })()
  }, [])

  return (
    <div>
      <h2>Reports</h2>
      {status && <p>{status}</p>}
      <ul>
        {items.map((r) => (
          <li key={r.file_id}>
            <a href={r.report_url} target="_blank" rel="noreferrer">{r.file_id}</a>
          </li>
        ))}
      </ul>
    </div>
  )
}
