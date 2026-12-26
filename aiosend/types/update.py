from datetime import datetime

from aiosend.enums import UpdateType

from .base import CryptoPayObject
from .invoice import Invoice


class Update(CryptoPayObject):
    """
    Update object.

    Source: https://cr.bot/api/en/crypto-pay/webhooks#webhook-updates
    """

    update_id: int
    """Non-unique update ID."""
    update_type: UpdateType
    """Webhook update type. The only supported type is ``invoice_paid``, sent when an invoice is paid."""
    request_date: datetime
    """Date the request was sent in ISO 8601 format."""
    payload: Invoice
    """Payload contains the class Invoice."""
