import sys
import pymupdf

def pages(data: bytes):
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        return [(i + 1, p.get_text()) for i, p in enumerate(doc)]

if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            result = pages(f.read())
        print(path, "->", len(result), "pages")
        print(result[0][1][:300])