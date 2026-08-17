from src.providers.mock_provider import MockProvider


def test_search_restaurants_finds_biryani_in_kolkata():

    provider = MockProvider()
    results = provider.search_restaurants("Kolkata", "biryani")

    assert len(results) > 0, "Expected at least one biryani restaurant in Kolkata"

    for r in results:
        assert r.city == "Kolkata"


def test_search_restaurants_wrong_city_returns_empty():

    provider = MockProvider()
    results = provider.search_restaurants("Mumbai", "biryani")

    assert results == [], "Mumbai has no seed data, should return empty list"


def test_search_restaurants_matches_cuisine():

    provider = MockProvider()
    results = provider.search_restaurants("Delhi", "Mughlai")
    names = [r.name for r in results]

    assert "Karim's" in names, "Karim's is Mughlai cuisine in Delhi, should match"


def test_get_menu_returns_items_for_valid_restaurant():

    provider = MockProvider()
    menu = provider.get_menu("r1")

    assert len(menu) > 0
    assert all(item.restaurant_id == "r1" for item in menu)


def test_get_menu_returns_empty_for_invalid_restaurant():

    provider = MockProvider()
    menu = provider.get_menu("nonexistent_id")

    assert menu == []


def test_get_reviews_returns_reviews_for_valid_restaurant():

    provider = MockProvider()
    reviews = provider.get_reviews("r1")

    assert len(reviews) >= 5, "Expected at least 5 reviews per restaurant"


def test_get_coupons_excludes_expired():

    provider = MockProvider()
    coupons = provider.get_coupons("Kolkata", "r2")
    coupon_ids = [c.id for c in coupons]
    
    assert "c17" not in coupon_ids, "c17 is deliberately expired and should be filtered out"


def test_get_coupons_includes_city_wide_and_restaurant_specific():

    provider = MockProvider()
    coupons = provider.get_coupons("Kolkata", "r1")
    coupon_ids = [c.id for c in coupons]

    assert "c1" in coupon_ids, "c1 is city-wide for Kolkata, should always appear"
    assert "c2" in coupon_ids, "c2 is specific to r1, should appear when querying r1"


def run_all_tests():

    test_search_restaurants_finds_biryani_in_kolkata()
    test_search_restaurants_wrong_city_returns_empty()
    test_search_restaurants_matches_cuisine()
    test_get_menu_returns_items_for_valid_restaurant()
    test_get_menu_returns_empty_for_invalid_restaurant()
    test_get_reviews_returns_reviews_for_valid_restaurant()
    test_get_coupons_excludes_expired()
    test_get_coupons_includes_city_wide_and_restaurant_specific()

    print("All MockProvider tests passed!!!")


if __name__ == "__main__":

    run_all_tests()