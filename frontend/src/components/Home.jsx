export default function Home() {
  return (
    <main className="home">
      <div className="stack" aria-hidden="true">
        <div className="sheet back-1" />
        <div className="sheet back-2" />
        <div className="sheet front">
          <span className="bar title" />
          <span className="bar" />
          <span className="bar" />
          <span className="mark" />
          <span className="bar" />
          <span className="bar short" />
          <span className="page-number">Page 3</span>
        </div>
      </div>

      <h1>Answers you can check.</h1>
      <p className="intro">
        Add a research paper, ask a question, and see the page the answer came from.
      </p>
      <a className="button" href="#library">Open your library</a>
      <p className="note">The library is shared, so add only public papers.</p>

      <ol className="steps">
        <li>Add a paper</li>
        <li>Ask a question</li>
        <li>Check the page</li>
      </ol>
    </main>
  )
}