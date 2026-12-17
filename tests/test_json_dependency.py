"""Guard against reintroducing the vulnerable orjson dependency."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import meteorjson

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib

REPO_ROOT = Path(__file__).resolve().parents[1]
ORJSON_IMPORT = re.compile(r"^\s*(import\s+orjson\b|from\s+orjson\b)", re.MULTILINE)


def test_pyproject_does_not_depend_on_orjson():
    with open(REPO_ROOT / "pyproject.toml", "rb") as fh:
        pyproject = tomllib.load(fh)
    project = pyproject["project"]
    groups = [project["dependencies"]]
    groups.extend(project.get("optional-dependencies", {}).values())
    groups.extend(pyproject.get("dependency-groups", {}).values())
    names_by_group = []
    for group in groups:
        names = set()
        for req in group:
            if not isinstance(req, str):
                continue
            match = re.match(r"[A-Za-z0-9._-]+", req)
            assert match is not None, req
            names.add(match.group(0).lower().replace("_", "-").replace(".", "-"))
        names_by_group.append(names)
    core = names_by_group[0]
    names = set().union(*names_by_group)
    assert "orjson" not in names
    assert "meteorjson" in core


def test_no_orjson_imports():
    this_file = Path(__file__).resolve()
    files = [
        path
        for root in ("ztf", "tests")
        for path in sorted((REPO_ROOT / root).rglob("*.py"))
        if path.resolve() != this_file
    ]
    assert files
    offenders = [
        str(path.relative_to(REPO_ROOT))
        for path in files
        if ORJSON_IMPORT.search(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []


def test_key_cache_collision_not_reproducible():
    meteorjson.loads(b'{"admin":false}')
    assert meteorjson.loads(b'{"group:tkim2bobgfja6gmln7n":true}') == {
        "group:tkim2bobgfja6gmln7n": True
    }
