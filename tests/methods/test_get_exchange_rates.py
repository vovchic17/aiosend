import pytest

from aiosend.types import ExchangeRate


@pytest.mark.asyncio
async def test_get_exchange_rates(client, respond, rate):
    respond("getExchangeRates", [rate])
    (item,) = await client.get_exchange_rates()
    assert isinstance(item, ExchangeRate)
    assert item.rate == 2.5
    assert item.source == "TON"
    assert item.target == "USD"
