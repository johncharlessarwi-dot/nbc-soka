import pytest

from scraper.core.client import (
    MAX_JSON_RESPONSE_BYTES,
    FetchError,
    _declared_response_length,
)


@pytest.mark.parametrize("value, expected", [
    (None, None),
    ("0", 0),
    ("1", 1),
    (str(MAX_JSON_RESPONSE_BYTES), MAX_JSON_RESPONSE_BYTES),
])
def test_declared_content_length_accepts_valid_decimal_values(value, expected):
    assert _declared_response_length(value) == expected


@pytest.mark.parametrize("value", [
    "",
    "+1",
    "-1",
    " 1",
    "1 ",
    "1, 1",
    "１",
    "1.0",
])
def test_declared_content_length_rejects_ambiguous_values(value):
    with pytest.raises(FetchError, match="Invalid scraper Content-Length") as error:
        _declared_response_length(value)
    assert error.value.retryable is False


def test_declared_content_length_rejects_oversized_values():
    with pytest.raises(FetchError, match="exceeds size limit") as error:
        _declared_response_length(str(MAX_JSON_RESPONSE_BYTES + 1))
    assert error.value.retryable is False


def test_declared_content_length_rejects_extremely_long_decimal_header():
    with pytest.raises(FetchError, match="exceeds size limit") as error:
        _declared_response_length("9" * 100_000)
    assert error.value.retryable is False
