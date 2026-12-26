import json
from collections import deque
from unittest.mock import AsyncMock

import pytest

from aiosend import CryptoPay


@pytest.fixture
def client(monkeypatch):
    cp = CryptoPay("test", validate_token=False)
    monkeypatch.setattr(cp.session, "request", AsyncMock())
    return cp


@pytest.fixture
def respond(client):
    responses = deque()

    async def request(token, cp, method):
        expected, result = responses.popleft()
        assert method.__method__ == expected
        body = json.dumps({"ok": True, "result": result})
        return cp.session._check_response(cp, method, 200, body).result

    client.session.request.side_effect = request

    def enqueue(method, result):
        responses.append((method, result))

    yield enqueue
    assert not responses, "Expected API calls were not made"


@pytest.fixture
def invoice():
    return {
        "invoice_id": 42,
        "hash": "invoice",
        "currency_type": "crypto",
        "asset": "TON",
        "amount": "1",
        "status": "active",
        "bot_invoice_url": "https://example.com/invoice",
        "mini_app_invoice_url": "https://example.com/mini",
        "web_app_invoice_url": "https://example.com/web",
        "created_at": "2026-01-01T00:00:00Z",
        "allow_comments": True,
        "allow_anonymous": True,
    }


@pytest.fixture
def check():
    return {
        "check_id": 23,
        "hash": "check",
        "asset": "TON",
        "amount": "2",
        "bot_check_url": "https://example.com/check",
        "status": "active",
        "created_at": "2026-01-01T00:00:00Z",
    }


@pytest.fixture
def transfer():
    return {
        "transfer_id": 15,
        "user_id": 123,
        "asset": "TON",
        "amount": "3",
        "status": "completed",
        "completed_at": "2026-01-01T00:00:00Z",
    }


@pytest.fixture
def balance():
    return {"currency_code": "TON", "available": "4.5", "onhold": "1"}


@pytest.fixture
def rate():
    return {
        "is_valid": True,
        "is_crypto": True,
        "is_fiat": False,
        "source": "TON",
        "target": "USD",
        "rate": "2.5",
    }
