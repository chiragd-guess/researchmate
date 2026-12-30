export default function DocumentList({ documents, onDelete }) {
  if (documents.length === 0) {
    return <p className="hint">No papers yet. Add one to start.</p>
  }

  function confirmDelete(doc) {
    if (window.confirm(`Delete ${doc.filename}?`)) onDelete(doc.id)
  }

  return (
    <ul className="documents">
      {documents.map((doc) => (
        <li key={doc.id}>
          <span>{doc.filename}</span>
          <button aria-label={`Delete ${doc.filename}`} onClick={() => confirmDelete(doc)}>
            ×
          </button>
        </li>
      ))}
    </ul>
  )
}