import json
from collections.abc import Iterator
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class DummyJsonClient:
    BASE_URL = "https://dummyjson.com"
    USER_AGENT = "dummyjson-user-insights/0.1.0"
    TIMEOUT_SECONDS = 10

    def _get_json(self, path: str) -> dict:
        url = f"{self.BASE_URL}{path}"
        request = Request(
            url,
            headers={
                "Accept": "application/json",
                "User-Agent": self.USER_AGENT,
            },
        )

        try:
            with urlopen(request, timeout=self.TIMEOUT_SECONDS) as response:
                data = json.load(response)
        except HTTPError as exc:
            raise RuntimeError(f"DummyJSON returns HTTP {exc.code}") from exc
        except URLError as exc:
            raise RuntimeError("Failed to connect to DummyJSON") from exc

        if not isinstance(data, dict):
            raise RuntimeError("DummyJSON returned a response in an unexpected format")  # noqa: TRY004

        return data

    def get_users(self, limit: int, skip: int) -> dict:
        if limit <= 0 or skip < 0:
            raise ValueError("limit must be > 0, and skip >= 0")

        data = self._get_json(f"/users?limit={limit}&skip={skip}")
        if not isinstance(data.get("users"), list):
            raise RuntimeError("DummyJSON returned a response in an unexpected format")  # noqa: TRY004
        return data

    def get_user_carts(self, user_id: int) -> list[dict]:
        data = self._get_json(f"/carts/user/{user_id}?limit=0")
        carts = data.get("carts")
        total = data.get("total")
        if not isinstance(carts, list) or not isinstance(total, int) or len(carts) != total:
            raise RuntimeError(f"DummyJSON returned incomplete carts for user {user_id}")
        return carts

    def get_product_category(self, product_id: int) -> str:
        data = self._get_json(f"/products/{product_id}")
        category = data.get("category")
        if not isinstance(category, str) or not category.strip():
            raise RuntimeError(f"DummyJSON returned no category for product {product_id}")
        return category

    def iter_user_batches(self, batch_size: int = 30) -> Iterator[list[dict]]:

        if batch_size <= 0:
            raise ValueError("batch_size must be > 0")

        skip = 0

        while True:
            print(f"Fetching users: skip={skip}, limit={batch_size}", flush=True)
            response = self.get_users(
                limit=batch_size,
                skip=skip,
            )

            users = response["users"]
            print(f"Fetched {len(users)} users", flush=True)

            if not users:
                break

            yield users

            skip += batch_size

            if skip >= response["total"]:
                break