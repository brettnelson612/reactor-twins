import pytest
from core.logger import Logger


@pytest.fixture(autouse=True)
def reset_logger():
    yield
    Logger.reset()


@pytest.fixture
def output_dir(tmp_path):
    return str(tmp_path / "test_results")


@pytest.fixture
def run_id():
    return "dummy_test_run"


def test_get_raises_if_not_initialized():
    """Logger.get() raises a RuntimeError if called before initialized"""
    with pytest.raises(RuntimeError, match="Logger not yet initialized"):
        Logger.get()


def test_intialize_returns_logger(output_dir, run_id):
    """Logger.initialize() returns a Logger instance."""
    logger = Logger.initialize(output_dir, run_id)
    assert isinstance(logger, Logger)


def test_initialize_creates_singleton(output_dir, run_id):
    """Logger.initialize() and get() return the same instance."""
    logger = Logger.initialize(output_dir=output_dir, run_id=run_id)
    assert Logger.get() is logger


def test_reset_allows_reinitialization(output_dir, run_id):
    """Logger.reset() clears the instance allowing re-initialization."""
    Logger.initialize(output_dir=output_dir, run_id=run_id)
    Logger.reset()
    logger = Logger.initialize(output_dir=output_dir, run_id=run_id)
    assert isinstance(logger, Logger)


def test_output_directory_created(output_dir, run_id):
    """Logger.initialize() creates the output directory if it doesn't exist."""
    from pathlib import Path

    Logger.initialize(output_dir=output_dir, run_id=run_id)
    assert Path(output_dir).exists()
