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
