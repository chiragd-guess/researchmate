import json
import time
from answer import answer
from db import get_connection
from search import search

with open("backend/questions.json") as f:
    tests = json.load(f)

hits_ok = answerable = missing_ok = missing = 0
with get_connection() as conn:
    for t in tests:
        time.sleep(25)
        start = time.time()
        reply, sources = answer(conn, t["q"])
        seconds = time.time() - start
        if t["file"]:
            answerable += 1
            found = any(h[0] == t["file"] and h[1] == t["page"] for h in search(conn, t["q"]))
            hits_ok += found
        else:
            missing += 1
            missing_ok += not sources
        print(f"\n{t['q']} ({seconds:.1f}s)\n{reply}\n{sources}")

print(f"\nRight page in top 6: {hits_ok}/{answerable}")
print(f"Correct 'not found': {missing_ok}/{missing}")