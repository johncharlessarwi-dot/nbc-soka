import pytest
from scraper.core.client import WPClient


@pytest.mark.parametrize('timeout', [True, False, 0, -1, 121, '30', None])
def test_invalid_timeout_values_are_rejected(timeout):
    with pytest.raises(ValueError, match='timeout_seconds'):
        WPClient(base_url='https://example.org', user_agent='test', timeout_seconds=timeout)


@pytest.mark.parametrize('max_retries', [True, False, 0, -1, 11, 1.5, '3'])
def test_invalid_retry_counts_are_rejected_before_client_creation(max_retries):
    with pytest.raises(ValueError, match='max_retries'):
        WPClient(base_url='https://example.org', user_agent='test', max_retries=max_retries)


@pytest.mark.parametrize('delay', [True, -1, 60001, 1.5, '250'])
def test_invalid_throttle_delays_are_rejected(delay):
    with pytest.raises(ValueError, match='min_delay_ms'):
        WPClient(base_url='https://example.org', user_agent='test', min_delay_ms=delay)


def test_valid_client_settings_construct_and_close():
    with WPClient(base_url='https://example.org', user_agent='test', timeout_seconds=1.5, max_retries=2, min_delay_ms=0):
        pass
