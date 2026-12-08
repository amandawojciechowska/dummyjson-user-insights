from collections import Counter

from ..domain.user import User


class CartAnalysisService:

    def enrich_user(self, user: User, carts: list[dict]) -> None:
        user.favorite_category = self._get_favorite_category(
            user.id, carts
        )

    def _get_favorite_category(
        self,
        user_id: int,
        carts: list[dict],
    ) -> str | None:

        categories = []

        for cart in carts:

            if cart["userId"] != user_id:
                continue

            for product in cart["products"]:

                category = product.get("category")

                if category:
                    categories.append(category)

        if not categories:
            return None

        counter = Counter(categories)

        category, _ = counter.most_common(1)[0]

        return category