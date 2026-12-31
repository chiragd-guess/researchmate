import answer


def test_wide_brackets_become_square(monkeypatch):  # test that wide brackets are replaced with square brackets
    monkeypatch.setattr(answer, "search", lambda conn, q: [("a.pdf", 2, "text")])   # mock search to return one hit
    monkeypatch.setattr(answer, "ask", lambda q, hits: "Fact【S1】")           # mock ask to return a reply with wide brackets
    assert answer.answer(None, "q") == ("Fact[S1]", [(1, "a.pdf", 2)])       # check that the reply has square brackets and the source is correct