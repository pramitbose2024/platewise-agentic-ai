import json
from datetime import datetime
from pathlib import Path
from src.providers.base import FoodProvider
from src.models.schemas import Restaurant, MenuItem, Review, Coupon


DATA_DIR = Path(__file__).parent.parent.parent / "data"


class MockProvider(FoodProvider):

    """Loads restaurant, menu, review, and coupon data from local JSON seed files.
    Data is loaded once at construction time and kept in memory for the life of
    the provider instance, so repeated calls don't re-read from disk."""


    def __init__(self):

        with open(DATA_DIR / "seed_restaurants.json", "r", encoding="utf-8") as f:
            restaurant_data = json.load(f)["restaurants"]

        with open(DATA_DIR / "seed_coupons.json", "r", encoding="utf-8") as f:
            coupon_data = json.load(f)["coupons"]

        self._restaurants = {r["id"]: r for r in restaurant_data}
        self._coupons = coupon_data


    def search_restaurants(self, city: str, query: str) -> list[Restaurant]:

        query_lower = query.lower()
        matches = []

        for r in self._restaurants.values():

            if r["city"].lower() != city.lower():
                continue

            cuisine_match = query_lower in r["cuisine"].lower()
            name_match = query_lower in r["name"].lower()
            menu_match = any(query_lower in item["name"].lower() for item in r["menu"])

            if cuisine_match or name_match or menu_match:
                matches.append(Restaurant(
                    id = r["id"],
                    name = r["name"],
                    city = r["city"],
                    cuisine = r["cuisine"],
                    rating = r["rating"],
                    address = r["address"]
                ))

        return matches


    def get_menu(self, restaurant_id: str) -> list[MenuItem]:

        restaurant = self._restaurants.get(restaurant_id)

        if restaurant is None:
            return []

        return [
            MenuItem(
                id = item["id"],
                restaurant_id = restaurant_id,
                name = item["name"],
                price = item["price"],
                category = item["category"]
            )
            for item in restaurant["menu"]
        ]


    def get_reviews(self, restaurant_id: str) -> list[Review]:

        restaurant = self._restaurants.get(restaurant_id)

        if restaurant is None:
            return []

        return [
            Review(
                id = rv["id"],
                restaurant_id = restaurant_id,
                text = rv["text"],
                rating = rv["rating"]
            )
            for rv in restaurant["reviews"]
        ]


    def get_coupons(self, city: str, restaurant_id: str = None) -> list[Coupon]:

        today = datetime.now().date()
        results = []

        for c in self._coupons:

            if c["city"].lower() != city.lower():
                continue

            expiry = datetime.strptime(c["expiry_date"], "%m-%d-%Y").date()

            if expiry < today:
                continue

            is_city_wide = c["restaurant_id"] is None
            matches_restaurant = restaurant_id is not None and c["restaurant_id"] == restaurant_id

            if is_city_wide or matches_restaurant:

                results.append(Coupon(
                    id = c["id"],
                    restaurant_id = c["restaurant_id"],
                    discount_percent = c["discount_percent"] if c["discount_percent"] else None,
                    cashback_amount = c["cashback_amount"] if c["cashback_amount"] else None,
                    min_order_value = c["min_order_value"],
                    expiry_date = c["expiry_date"]
                ))

        return results

