import asyncio
import functools
import inspect
import sys
from contextlib import suppress
from typing import TYPE_CHECKING

from aiosend.client import CryptoPay
from aiosend.types import CryptoPayObject

if TYPE_CHECKING:
    from collections.abc import Coroutine


def async_to_sync(obj: object, name: str) -> None:
    """Set asyncio event loop if it's not running."""
    method = getattr(obj, name)

    @functools.wraps(method)
    def sync_wrapper(
        *args: object,
        **kwargs: object,
    ) -> object:
        coro: Coroutine = method(*args, **kwargs)
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            if sys.platform == "win32" and sys.version_info >= (3, 12):
                return asyncio.run(
                    coro,
                    loop_factory=asyncio.SelectorEventLoop,
                )
            return asyncio.run(coro)
        return coro

    setattr(obj, name, sync_wrapper)


def syncify(obj: object) -> None:
    """Add decorators to all public methods of the object."""
    for name in dir(obj):
        with suppress(AttributeError):
            if not name.startswith("_") and inspect.iscoroutinefunction(
                getattr(obj, name),
            ):
                async_to_sync(obj, name)


for base in (*CryptoPay.__bases__, *CryptoPayObject.__subclasses__()):
    syncify(base)
