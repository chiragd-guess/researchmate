import { useState } from 'react'
import './chat.css'
import { api } from '../api.js'

const examples = ['What problem does it solve?', 'What method is used?', 'What are the limitations?']
const NOT_FOUND = 'Not found in your documents'

// Turns [S1] in the answer into a clickable number
function Answer({ text, onPick }) {
  const tidy = text
    .replace(/\*\*/g, '') // remove bold markers
    // turn [S1, S2] into [S1][S2]
    .replace(/\[(S\d+(?:\s*,\s*S\d+)+)\]/g, (match, group) =>
      group.split(',').map((id) => `[${id.trim()}]`).join(''),
    )
    .replace(/(\[S\d+\]\.?)\s+(?=[A-Z])/g, '$1\n\n') // new paragraph after a cited sentence

  return (
    <p className="answer">
      {tidy.split(/\[(S\d+)\]/).map((part, i) =>
        i % 2 === 1 ? (
          <button key={i} className="cite" aria-label={`Show source ${part.slice(1)}`} onClick={() => onPick(part)}>
            {part.slice(1)}
          </button>
        ) : (
          part
        ),
      )}
    </p>
  )
}

export default function ChatPanel({ documents }) {
  const [question, setQuestion] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [selected, setSelected] = useState('')
  const [error, setError] = useState('')
  const empty = documents.length === 0

  async function handleSubmit(event) {
    event.preventDefault() // stops the page from reloading
    if (!question.trim() || loading || empty) return
    setLoading(true)
    setResult(null)
    setSelected('')
    setError('')
    try {
      setResult(await api('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question }),
      }))
    } catch (err) {
      setError(err.message)
    }
    setLoading(false)
  }

  // One line per file and page, listing all the citation numbers for it
  const grouped = {}
  for (const c of result?.citations ?? []) {
    const key = `${c.filename}|${c.page}`
    grouped[key] ??= { ...c, key, ids: [] }
    grouped[key].ids.push(c.id)
  }

  return (
    <div className="chat">
      <form className="question" onSubmit={handleSubmit}>
        <input
          aria-label="Your question"
          placeholder={empty ? 'Add a paper first' : 'Ask about your papers'}
          maxLength={1000}
          value={question}
          disabled={empty}
          onChange={(event) => setQuestion(event.target.value)}
        />
        <button disabled={empty || loading || !question.trim()}>Ask</button>
      </form>

      <div className="examples">
        {examples.map((text) => (
          <button key={text} disabled={empty} onClick={() => setQuestion(text)}>
            {text}
          </button>
        ))}
      </div>

      <div aria-live="polite">
        {error && <p className="error" role="alert">{error}</p>}
        {loading && <p className="status">Reading your papers…</p>}

        {result?.answer === NOT_FOUND && (
          <p className="status">Not found in your documents. Try other words or add another paper.</p>
        )}

        {result && result.answer !== NOT_FOUND && (
          <>
            <Answer text={result.answer} onPick={setSelected} />
            <ul className="sources">
              {Object.values(grouped).map((source) => (
                <li key={source.key} className={source.ids.includes(selected) ? 'selected' : ''}>
                  <span>{source.ids.map((id) => id.slice(1)).join(', ')}. {source.filename}</span>
                  <span>Page {source.page}</span>
                </li>
              ))}
            </ul>
          </>
        )}
      </div>
    </div>
  )
}