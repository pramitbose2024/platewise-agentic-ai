from abc import ABC, abstractmethod
from src.models.schemas import Restaurant, MenuItem, Review, Coupon


class FoodProvider(ABC):

    """Abstract interface for any source of restaurant/menu/review/coupon data.
    MockProvider implements this over local JSON files. A future real API-backed
    provider would implement the exact same methods, so agents never need to change. Every concrete child class of 'FoodProvider' MUST implement all the abstract methods defined in 'FoodProvider' with its own implementation."""


    @abstractmethod
    def search_restaurants(self, city: str, query: str) -> list[Restaurant]:

        """Returns restaurants in the given city that match the search query
        (matched against cuisine, name, or menu item names)."""

        pass


    @abstractmethod
    def get_menu(self, restaurant_id: str) -> list[MenuItem]:

        """Returns all menu items for a given restaurant."""

        pass

    @abstractmethod
    def get_reviews(self, restaurant_id: str) -> list[Review]:

        """Returns all reviews for a given restaurant."""

        pass

    @abstractmethod
    def get_coupons(self, city: str, restaurant_id: str = None) -> list[Coupon]:

        """Returns all valid (non-expired) coupons applicable to the given city,
        optionally filtered further to a specific restaurant. City-wide coupons
        (restaurant_id is None in the data) are included regardless of restaurant_id filter."""

        pass