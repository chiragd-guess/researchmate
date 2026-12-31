import sys
from llm import ask
from rag import cited
from db import get_connection
from search import search
import re 

def answer(conn, question):
    hits = search(conn, question)
    reply = ask(question, hits) if hits else "NOT_FOUND"
    reply = re.sub(r"【\s*(S\d+)[^】]*】", r"[\1]", reply)  # replace wide brackets with square brackets
    ids = cited(reply, len(hits))
    if reply.strip() == "NOT_FOUND" or not ids:
        return "Not found in your documents", []
    return reply, [(i, hits[i - 1][0], hits[i - 1][1]) for i in ids]

if __name__ == "__main__":
    with get_connection() as conn:
        reply, sources = answer(conn, sys.argv[1])
    print(reply)
    for i, name, page in sources:
        print(f"[S{i}] {name}, page {page}")