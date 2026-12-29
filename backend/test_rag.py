from rag import chunk, cited

def test_chunk_keeps_all_words():
    words = [f"w{i}" for i in range(500)]
    chunks = [c.split() for c in chunk(" ".join(words))]
    rebuilt = chunks[0] + [w for c in chunks[1:] for w in c[40:]]
    assert rebuilt == words

def test_chunk_empty_page():
    assert chunk("") == []

def test_invalid_citation_is_ignored():
    assert cited("A fact [S1]. Another [S9].", 6) == [1]

def test_no_citation():
    assert cited("NOT_FOUND", 6) == []