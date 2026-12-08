from dummyjson_user_insights.clients.dummyjson_client import DummyJsonClient
from dummyjson_user_insights.clients.geolocation_client import GeolocationClient
from dummyjson_user_insights.infrastructure.sqlite_repository import SQLiteRepository
from dummyjson_user_insights.services.cart_analysis_service import CartAnalysisService
from dummyjson_user_insights.services.enrichment_service import EnrichmentService
from dummyjson_user_insights.exporters.csv_exporter import CsvExporter
from dummyjson_user_insights.services.user_processing_service import (
    UserProcessingService,
)


def main() -> None:
    print("Starting user processing", flush=True)
    data_dir = Path(__file__).resolve().parent / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    repository = SQLiteRepository(str(data_dir / "users.db"))
    try:
        processor = UserProcessingService(
            client=DummyJsonClient(),
            enrichment_service=EnrichmentService(GeolocationClient()),
            cart_analysis_service=CartAnalysisService(),
            repository=repository,
        )
        all_users = processor.process_all()
        print("User processing completed", flush=True)
        CsvExporter(str(data_dir / "users.csv")).export(all_users)

        print(f"Exported {len(all_users)} users to CSV")
    finally:
        repository.close()


if __name__ == "__main__":
    main()
from pathlib import Path

