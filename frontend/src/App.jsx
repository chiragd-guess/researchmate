import { useEffect, useState } from 'react'
import Home from './components/Home.jsx'

export default function App() {
  // The part of the address after # decides which page to show
  const [hash, setHash] = useState(window.location.hash)

  useEffect(() => {
    const onChange = () => setHash(window.location.hash)
    window.addEventListener('hashchange', onChange)
    return () => window.removeEventListener('hashchange', onChange)
  }, [])

  return (
    <>
      <header className="header">
        <a className="logo" href="#">ResearchMate</a>
      </header>

      {hash === '#library' ? (
        <main className="library">
          <h1>Your library</h1>
          <p className="intro">Upload and questions are coming next.</p>
        </main>
      ) : (
        <Home />
      )}
    </>
  )
}