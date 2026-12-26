import pytest


@pytest.mark.asyncio
async def test_delete_all_invoices(client, respond, invoice):
    respond("getInvoices", {"items": [invoice, dict(invoice, invoice_id=99)]})
    respond("deleteInvoice", True)
    respond("deleteInvoice", True)
    await client.delete_all_invoices()
    query, first, second = client.session.request.await_args_list
    assert query.args[-1].status == "active"
    assert first.args[-1].invoice_id == 42
    assert second.args[-1].invoice_id == 99
