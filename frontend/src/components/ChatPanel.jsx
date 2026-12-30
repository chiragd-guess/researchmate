import { useState } from 'react'
import './chat.css'

const examples = ['What problem does it solve?', 'What method is used?', 'What are the limitations?']
const NOT_FOUND = 'Not found in your documents'

// Pretend backend until step 4. A question about the weather gives "not found".
async function fakeAsk(question, documents) {
  await new Promise((resolve) => setTimeout(resolve, 900))
  if (question.toLowerCase().includes('weather')) {
    return { answer: NOT_FOUND, citations: [] }
  }
  return {
    answer: 'This is a sample answer that shows where a citation appears. [S1]',
    citations: [{ id: 'S1', filename: documents[0].filename, page: 3 }],
  }
}

// Turns [S1] in the answer into a clickable number
function Answer({ text, onPick }) {
  // First turn [S1, S2] into [S1][S2]
  const tidy = text.replace(/\[(S\d+(?:\s*,\s*S\d+)+)\]/g, (match, group) =>
    group.split(',').map((id) => `[${id.trim()}]`).join(''),
  )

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
  const empty = documents.length === 0

  async function handleSubmit(event) {
    event.preventDefault() // stops the page from reloading
    if (!question.trim() || loading || empty) return
    setLoading(true)
    setResult(null)
    setSelected('')
    setResult(await fakeAsk(question, documents))
    setLoading(false)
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
        {loading && <p className="status">Reading your papers…</p>}

        {result?.answer === NOT_FOUND && (
          <p className="status">Not found in your documents. Try other words or add another paper.</p>
        )}

        {result && result.answer !== NOT_FOUND && (
          <>
            <Answer text={result.answer} onPick={setSelected} />
            <ul className="sources">
              {result.citations.map((source) => (
                <li key={source.id} className={source.id === selected ? 'selected' : ''}>
                  <span>{source.id.slice(1)}. {source.filename}</span>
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