import pytest

from aiosend.types import Transfer


@pytest.mark.asyncio
async def test_transfer(client, respond, transfer):
    respond("transfer", transfer)
    result = await client.transfer(123, "TON", 3, spend_id="order-1")
    assert isinstance(result, Transfer)
    assert result.transfer_id == 15
    method = client.session.request.await_args.args[-1]
    assert method.user_id == 123
    assert method.spend_id == "order-1"
    assert result.amount == 3
