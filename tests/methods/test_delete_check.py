import pytest


@pytest.mark.parametrize("deleted", [True, False])
@pytest.mark.asyncio
async def test_delete_check(client, respond, deleted):
    respond("deleteCheck", deleted)
    assert await client.delete_check(23) is deleted
    assert client.session.request.await_args.args[-1].check_id == 23
