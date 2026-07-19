"""
NOTE: this reproduces search-indexer build #1205 — `load_settings()` raises
KeyError('ELASTIC_URL') during fixture setup if the ELASTIC_URL environment
variable isn't exported, exactly as in the original ERROR (not FAILED).

Suggested fix: export ELASTIC_URL in the Jenkins stage *and* give
load_settings() a safe default (see app/config.py docstring).
"""
import pytest

from app.config import load_settings
from app.indexer import BulkIndexer


@pytest.fixture
def settings(monkeypatch):
    """
    Fixture to load application settings.
    Uses pytest's built-in monkeypatch to safely inject ELASTIC_URL 
    for the duration of this test block.
    """
    monkeypatch.setenv("ELASTIC_URL", "http://localhost:9200")
    return load_settings()


def test_bulk_index(settings):
    indexer = BulkIndexer.from_settings(settings)
    result = indexer.bulk_index([{"id": 1, "title": "test"}])
    assert result["indexed"] == 1
