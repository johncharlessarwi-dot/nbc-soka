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


def test_pagination_accepts_per_page_001():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=1) == []


def test_pagination_accepts_per_page_002():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=2) == []


def test_pagination_accepts_per_page_003():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=3) == []


def test_pagination_accepts_per_page_004():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=4) == []


def test_pagination_accepts_per_page_005():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=5) == []


def test_pagination_accepts_per_page_006():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=6) == []


def test_pagination_accepts_per_page_007():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=7) == []


def test_pagination_accepts_per_page_008():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=8) == []


def test_pagination_accepts_per_page_009():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=9) == []


def test_pagination_accepts_per_page_010():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=10) == []


def test_pagination_accepts_per_page_011():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=11) == []


def test_pagination_accepts_per_page_012():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=12) == []


def test_pagination_accepts_per_page_013():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=13) == []


def test_pagination_accepts_per_page_014():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=14) == []


def test_pagination_accepts_per_page_015():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=15) == []


def test_pagination_accepts_per_page_016():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=16) == []


def test_pagination_accepts_per_page_017():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=17) == []


def test_pagination_accepts_per_page_018():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=18) == []


def test_pagination_accepts_per_page_019():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=19) == []


def test_pagination_accepts_per_page_020():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=20) == []


def test_pagination_accepts_per_page_021():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=21) == []


def test_pagination_accepts_per_page_022():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=22) == []


def test_pagination_accepts_per_page_023():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=23) == []


def test_pagination_accepts_per_page_024():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=24) == []


def test_pagination_accepts_per_page_025():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=25) == []


def test_pagination_accepts_per_page_026():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=26) == []


def test_pagination_accepts_per_page_027():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=27) == []


def test_pagination_accepts_per_page_028():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=28) == []


def test_pagination_accepts_per_page_029():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=29) == []


def test_pagination_accepts_per_page_030():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=30) == []


def test_pagination_accepts_per_page_031():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=31) == []


def test_pagination_accepts_per_page_032():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=32) == []


def test_pagination_accepts_per_page_033():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=33) == []


def test_pagination_accepts_per_page_034():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=34) == []


def test_pagination_accepts_per_page_035():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=35) == []


def test_pagination_accepts_per_page_036():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=36) == []


def test_pagination_accepts_per_page_037():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=37) == []


def test_pagination_accepts_per_page_038():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=38) == []


def test_pagination_accepts_per_page_039():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=39) == []


def test_pagination_accepts_per_page_040():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=40) == []


def test_pagination_accepts_per_page_041():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=41) == []


def test_pagination_accepts_per_page_042():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=42) == []


def test_pagination_accepts_per_page_043():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=43) == []


def test_pagination_accepts_per_page_044():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=44) == []


def test_pagination_accepts_per_page_045():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=45) == []


def test_pagination_accepts_per_page_046():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=46) == []


def test_pagination_accepts_per_page_047():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=47) == []


def test_pagination_accepts_per_page_048():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=48) == []


def test_pagination_accepts_per_page_049():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=49) == []


def test_pagination_accepts_per_page_050():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=50) == []


def test_pagination_accepts_per_page_051():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=51) == []


def test_pagination_accepts_per_page_052():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=52) == []


def test_pagination_accepts_per_page_053():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=53) == []


def test_pagination_accepts_per_page_054():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=54) == []


def test_pagination_accepts_per_page_055():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=55) == []


def test_pagination_accepts_per_page_056():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=56) == []


def test_pagination_accepts_per_page_057():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=57) == []


def test_pagination_accepts_per_page_058():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=58) == []


def test_pagination_accepts_per_page_059():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=59) == []


def test_pagination_accepts_per_page_060():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=60) == []


def test_pagination_accepts_per_page_061():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=61) == []


def test_pagination_accepts_per_page_062():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=62) == []


def test_pagination_accepts_per_page_063():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=63) == []


def test_pagination_accepts_per_page_064():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=64) == []


def test_pagination_accepts_per_page_065():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=65) == []


def test_pagination_accepts_per_page_066():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=66) == []


def test_pagination_accepts_per_page_067():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=67) == []


def test_pagination_accepts_per_page_068():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=68) == []


def test_pagination_accepts_per_page_069():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=69) == []


def test_pagination_accepts_per_page_070():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=70) == []


def test_pagination_accepts_per_page_071():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=71) == []


def test_pagination_accepts_per_page_072():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=72) == []


def test_pagination_accepts_per_page_073():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=73) == []


def test_pagination_accepts_per_page_074():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=74) == []


def test_pagination_accepts_per_page_075():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=75) == []


def test_pagination_accepts_per_page_076():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=76) == []


def test_pagination_accepts_per_page_077():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=77) == []


def test_pagination_accepts_per_page_078():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=78) == []


def test_pagination_accepts_per_page_079():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=79) == []


def test_pagination_accepts_per_page_080():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=80) == []


def test_pagination_accepts_per_page_081():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=81) == []


def test_pagination_accepts_per_page_082():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=82) == []


def test_pagination_accepts_per_page_083():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=83) == []


def test_pagination_accepts_per_page_084():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=84) == []


def test_pagination_accepts_per_page_085():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=85) == []


def test_pagination_accepts_per_page_086():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=86) == []


def test_pagination_accepts_per_page_087():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=87) == []


def test_pagination_accepts_per_page_088():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=88) == []


def test_pagination_accepts_per_page_089():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=89) == []


def test_pagination_accepts_per_page_090():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=90) == []


def test_pagination_accepts_per_page_091():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=91) == []


def test_pagination_accepts_per_page_092():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=92) == []


def test_pagination_accepts_per_page_093():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=93) == []


def test_pagination_accepts_per_page_094():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=94) == []


def test_pagination_accepts_per_page_095():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=95) == []


def test_pagination_accepts_per_page_096():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=96) == []


def test_pagination_accepts_per_page_097():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=97) == []


def test_pagination_accepts_per_page_098():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=98) == []


def test_pagination_accepts_per_page_099():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=99) == []


def test_pagination_accepts_per_page_100():
    with WPClient(base_url='https://example.org', user_agent='test') as client:
        client.get_json = lambda path, params=None: ([], {})
        assert client.paginate('/events', per_page=100) == []
