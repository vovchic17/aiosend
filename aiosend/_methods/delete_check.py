from typing import TYPE_CHECKING

from .base import CryptoPayMethod

if TYPE_CHECKING:
    from aiosend._typing import ClientProtocol


class DeleteCheck:
    """deleteCheck method."""

    class DeleteCheckMethod(CryptoPayMethod[bool]):
        __return_type__ = bool
        __method__ = "deleteCheck"

        check_id: int

    async def delete_check(
        self: "ClientProtocol",
        check_id: int,
    ) -> bool:
        """
        deleteCheck method.

        Use this method to delete checks created by your app.
        Returns :code:`True` on success.

        Source: https://cr.bot/api/en/crypto-pay/delete-check

        :param check_id: Check ID to be deleted.
        :return: :code:`True` on success.
        """
        return await self(self.DeleteCheckMethod(**locals()))
