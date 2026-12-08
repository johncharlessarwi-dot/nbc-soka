import pytest
from scraper.core.client import WPClient


def test_pagination_bounds_fail_before_network():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        with pytest.raises(ValueError):
            client.paginate('/events', per_page=0)
        with pytest.raises(ValueError):
            client.paginate('/events', per_page=101)
        with pytest.raises(ValueError):
            client.paginate('/events', max_pages=0)


@pytest.mark.parametrize("per_page", [1, 50, 100])
def test_pagination_accepts_supported_page_sizes(per_page):
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=per_page) == []


@pytest.mark.parametrize("per_page", [True, False, 1.5, "10", None])
def test_pagination_rejects_non_integer_page_sizes(per_page):
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        with pytest.raises(ValueError):
            client.paginate('/events', per_page=per_page)


def test_get_json_rejects_cross_origin_urls_before_network():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        with pytest.raises(ValueError, match='Cross-origin'):
            client.get_json('https://attacker.example/events')


@pytest.mark.parametrize("base_url", [
    "ftp://example.org",
    "https://user:pass@example.org",
    "https://example.org?token=x",
    "https://example.org#fragment",
])
def test_client_rejects_unsafe_base_urls(base_url):
    with pytest.raises(ValueError, match='Invalid scraper base URL'):
        WPClient(base_url=base_url, user_agent='test')


@pytest.mark.parametrize("page", [True, False, 1.5, "1.5", "", None, "１"])
def test_pagination_rejects_coerced_or_non_ascii_start_pages(page):
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        with pytest.raises(ValueError, match='Invalid starting page'):
            client.paginate('/events', params={"page": page})
