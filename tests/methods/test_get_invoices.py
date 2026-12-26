import pytest

from aiosend.types import Invoice


@pytest.mark.asyncio
async def test_get_invoices(client, respond, invoice):
    respond("getInvoices", {"items": [invoice]})
    results = await client.get_invoices(invoice_ids=[42, 99], count=2)
    method = client.session.request.await_args.args[-1]
    assert method.model_dump()["invoice_ids"] == "42,99"
    assert method.count == 2
    assert len(results) == 1
    assert isinstance(results[0], Invoice)
    assert results[0].invoice_id == 42


@pytest.mark.asyncio
async def test_empty_page(client, respond):
    respond("getInvoices", {"items": []})
    assert await client.get_invoices() == []
