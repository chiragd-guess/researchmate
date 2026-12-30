import { useEffect, useState } from 'react'
import Home from './components/Home.jsx'
import Library from './components/Library.jsx'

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
        <Library />
      ) : (
        <Home />
      )}
    </>
  )
}