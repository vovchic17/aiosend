import pytest


@pytest.mark.asyncio
async def test_get_invoice(client, respond, invoice):
    respond("getInvoices", {"items": [invoice]})
    result = await client.get_invoice(42)
    assert result.invoice_id == 42
    assert client.session.request.await_args.args[-1].invoice_ids == [42]


@pytest.mark.asyncio
async def test_not_found(client, respond):
    respond("getInvoices", {"items": []})
    assert await client.get_invoice(42) is None
