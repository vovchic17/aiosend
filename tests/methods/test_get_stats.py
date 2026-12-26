from datetime import datetime, timezone

import pytest

from aiosend.types import AppStats


@pytest.mark.asyncio
async def test_get_stats(client, respond):
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    end = datetime(2026, 1, 2, tzinfo=timezone.utc)
    respond(
        "getStats",
        {
            "volume": "10",
            "conversion": 0.5,
            "unique_users_count": 1,
            "created_invoice_count": 2,
            "paid_invoice_count": 1,
            "start_at": start.isoformat(),
            "end_at": end.isoformat(),
        },
    )
    stats = await client.get_stats(start, end)
    assert isinstance(stats, AppStats)
    assert stats.volume == 10
    assert stats.paid_invoice_count == 1
    method = client.session.request.await_args.args[-1]
    assert (method.start_at, method.end_at) == (start, end)
