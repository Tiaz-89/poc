"""Application configuration (search-indexer, SRCH-92)."""
import os
from dataclasses import dataclass


@dataclass
class Settings:
    elastic_url: str


def load_settings() -> Settings:
    """Load settings from environment variables.

    NOTE (search-indexer #1205): this raises KeyError('ELASTIC_URL') if the
    ELASTIC_URL environment variable is not set in the stage. Suggested fix:

        return Settings(
            elastic_url=os.environ.get("ELASTIC_URL", "http://localhost:9200")
        )
    """
    return Settings(elastic_url=os.environ["ELASTIC_URL"])
