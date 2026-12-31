import { useState } from 'react'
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
  const [documents, setDocuments] = useState(samples)

  function addDocument(file) {
    setDocuments((current) => [...current, { id: crypto.randomUUID(), filename: file.name }])
  }

  function deleteDocument(id) {
    setDocuments((current) => current.filter((doc) => doc.id !== id))
  }

  return (
    <main className="workspace">
      <aside className="sidebar">
        <h2>Your papers</h2>
        <UploadPanel documents={documents} onAdd={addDocument} />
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