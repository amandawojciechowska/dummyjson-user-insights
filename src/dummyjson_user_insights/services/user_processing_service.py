from ..clients.dummyjson_client import DummyJsonClient
from ..domain.user import User
from ..infrastructure.sqlite_repository import SQLiteRepository
from ..mapper.user_parser import parse_user
from .cart_analysis_service import CartAnalysisService
from .enrichment_service import EnrichmentService


class UserProcessingService:
    def __init__(
        self,
        client: DummyJsonClient,
        enrichment_service: EnrichmentService,
        cart_analysis_service: CartAnalysisService,
        repository: SQLiteRepository,
    ) -> None:
        self._client = client
        self._enrichment_service = enrichment_service
        self._cart_analysis_service = cart_analysis_service
        self._repository = repository
        self._product_categories: dict[int, str] = {}

    def process_all(self) -> list[User]:
        all_users: list[User] = []
        for batch_number, batch in enumerate(self._client.iter_user_batches(), start=1):
            print(f"Processing batch {batch_number}: {len(batch)} users", flush=True)
            users = [parse_user(user_data) for user_data in batch]
            print("Enriching users with countries", flush=True)
            enriched_users = self._enrichment_service.enrich_batch(users)

            for index, user in enumerate(enriched_users, start=1):
                print(f"Fetching carts for user {index}/{len(enriched_users)}", flush=True)
                carts = self._client.get_user_carts(user.id)
                print(f"Fetched {len(carts)} carts", flush=True)
                for cart in carts:
                    for product in cart["products"]:
                        product_id = product["id"]
                        if product_id not in self._product_categories:
                            print(f"Fetching category for product {product_id}", flush=True)
                            self._product_categories[product_id] = (
                                self._client.get_product_category(product_id)
                            )
                        product["category"] = self._product_categories[product_id]
                self._cart_analysis_service.enrich_user(user, carts)
                print(f"Favorite category: {user.favorite_category}", flush=True)

            print(f"Saving batch {batch_number}", flush=True)
            self._repository.save_batch(enriched_users)
            all_users.extend(enriched_users)
            print(f"Saved {len(enriched_users)} users", flush=True)
            print(f"Users in database: {self._repository.count_users()}", flush=True)

        return all_users
