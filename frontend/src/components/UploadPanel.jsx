import { useState } from 'react'

export default function UploadPanel({ documents, onAdd }) {
  const [error, setError] = useState('')

  function handleChange(event) {
    const file = event.target.files[0]
    event.target.value = '' // lets you pick the same file again
    if (!file) return

    if (!file.name.toLowerCase().endsWith('.pdf')) {
      setError('That is not a PDF. Choose a .pdf file.')
    } else if (file.size > 10 * 1024 * 1024) {
      setError('That file is over 10 MB. Choose a smaller one.')
    } else if (documents.some((doc) => doc.filename === file.name)) {
      setError(`${file.name} is already in your library.`)
    } else {
      setError('')
      onAdd(file)
    }
  }

  return (
    <>
      <label className="upload">
        Add PDF
        <input type="file" accept=".pdf,application/pdf" onChange={handleChange} />
      </label>
      {error && <p className="error" role="alert">{error}</p>}
    </>
  )
}