import pytest

from aiosend.types import App


@pytest.mark.asyncio
async def test_get_me(client, respond):
    respond(
        "getMe",
        {
            "app_id": 7,
            "name": "Shop",
            "payment_processing_bot_username": "test_bot",
        },
    )
    app = await client.get_me()
    assert isinstance(app, App)
    assert app.app_id == 7
    assert app.name == "Shop"
