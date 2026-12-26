import sys
import re
import resource
import pymupdf
from fastembed import TextEmbedding

model = TextEmbedding("BAAI/bge-small-en-v1.5")

def pages(data: bytes):
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        return [(i + 1, p.get_text()) for i, p in enumerate(doc)]

def chunk(text: str, size=220, overlap=40):
    w = text.split()
    return [" ".join(w[i:i + size])
            for i in range(0, max(len(w) - overlap, 1), size - overlap) if w]

def embed(texts):
    return [v.tolist() for v in model.embed(texts, batch_size=2)]

def cited(answer: str, n: int):
    ids = {int(x) for x in re.findall(r"\bS(\d+)\b", answer)}
    return sorted(i for i in ids if 1 <= i <= n)

if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            result = pages(f.read())
        chunks = [(n, c) for n, text in result for c in chunk(text)]
        vectors = embed([c for _, c in chunks])
        print(path, len(result), "pages,", len(chunks), "chunks,", len(vectors[0]), "dimensions")

    # on macOS this value is in bytes
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"Peak memory: {peak / 1024**2:.0f} MB")