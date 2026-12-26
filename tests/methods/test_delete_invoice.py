import pytest


@pytest.mark.parametrize("deleted", [True, False])
@pytest.mark.asyncio
async def test_delete_invoice(client, respond, deleted):
    respond("deleteInvoice", deleted)
    assert await client.delete_invoice(42) is deleted
    assert client.session.request.await_args.args[-1].invoice_id == 42
