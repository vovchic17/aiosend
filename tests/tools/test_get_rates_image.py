from urllib.parse import parse_qs, urlsplit

from aiosend.enums import Asset


def test_get_rates_image(client):
    url = urlsplit(client.get_rates_image(Asset.TON, "USD", 2.5, -1))
    assert parse_qs(url.query) == {
        "base": ["TON"],
        "quote": ["USD"],
        "rate": ["2.5"],
        "percent": ["-1"],
    }
    client.session.request.assert_not_awaited()
