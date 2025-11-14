import os
from dataclasses import dataclass


@dataclass
class Config:
    credit_enrichment_url: str
    income_enrichment_url: str
    customer_enrichment_url: str
    scoring_service_url: str
    notification_service_url: str
    kafka_bootstrap_servers: str
    postgres_host: str
    postgres_user: str
    postgres_password: str
    postgres_db: str

    @classmethod
    def from_env(cls) -> "Config":
        """Load configuration from environment variables, raise ValueError if missing"""
        required_vars = [
            "CREDIT_ENRICHMENT_URL",
            "INCOME_ENRICHMENT_URL",
            "CUSTOMER_ENRICHMENT_URL",
            "SCORING_SERVICE_URL",
            "NOTIFICATION_SERVICE_URL",
            "KAFKA_BOOTSTRAP_SERVERS",
            "POSTGRES_HOST",
            "POSTGRES_USER",
            "POSTGRES_PASSWORD",
            "POSTGRES_DB",
        ]

        missing = [v for v in required_vars if not os.getenv(v)]
        if missing:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing)}"
            )

        return cls(
            credit_enrichment_url=os.environ["CREDIT_ENRICHMENT_URL"],
            income_enrichment_url=os.environ["INCOME_ENRICHMENT_URL"],
            customer_enrichment_url=os.environ["CUSTOMER_ENRICHMENT_URL"],
            scoring_service_url=os.environ["SCORING_SERVICE_URL"],
            notification_service_url=os.environ["NOTIFICATION_SERVICE_URL"],
            kafka_bootstrap_servers=os.environ["KAFKA_BOOTSTRAP_SERVERS"],
            postgres_host=os.environ["POSTGRES_HOST"],
            postgres_user=os.environ["POSTGRES_USER"],
            postgres_password=os.environ["POSTGRES_PASSWORD"],
            postgres_db=os.environ["POSTGRES_DB"],
        )

# Global instance (optional)
config = Config.from_env()
