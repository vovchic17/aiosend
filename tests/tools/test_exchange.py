import pytest

from aiosend.exceptions import CryptoPayError


@pytest.mark.parametrize(
    "source,target,expected", [("TON", "USD", 10), ("USD", "TON", 1.6)]
)
@pytest.mark.asyncio
async def test_exchange(client, respond, rate, source, target, expected):
    respond("getExchangeRates", [rate])
    assert await client.exchange(4, source, target) == expected


@pytest.mark.asyncio
async def test_unknown_pair(client, respond):
    respond("getExchangeRates", [])
    with pytest.raises(CryptoPayError, match="not found"):
        await client.exchange(1, "BTC", "USD")
