"""Phase 0: config.py is the single source of truth for reproducibility."""

from common import config


def test_random_seed_is_fixed_int():
    assert isinstance(config.RANDOM_SEED, int)


def test_docker_images_are_pinned_not_latest():
    assert config.HAPI_FHIR_IMAGE.split(":")[1] != "latest"
    assert config.POSTGRES_IMAGE.split(":")[1] != "latest"


def test_synthea_version_and_commit_are_pinned():
    assert config.SYNTHEA_VERSION.startswith("v")
    assert len(config.SYNTHEA_COMMIT) == 40  # full git SHA, not a short hash


def test_synthea_population_within_plan_target_range():
    assert 25 <= config.SYNTHEA_POPULATION_SIZE <= 50


def test_postgres_dsn_uses_configured_values():
    dsn = config.postgres_dsn()
    assert config.POSTGRES_USER in dsn
    assert str(config.POSTGRES_PORT) in dsn
    assert config.POSTGRES_DB in dsn
