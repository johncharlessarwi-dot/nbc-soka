"""JSON read/write helpers using the Python standard library."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any


def loads(data: bytes | str) -> Any:
    if isinstance(data, bytes):
        data = data.decode("utf-8")
    return json.loads(data)


def dumps(obj: Any, *, pretty: bool = True) -> bytes:
    text = json.dumps(
        obj,
        indent=2 if pretty else None,
        sort_keys=True,
        ensure_ascii=False,
    )
    return (text + ("\n" if pretty else "")).encode("utf-8")


def read_json(path: Path) -> Any:
    return loads(path.read_bytes())


def write_json(path: Path, obj: Any, *, pretty: bool = True) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = dumps(obj, pretty=pretty)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=path.parent,
            prefix=f".{path.name}.",
            delete=False,
        ) as handle:
            temporary_path = Path(handle.name)
            handle.write(payload)
        os.replace(temporary_path, path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
