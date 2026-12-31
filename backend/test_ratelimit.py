import pytest
from fastapi import HTTPException

import ratelimit


def test_eleventh_request_gets_429():
    ratelimit.recent.clear()
    for _ in range(ratelimit.LIMIT):
        ratelimit.limit_chat()
    with pytest.raises(HTTPException) as error:
        ratelimit.limit_chat()
    assert error.value.status_code == 429
    ratelimit.recent.clear()