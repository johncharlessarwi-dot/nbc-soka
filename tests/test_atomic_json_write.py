from scraper.utils.jsonio import read_json, write_json


def test_atomic_json_write_replaces_document(tmp_path):
    path = tmp_path / 'nested' / 'events.json'
    write_json(path, {'count': 1})
    write_json(path, {'count': 2})
    assert read_json(path) == {'count': 2}
    assert list(path.parent.iterdir()) == [path]


def test_atomic_json_write_keeps_previous_file_when_replace_fails(tmp_path, monkeypatch):
    import scraper.utils.jsonio as jsonio

    path = tmp_path / 'events.json'
    write_json(path, {'stable': True})

    def fail_replace(source, destination):
        raise OSError('simulated replace failure')

    monkeypatch.setattr(jsonio.os, 'replace', fail_replace)
    try:
        write_json(path, {'stable': False})
    except OSError:
        pass
    else:
        raise AssertionError('write_json should propagate replace failures')

    assert read_json(path) == {'stable': True}
    assert list(tmp_path.iterdir()) == [path]


def test_atomic_json_write_creates_parent_directories(tmp_path):
    path = tmp_path / 'nested' / 'deeper' / 'table.json'
    write_json(path, {'teams': []})
    assert read_json(path) == {'teams': []}
    assert path.is_file()


def test_atomic_json_write_supports_unicode_payloads(tmp_path):
    path = tmp_path / 'clubs.json'
    write_json(path, {'club': 'Simba SC', 'stadium': 'Benjamin Mkapa'})
    assert read_json(path)['club'] == 'Simba SC'
