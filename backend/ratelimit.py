import time
from collections import deque
from threading import Lock

from fastapi import HTTPException

LIMIT = 10   # questions per minute
WINDOW = 60  # seconds
recent = deque()
lock = Lock()


def limit_chat():
    with lock:
        now = time.monotonic()
        while recent and now - recent[0] >= WINDOW:
            recent.popleft()
        if len(recent) >= LIMIT:
            raise HTTPException(429, "Too many questions. Wait a minute and try again.")
        recent.append(now)