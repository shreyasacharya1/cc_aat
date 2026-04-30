import axios from 'axios'

const configuredBase = import.meta.env.VITE_API_URL?.replace(/\/$/, '')
const API_BASE = configuredBase ? `${configuredBase}/api` : '/api'

const api = axios.create({
  baseURL: API_BASE,
  timeout: 120000,
})

function getApiError(error, fallback) {
  const detail = error.response?.data?.detail
  if (Array.isArray(detail)) return detail.join(', ')
  return detail || error.message || fallback
}

export async function uploadDataset(file) {
  const formData = new FormData()
  formData.append('file', file)
  try {
    const res = await api.post('/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    return res.data
  } catch (error) {
    throw new Error(getApiError(error, 'Upload failed.'))
  }
}

export async function loadSampleDataset() {
  try {
    const res = await api.get('/sample')
    return res.data
  } catch (error) {
    throw new Error(getApiError(error, 'Failed to load sample dataset.'))
  }
}

export async function triggerAnalysis(sessionId) {
  const res = await api.post(`/analyze/${sessionId}`)
  return res.data
}

export async function getResults(sessionId) {
  const res = await api.get(`/results/${sessionId}`)
  return res.data
}

export async function searchKeywords(sessionId, params) {
  const res = await api.get('/search', { params: { session_id: sessionId, ...params } })
  return res.data
}

export async function getRecommendations(topic, sessionId) {
  const res = await api.post('/recommend', { topic, session_id: sessionId })
  return res.data
}

export async function getSession(sessionId) {
  const res = await api.get(`/session/${sessionId}`)
  return res.data
}

export async function listSessions() {
  const res = await api.get('/sessions')
  return res.data
}
