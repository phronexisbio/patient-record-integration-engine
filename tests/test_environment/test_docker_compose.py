"""Phase 0: docker-compose.yml defines a pinned, valid stack."""

import os
import re
import subprocess

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COMPOSE_PATH = os.path.join(REPO_ROOT, "docker-compose.yml")

# No YAML parser is a project dependency; docker-compose.yml is simple
# enough that a line-oriented regex is sufficient and avoids adding a
# dependency purely for this test.
IMAGE_LINE = re.compile(r"^\s*image:\s*(\S+)\s*$")


def _image_references():
    with open(COMPOSE_PATH, encoding="utf-8") as fh:
        for line in fh:
            match = IMAGE_LINE.match(line)
            if match:
                yield match.group(1)


def test_compose_file_exists():
    assert os.path.isfile(COMPOSE_PATH)


def test_every_service_image_is_pinned_not_latest():
    images = list(_image_references())
    assert images, "expected at least one image: line in docker-compose.yml"
    for image in images:
        tag = image.split(":", 1)[1]
        assert tag != "latest", f"unpinned :latest image: {image}"


def test_docker_compose_config_is_syntactically_valid():
    result = subprocess.run(
        ["docker", "compose", "config", "-q"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
