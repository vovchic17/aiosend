import pytest

from aiosend.types import Check


@pytest.mark.asyncio
async def test_get_checks(client, respond, check):
    respond("getChecks", {"items": [check]})
    results = await client.get_checks(check_ids=[23, 99], count=2)
    method = client.session.request.await_args.args[-1]
    assert method.model_dump()["check_ids"] == "23,99"
    assert method.count == 2
    assert len(results) == 1
    assert isinstance(results[0], Check)
    assert results[0].check_id == 23


@pytest.mark.asyncio
async def test_empty_page(client, respond):
    respond("getChecks", {"items": []})
    assert await client.get_checks() == []
