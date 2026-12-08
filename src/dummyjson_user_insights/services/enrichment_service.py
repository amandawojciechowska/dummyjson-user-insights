from ..clients.geolocation_client import GeolocationClient
from ..domain.user import User


class EnrichmentService:
    def __init__(
        self,
        geolocation_client: GeolocationClient,
    ) -> None:
        self._geolocation_client = geolocation_client

    def enrich_user(
        self,
        user: User,
    ) -> User:

        user.country = (
            self._geolocation_client.get_country(
                latitude=user.latitude,
                longitude=user.longitude,
            )
        )

        return user

    def enrich_batch(
        self,
        users: list[User],
    ) -> list[User]:

        enriched_users = []
        for index, user in enumerate(users, start=1):
            print(f"Looking up country for user {index}/{len(users)}", flush=True)
            enriched_user = self.enrich_user(user)
            print(f"Country: {enriched_user.country}", flush=True)
            enriched_users.append(enriched_user)
        return enriched_users