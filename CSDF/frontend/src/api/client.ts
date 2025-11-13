import axios from 'axios'

export const api = axios.create({
  baseURL: '/api',
  timeout: 60000,
})

export type UploadResponse = {
  file_id: string
  filename: string
  content_type: string
  size_bytes: number
}

export type MetadataResponse = {
  file_id: string
  duration_seconds: number
  sample_rate: number
  channels: number
  bit_depth?: number | null
  num_frames?: number
}

export type SpectrogramResponse = {
  file_id: string
  image_url: string
}

export type TamperDetectionResponse = {
  file_id: string
  image_url: string
  suspicious_points: number[]
  tamper_likelihood?: number | null
  details?: string | null
}

export async function uploadFile(file: File) {
  const form = new FormData()
  form.append('file', file)
  const { data } = await api.post<UploadResponse>('/upload', form, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return data
}

export async function getMetadata(file_id: string) {
  const { data } = await api.post<MetadataResponse>('/metadata', { file_id })
  return data
}

export async function createSpectrogram(file_id: string) {
  const { data } = await api.post<SpectrogramResponse>('/spectrogram', { file_id })
  return data
}

export async function detectTamper(file_id: string) {
  const { data } = await api.post<TamperDetectionResponse>('/tamper', { file_id })
  return data
}

export type ReportSummary = {
  file_id: string
  report_url: string
}

export type ReportResponse = {
  file_id: string
  report_url: string
}

export async function generateReport(file_id: string) {
  const { data } = await api.post<ReportResponse>('/report', { file_id })
  return data
}

export async function listReports() {
  const { data } = await api.get<ReportSummary[]>('/reports')
  return data
}
