import pytest

from aiosend.exceptions import CryptoPayError


@pytest.mark.asyncio
async def test_get_balance_by_asset(client, respond, balance):
    respond(
        "getBalance",
        [dict(balance, currency_code="BTC", available="2"), balance],
    )
    result = await client.get_balance_by_asset("TON")
    assert result.available == 4.5


@pytest.mark.asyncio
async def test_missing_asset(client, respond):
    respond("getBalance", [])
    with pytest.raises(CryptoPayError, match="not found"):
        await client.get_balance_by_asset("TON")
