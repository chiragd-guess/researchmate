import { useEffect, useState } from 'react'
import { api } from '../api.js'
import UploadPanel from './UploadPanel.jsx'
import DocumentList from './DocumentList.jsx'
import ChatPanel from './ChatPanel.jsx'
import './Library.css'

// Sample papers until backend is connected
const samples = [
  { id: '1', filename: 'attention.pdf' },
  { id: '2', filename: 'bert.pdf' },
]

export default function Library() {
  const [documents, setDocuments] = useState([])
  const [error, setError] = useState('')

  async function refresh() {
    try {
      setDocuments(await api('/documents'))
      setError('')
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    if (!sessionStorage.getItem('key')) {
      sessionStorage.setItem('key', window.prompt('Access key') ?? '')
    }
    refresh()
  }, [])

  async function addDocument(file) {
    const body = new FormData()
    body.append('file', file)
    try {
      await api('/documents', { method: 'POST', body })
      await refresh()
    } catch (err) {
      setError(err.message)
    }
  }

  async function deleteDocument(id) {
    try {
      await api(`/documents/${id}`, { method: 'DELETE' })
      await refresh()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <main className="workspace">
      <aside className="sidebar">
        <h2>Your papers</h2>
        <UploadPanel documents={documents} onAdd={addDocument} />
        {error && <p className="error" role="alert">{error}</p>}
        <DocumentList documents={documents} onDelete={deleteDocument} />
        <p className="hint">
          Text PDFs, up to 10 MB and 30 pages. The library is shared, so add only public papers.
        </p>
      </aside>

      <section className="ask">
        <h1>Ask your papers.</h1>
        <ChatPanel documents={documents} />
      </section>
    </main>
  )
}