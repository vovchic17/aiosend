import pytest

from aiosend.types import Transfer


@pytest.mark.asyncio
async def test_get_transfers(client, respond, transfer):
    respond("getTransfers", {"items": [transfer]})
    results = await client.get_transfers(transfer_ids=[15, 99], count=2)
    method = client.session.request.await_args.args[-1]
    assert method.model_dump()["transfer_ids"] == "15,99"
    assert method.count == 2
    assert len(results) == 1
    assert isinstance(results[0], Transfer)
    assert results[0].transfer_id == 15


@pytest.mark.asyncio
async def test_empty_page(client, respond):
    respond("getTransfers", {"items": []})
    assert await client.get_transfers() == []
