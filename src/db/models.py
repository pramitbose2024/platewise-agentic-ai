import json
from datetime import datetime
from src.models.schemas import UserProfile, Order


def user_to_row(user: UserProfile) -> dict:

    """Converts a UserProfile object into a dict for SQLite insertion."""

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "address": user.address,
        "city": user.city,
        "created_at": datetime.now().isoformat()
    }

def row_to_user(row) -> UserProfile:

    """Converts a SQLite row back into a UserProfile object."""

    return UserProfile(
        id = row["id"],
        name = row["name"],
        email = row["email"],
        address = row["address"],
        city = row["city"]
    )

def order_to_row(order: Order, restaurant_name: str) -> dict:

    """Converts an Order object into a dict for SQLite insertion.
    restaurant_name is passed separately since Order only stores restaurant_id,
    but the DB row keeps the name too so the dashboard doesn't need a join."""

    return {
        "id": order.id,
        "user_id": order.user_id,
        "restaurant_id": order.restaurant_id,
        "restaurant_name": restaurant_name,
        "items": json.dumps(order.items),
        "total_price": order.total_price,
        "amount_saved": order.amount_saved,
        "status": order.status,
        "placed_at": order.placed_at
    }

def row_to_order(row) -> Order:

    """Converts a SQLite row back into an Order object."""

    return Order(
        id = row["id"],
        user_id = row["user_id"],
        restaurant_id = row["restaurant_id"],
        items = json.loads(row["items"]),
        total_price = row["total_price"],
        amount_saved = row["amount_saved"],
        status = row["status"],
        placed_at = datetime.fromisoformat(row["placed_at"])
    )

