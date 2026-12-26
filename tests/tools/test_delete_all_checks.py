import pytest


@pytest.mark.asyncio
async def test_delete_all_checks(client, respond, check):
    respond("getChecks", {"items": [check, dict(check, check_id=99)]})
    respond("deleteCheck", True)
    respond("deleteCheck", True)
    await client.delete_all_checks()
    query, first, second = client.session.request.await_args_list
    assert query.args[-1].status == "active"
    assert first.args[-1].check_id == 23
    assert second.args[-1].check_id == 99
