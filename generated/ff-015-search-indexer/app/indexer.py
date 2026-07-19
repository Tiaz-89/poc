"""Bulk indexing helper for search-indexer (SRCH-92)."""
from app.config import Settings


class BulkIndexer:
    def __init__(self, elastic_url: str):
        self.elastic_url = elastic_url

    def bulk_index(self, documents: list[dict]) -> dict:
        """Pretend to bulk-index `documents` into Elasticsearch.

        A real implementation would POST to `{elastic_url}/_bulk`; this
        stub just reports how many documents would be indexed so the test
        suite can run without a live Elasticsearch cluster.
        """
        return {"indexed": len(documents), "elastic_url": self.elastic_url}

    @classmethod
    def from_settings(cls, settings: Settings) -> "BulkIndexer":
        return cls(settings.elastic_url)
