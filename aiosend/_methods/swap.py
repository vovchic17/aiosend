import secrets
from typing import TYPE_CHECKING

from pydantic import Field, model_validator

from aiosend.enums import Asset
from aiosend.exceptions import MethodValuesError
from aiosend.types import Swap as SwapType

from .base import CryptoPayMethod

if TYPE_CHECKING:
    from aiosend._typing import ClientProtocol


class Swap:
    """swap method."""

    class SwapMethod(CryptoPayMethod[SwapType]):
        __return_type__ = SwapType
        __method__ = "swap"

        source_asset: Asset
        target_asset: Asset
        amount: float = Field(gt=0)
        spend_id: str = Field(min_length=1, max_length=64)

        @model_validator(mode="after")
        def validate_assets(self) -> "Swap.SwapMethod":
            """Check that the assets differ."""
            if self.source_asset == self.target_asset:
                message = "source_asset and target_asset must differ"
                raise MethodValuesError(message)
            return self

    async def swap(
        self: "ClientProtocol",
        source_asset: Asset,
        target_asset: Asset,
        amount: float,
        spend_id: str | None = None,
    ) -> SwapType:
        """
        swap method.

        Swap coins on the app's balance in a single request. Unavailable on testnet.

        Source: https://cr.bot/api/en/crypto-pay/swap

        :param source_asset: Asset to debit. Supported assets: USDT, TON, BTC, ETH, LTC, BNB, TRX, SOL, DOGE, XAUT.
        :param target_asset: Asset to receive. Must differ from the source asset. Supported assets: USDT, TON, BTC, ETH, LTC, BNB, TRX, SOL, DOGE, XAUT.
        :param amount: Amount in the source asset, roughly equivalent to 1-50000 USD.
        :param spend_id: *Optional*. Unique ID of up to 64 characters. Reuse it when retrying the same swap. Generated automatically if omitted.
        :return: Completed :class:`aiosend.types.Swap` object.
        """
        if spend_id is None:
            spend_id = secrets.token_hex()
        return await self(self.SwapMethod(**locals()))
