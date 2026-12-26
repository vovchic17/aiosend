import pytest

from aiosend.types import Currency


@pytest.mark.asyncio
async def test_get_currencies(client, respond):
    respond(
        "getCurrencies",
        [
            {
                "is_blockchain": True,
                "is_stablecoin": False,
                "is_fiat": False,
                "name": "Toncoin",
                "code": "TON",
                "decimals": 9,
            }
        ],
    )
    (currency,) = await client.get_currencies()
    assert isinstance(currency, Currency)
    assert currency.code == "TON"
    assert currency.decimals == 9
