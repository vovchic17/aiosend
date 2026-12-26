import pytest

from aiosend.enums import Asset
from aiosend.exceptions import MethodValuesError
from aiosend.types import Invoice


@pytest.mark.asyncio
async def test_invoice_exclusions(client):
    await client.create_invoice(
        1,
        "TON",
        swap_to="USDT",
        swap_excluded_assets=[Asset.TON, "SOL"],
    )
    method = client.session.request.await_args.args[-1]
    assert method.model_dump()["swap_excluded_assets"] == "TON,SOL"
    await client.create_invoice(1, "TON")
    method = client.session.request.await_args.args[-1]
    assert "swap_excluded_assets" not in method.model_dump(exclude_none=True)


@pytest.mark.asyncio
async def test_missing_swap_to(client):
    with pytest.raises(MethodValuesError, match="requires swap_to"):
        await client.create_invoice(1, "TON", swap_excluded_assets=["SOL"])
    client.session.request.assert_not_awaited()


@pytest.mark.asyncio
async def test_create_invoice(client, respond, invoice):
    respond("createInvoice", invoice)
    result = await client.create_invoice(1, "TON", description="Order")
    assert isinstance(result, Invoice)
    assert result.invoice_id == 42
    assert client.session.request.await_args.args[-1].description == "Order"
