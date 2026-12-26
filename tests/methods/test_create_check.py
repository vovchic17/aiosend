import pytest

from aiosend.types import Check


@pytest.mark.asyncio
async def test_create_check(client, respond, check):
    respond("createCheck", check)
    result = await client.create_check(2, "TON", pin_to_user_id=123)
    assert isinstance(result, Check)
    assert result.check_id == 23
    assert client.session.request.await_args.args[-1].pin_to_user_id == 123
