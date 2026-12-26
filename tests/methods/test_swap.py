import json

import pytest
from pydantic import ValidationError

from aiosend.enums import Asset
from aiosend.exceptions import MethodValuesError
from aiosend.types import Swap


@pytest.mark.asyncio
async def test_swap_retry(client):
    for _ in range(2):
        await client.swap(Asset.TON, "USDT", 10, spend_id="order-1")
    first, retry = client.session.request.await_args_list
    method = first.args[-1]
    assert method.__method__ == "swap"
    assert method == retry.args[-1]
    assert method.model_dump(mode="json") == {
        "source_asset": "TON",
        "target_asset": "USDT",
        "amount": 10,
        "spend_id": "order-1",
    }


@pytest.mark.asyncio
async def test_generated_spend_id(client):
    await client.swap("DOGE", "XAUT", 1)
    method = client.session.request.await_args.args[-1]
    assert 0 < len(method.spend_id) <= 64


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "target, amount, spend_id, error",
    [
        ("TON", 1, "order", MethodValuesError),
        ("BTC", 0, "order", ValidationError),
        ("BTC", -1, "order", ValidationError),
        ("BTC", 1, "", ValidationError),
        ("BTC", 1, "a" * 65, ValidationError),
    ],
)
async def test_invalid_swap(client, target, amount, spend_id, error):
    with pytest.raises(error):
        await client.swap("TON", target, amount, spend_id=spend_id)
    client.session.request.assert_not_awaited()


@pytest.fixture
def swap_method(client):
    return client.SwapMethod(
        source_asset="TON",
        target_asset="USDT",
        amount=10,
        spend_id="order-1",
    )


def test_completed_swap(client, swap_method):
    result = {
        "swap_id": "example",
        "spend_id": "order-1",
        "source_asset": "TON",
        "source_amount": "10",
        "target_asset": "USDT",
        "target_amount": "24.5",
        "rate": "2.45",
        "status": "completed",
        "completed_at": "2026-12-14T12:00:00.000Z",
    }
    response = client.session._check_response(
        client,
        swap_method,
        200,
        json.dumps({"ok": True, "result": result}),
    )
    assert isinstance(response.result, Swap)
    assert response.result.target_amount == 24.5
    assert response.result.rate == 2.45
    assert response.result.completed_at.year == 2026
