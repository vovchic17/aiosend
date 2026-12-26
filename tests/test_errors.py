import pytest

from aiosend.exceptions import (
    APIError,
    DeserializationError,
    HTTPError,
    SuspendedError,
)


@pytest.mark.parametrize(
    "status, body, error",
    [
        (423, "", SuspendedError),
        (500, "Internal Server Error", HTTPError),
        (200, "{}", DeserializationError),
        (
            400,
            '{"ok":false,"error":{"code":400,"name":"AMOUNT_INVALID"}}',
            APIError,
        ),
    ],
)
def test_response_errors(client, status, body, error):
    with pytest.raises(error):
        client.session._check_response(
            client, client.GetMeMethod(), status, body
        )
