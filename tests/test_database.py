from src.db.database import init_db, reset_db, insert_user, get_user_by_email, insert_order, get_orders_by_user, get_total_savings
from src.db.models import user_to_row, row_to_user, order_to_row, row_to_order
from src.models.schemas import UserProfile, Order
from datetime import datetime


def test_insert_and_fetch_user():

    reset_db()
    user = UserProfile(id="u1", name="Pramit Bose", email="pramit@gmail.com", address="Cambridge", city="Massachusetts")
    insert_user(user_to_row(user))

    row = get_user_by_email("pramit@gmail.com")
    assert row is not None
    fetched = row_to_user(row)
    assert fetched.name == "Pramit Bose"
    assert fetched.city == "Massachusetts"


def test_get_user_by_email_not_found_returns_none():

    reset_db()
    row = get_user_by_email("doesnotexist@test.com")
    assert row is None


def test_insert_and_fetch_order():

    reset_db()
    user = UserProfile(id="u1", name="Pramit Bose", email="pramit@gmail.com", address="Howrah", city="Kolkata")
    insert_user(user_to_row(user))

    order = Order(
        id="o1", user_id="u1", restaurant_id="r1",
        items=["Chicken Biriyani", "Galouti Kebab"], 
        total_price=500.0, amount_saved=75.0,
        status="placed", placed_at=datetime.now()
    )    

    insert_order(order_to_row(order, restaurant_name="Arsalan"))

    orders = get_orders_by_user("u1")
    assert len(orders) == 1

    fetched = row_to_order(orders[0])
    assert fetched.total_price == 500.0
    assert fetched.items == ["Chicken Biriyani", "Galouti Kebab"]


def test_get_total_savings_sums_correctly():

    reset_db()
    user = UserProfile(id="u1", name="Pramit Bose", email="pramit@test.com", address="Howrah", city="Kolkata")
    insert_user(user_to_row(user))

    order1 = Order(id="o1", user_id="u1", restaurant_id="r1", items=["Item A"], total_price=300.0, amount_saved=50.0, status="placed", placed_at=datetime.now())
    order2 = Order(id="o2", user_id="u1", restaurant_id="r2", items=["Item B"], total_price=500.0, amount_saved=70.0, status="placed", placed_at=datetime.now())
    insert_order(order_to_row(order1, restaurant_name="Arsalan"))
    insert_order(order_to_row(order2, restaurant_name="Aminia"))

    total = get_total_savings("u1")
    assert total == 120.0, f"Expected 120.0 total savings, got {total}"


def test_get_total_savings_zero_for_new_user():

    reset_db()
    user = UserProfile(id="u2", name="New User", email="new@gmail.com", address="Dumbo", city="New York")
    insert_user(user_to_row(user))

    total = get_total_savings("u2")
    assert total == 0.0


def run_all_tests():

    test_insert_and_fetch_user()
    test_get_user_by_email_not_found_returns_none()
    test_insert_and_fetch_order()
    test_get_total_savings_sums_correctly()
    test_get_total_savings_zero_for_new_user()

    print("All database tests passed!!!")


if __name__ == "__main__":

    run_all_tests()