import pytest

from aiosend.types import Balance


@pytest.mark.asyncio
async def test_get_balance(client, respond, balance):
    respond("getBalance", [balance])
    (item,) = await client.get_balance()
    assert isinstance(item, Balance)
    assert item.available == 4.5
    assert item.onhold == 1
