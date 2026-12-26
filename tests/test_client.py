from unittest.mock import patch

import pytest

from aiosend import CryptoPay


@pytest.mark.parametrize(
    "options, calls", [({}, 1), ({"validate_token": False}, 0)]
)
def test_token_validation(options, calls):
    with patch("aiosend.client.client.token_validate") as validate:
        CryptoPay("test", **options)
        assert validate.call_count == calls


def test_sync_call_closes_loop(client):
    import asyncio

    async def current_loop(*args):
        return asyncio.get_running_loop()

    client.session.request.side_effect = current_loop
    loop = client.get_me()
    assert loop.is_closed()
