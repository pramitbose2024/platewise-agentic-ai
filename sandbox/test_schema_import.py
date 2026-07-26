from src.models.schemas import Restaurant, Order
from datetime import datetime

r = Restaurant(id="r1", name="Arsalan", city="Kolkata", cuisine="Mughlai", rating=4.5, address="Park Street")
print(r)

o = Order(id="o1", user_id="u1", restaurant_id="r1", items=["Galouti Kebab", "Salad", "Chicken Biriyani", "Baked Rosogolla"], total_price=650.0, amount_saved=50.0, status="placed", placed_at=datetime.now())
print(o)

