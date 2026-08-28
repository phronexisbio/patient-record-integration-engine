"""Phase 0 / Section 0b: every dependency must be pinned to an exact
version in pyproject.toml, and a hash-locked uv.lock must exist."""

import os
import tomllib

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _load_pyproject():
    with open(os.path.join(REPO_ROOT, "pyproject.toml"), "rb") as fh:
        return tomllib.load(fh)


def test_all_dependencies_are_exact_pins():
    data = _load_pyproject()
    deps = data["project"]["dependencies"]
    assert deps, "expected at least one dependency"
    for dep in deps:
        assert "==" in dep, f"dependency not exactly pinned: {dep}"
        assert ">=" not in dep and "<=" not in dep and "~=" not in dep, f"dependency uses a range, not an exact pin: {dep}"


def test_uv_lock_exists():
    assert os.path.isfile(os.path.join(REPO_ROOT, "uv.lock"))
