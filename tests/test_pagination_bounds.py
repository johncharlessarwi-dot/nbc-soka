import pytest

from scraper.core.client import WPClient


def test_pagination_bounds_fail_before_network():
    with WPClient(base_url="https://example.org", user_agent="test") as client:
        with pytest.raises(ValueError, match="per_page"):
            client.paginate("/events", per_page=0)
        with pytest.raises(ValueError, match="per_page"):
            client.paginate("/events", per_page=101)
        with pytest.raises(ValueError, match="max_pages"):
            client.paginate("/events", max_pages=0)


@pytest.mark.parametrize("per_page", [1, 2, 50, 99, 100])
def test_pagination_accepts_valid_page_sizes(per_page):
    with WPClient(base_url="https://example.org", user_agent="test") as client:
        requests = []

        def empty_response(path, params=None):
            requests.append((path, params))
            return [], {}

        client.get_json = empty_response
        assert client.paginate("/events", per_page=per_page) == []
        assert requests == [("/events", {"per_page": per_page, "page": 1})]


@pytest.mark.parametrize("max_pages", [1, 2, 100, 100_000])
def test_pagination_accepts_valid_page_limits(max_pages):
    with WPClient(base_url="https://example.org", user_agent="test") as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate("/events", max_pages=max_pages) == []
