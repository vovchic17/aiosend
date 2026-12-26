import pytest


@pytest.mark.asyncio
async def test_get_check(client, respond, check):
    respond("getChecks", {"items": [check]})
    result = await client.get_check(23)
    assert result.check_id == 23
    assert client.session.request.await_args.args[-1].check_ids == [23]


@pytest.mark.asyncio
async def test_not_found(client, respond):
    respond("getChecks", {"items": []})
    assert await client.get_check(23) is None
