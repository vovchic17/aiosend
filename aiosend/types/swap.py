from datetime import datetime
from typing import Literal

from aiosend.enums import Asset

from .base import CryptoPayObject


class Swap(CryptoPayObject):
    """
    Swap object.

    Source: https://cr.bot/api/en/crypto-pay/types#swap
    """

    swap_id: str
    """Unique ID of the swap."""
    spend_id: str
    """Unique ID supplied with the request."""
    source_asset: Asset | str
    """Asset debited from the app's balance. Supported assets: USDT, TON, BTC, ETH, LTC, BNB, TRX, SOL, DOGE, XAUT."""
    source_amount: float
    """Amount debited after rounding to the trading pair's precision."""
    target_asset: Asset | str
    """Asset credited to the app's balance. Supported assets: USDT, TON, BTC, ETH, LTC, BNB, TRX, SOL, DOGE, XAUT."""
    target_amount: float
    """Amount credited to the app's balance."""
    rate: float
    """Units of the target asset per unit of the source asset, including the fee."""
    status: Literal["completed"]
    """Status of the swap."""
    completed_at: datetime
    """Date and time the swap was completed."""
